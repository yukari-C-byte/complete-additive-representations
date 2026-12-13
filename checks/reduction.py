"""Exact tests for quota saturation (Section 4) and random colouring (Section 7)."""
from math import comb, factorial
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import Counter

if not __debug__:
    raise RuntimeError('Run without -O')


def mass(h,a,x):
    # f=(1,2,3) on consecutive thirds. Distribution of the sum
    # on one cell product, after passing to the unordered quotient.
    t=x*3-sum(a)
    vol=sum((-1)**j*comb(h,j)*max(t-j,0)**h for j in range(h+1))
    m=F(vol,3**h*factorial(h))
    for i in range(3):
        m *= (i+1)**a.count(i)
        m /= factorial(a.count(i))
    return m


def fill(h):
    kinds=list(combinations_with_replacement(range(3),h))
    R=128
    cells=12*h
    agg = Counter()
    lost = F(0)
    total = F(0)
    for b in range(cells):
        supplies=[12*(mass(h,a,F(b+1,12))-mass(h,a,F(b,12))) for a in kinds]
        assert min(supplies)>=0
        # Use only some singletons at first, then append R rows
        # of one type on disjoint parts of each initial pattern.
        first=[q/(3+sum(supplies)) for q in supplies]
        slack=[q-v for q,v in zip(supplies,first)]
        changes=sum(slack)/R
        assert 0<=changes<1
        law=Counter()
        for i,p in enumerate(first+[1-sum(first)]):
            pattern=() if i==len(kinds) else (i,)
            law[pattern]+=p*(1-changes)
            for j,u in enumerate(slack):
                law[tuple(sorted(pattern+(j,)*R))]+=p*u/R
        assert sum(law.values())==1
        assert sum(p for r,p in law.items() if len(r)>=R)==changes
        assert sum(p for r,p in law.items() if r)>=sum(first)
        counts=Counter()
        for r,p in law.items():
            if p:
                for j,v in Counter(r).items():counts[j]+=v*p
        for j,q in enumerate(supplies):
            assert counts[j]==q
            agg[kinds[j]]+=F(counts[j],12)
        total += sum(first)/12
        lost += changes/12
    K=F(2**h,factorial(h))
    assert all(isinstance(x,F) for x in agg.values())
    assert sum(agg.values())==K and R*lost+total==K
    for i in range(3):assert agg[(i,)*h]==F(i+1,3)**h/factorial(h)
    print('saturation h=%d types=%d bins=%d total=%s pure-cell claims OK; lost mass <= %s'%(h,len(kinds),cells,K,K/R))


def colours(n):
    # Conditional uniform pair (x,1-x). Reflected cells are distinct
    # a.e. for even n. Enumerate all assignments of two colours.
    sx=sy=sxx=syy=sxy=loss=0
    for c in product([0,1],repeat=n):
        pair=Counter(zip(c,c[::-1]))
        # nZ for two different rows
        x = 4*pair[0,0]
        y = 4*pair[0,1]
        sx += x
        sy += y
        sxx += x*x
        syy += y*y
        sxy += x*y
        kept=min(n,x,y)
        assert kept<=x and kept<=y
        loss+=n-kept
    assert sx==sy==n*2**n
    assert (sxx,syy,sxy)==tuple(n*(n+d)*2**n for d in [6,2,-2])
    print('colours N=%2d cases=%5d Var(Z00)=%s Var(Z01)=%s mean common loss=%s'%(n,2**n,F(6,n),F(2,n),F(loss,n*2**n)))


for h in range(2,6):
    fill(h)
for n in range(2,17,2):
    colours(n)
print('Finite checks only. No asymptotic or integer recovery assertion tested.')
