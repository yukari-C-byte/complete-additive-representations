"""Finite checks for Sections 3 and 8.

The output groups the energy examples under E, interval restrictions under I
and subset selection under M. All comparisons use integers or fractions.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


if not __debug__:
    raise RuntimeError("Run without -O")


def check(condition, *where):
    if not condition:
        raise ArithmeticError(where)


def local_difference():
    # On a short integer grid independently assign each site to one of four
    # classes or to no class. Classes 0,1,2,3 correspond to 0,1,3,4.
    counts = tests = 0
    for colors in product(range(5), repeat=6):
        if not all(i in colors for i in range(4)):
            continue
        parts = [[u for u, c in enumerate(colors) if c == i] for i in range(4)]
        diffs = [Counter(x-y for x in a for y in a) for a in parts]
        squares = sum(r*r for a in parts for r in
                      Counter(x+y for x in a for y in a if x <= y).values())
        ss = sum(r*r for d in diffs for r in d.values())
        check(4*squares >= ss, colors)
        counts += 1
        collisions = Counter()
        for i, j in ((0, 3), (1, 2)):
            for x, y, u, v in product(parts[i], parts[j], parts[i], parts[j]):
                if x+y == u+v:
                    collisions[abs(x-u)] += 1
        for t in range(6):
            near = sum(r for d, r in collisions.items() if d <= t)
            equal = sum(diffs[i][d]*diffs[j][d] for d in range(-t, t+1)
                        for i, j in ((0, 3), (1, 2)))
            far = sum(r for a in diffs for d, r in a.items() if abs(d) > t)
            check(near == equal and 2*near+far <= ss, colors, t)
            tests += 1
    print(f"E: {counts} disjoint class assignments, {tests} localized difference checks")


def recoupling():
    # Midpoint grids on the unit interval. Given a sum and a common
    # coarse cell, condition further on the fine cell of the first row.
    total = trials = 0
    for q in (17, 25, 43):
        for cuts in ((0, q), (0, 3, 7, q), (0, 2, 8, q-1, q)):
            cells = {u:i for i, (a,b) in enumerate(zip(cuts, cuts[1:])) for u in range(a,b)}
            p = F(sum((b-a)**2 for a,b in zip(cuts, cuts[1:])), q*q)
            m = int(2/p)+1
            check(p-2*F(1,m)+F(1,m*m) > 0, cuts)
            old, new = Counter(), Counter()
            groups = defaultdict(list)
            for u,v in product(range(q), repeat=2):
                if cells[u] == cells[v]:
                    groups[u+v, cells[u]].append(u)
            for (s,c), grid in groups.items():
                for u in grid:
                    old[u,s-u] += 1
                    fine = lambda a: (2*(a-grid[0])+1)*m//(2*len(grid))
                    J = [a for a in grid if fine(a) == fine(u)]
                    for a in J:
                        check(abs(u-a)*m < q and cells[a] == c == cells[s-a], q, cuts, s)
                        new[a,s-a] += F(1,len(J))
                        total += 1
            check(old == new and F(sum(old.values()),q*q) == p, cuts)
            trials += 1
    print(f"E: {trials} exact coarse-preserving marginal checks, {total} transitions")


def allocation():
    # Each count is a number of tables measured in the same small units.
    # All thresholds are used on one fixed pair of allocations per test.
    cases = checks = 0
    for v in product(range(3), repeat=5):
        p = dict(zip((1, 2, 3, 5, 8), v))
        m = sum(r*w for r,w in p.items())
        q = sum(v)
        for spare in (0, 1, 6):
            starts = {}
            cursor = 0
            for j in range(1,9):
                for r,w in p.items():
                    if j <= r:
                        starts[r,j] = cursor
                        cursor += w
            check(cursor == m, p)
            H = {j:sum(max(0,r-j)*w for r,w in p.items()) for j in range(1,9)}
            block = {r:spare+sum(s*w for s,w in p.items() if s>r) for r in p}
            for c in range(2*(m+spare)+1):
                a = F(c,2)
                used = max(0,a-spare)
                U = sum(min(w,max(0,a-starts[r,1])) for r,w in p.items())
                L = sum(min(w,max(0,(a-block[r])/r)) for r,w in p.items())
                lower = max([0]+[(used-H[j])/F(j) for j in H])
                check(U == min(q,a) and L == lower, p, a, spare)
                checks += 1
            cases += 1
    print(f"I: {cases} pairs of allocations, {checks} half-unit thresholds")


def sign_laws():
    cases = 0
    for h in range(2,8):
        a = F(1,2*comb(h,2))
        theta = F(1,2)
        for x,y in product((F(0),F(1,3),F(3,4),F(1)), repeat=2):
            b,d = (x+y)/2,(x-y)/2
            def pmf(n,r):
                return 0 if not 0<=r<=n else comb(n,r)*b**r*(1-b)**(n-r)
            for sg in (1,-1):
                exact = [F(0)]*(h+1)
                for plus in range(h+1):
                    W = theta*(1+sg*a*((2*plus-h)**2-h)/2)
                    check(0<=W<=1, h,plus)
                    for i in range(plus+1):
                        for j in range(h-plus+1):
                            wt = F(comb(h,plus),2**h)*W/theta
                            wt *= comb(plus,i)*x**i*(1-x)**(plus-i)
                            wt *= comb(h-plus,j)*y**j*(1-y)**(h-plus-j)
                            exact[i+j] += wt
                check(sum(exact) == 1, h,x,y,sg)
                for j in range(1,h+1):
                    B = sum(pmf(h,i) for i in range(j,h+1))
                    delta = sg*a*comb(h,2)*d*d*(pmf(h-2,j-2)-pmf(h-2,j-1))
                    check(sum(exact[j:]) == B+delta, h,x,y,sg,j)
                    cases += 1
    print(f"M: {cases} sign-kernel hit probabilities, orders 2 through 7")


def rounding():
    cases = 0
    for k in (3,4,5):
        for v in product(range(4), repeat=k):
            if sum(v)%3:
                continue
            z = [F(r,3) for r in v]
            f = [i for i,a in enumerate(z) if 0<a<1]
            if len(f)<2:
                continue
            i,j = f[:2]
            r,s = min(1-z[i],z[j]),min(z[i],1-z[j])
            for h in range(2,k+1):
                for e in combinations(range(k),h):
                    for flip in (False,True):
                        def T(t):
                            def coord(l):
                                b = z[l]+t*((l==i)-(l==j))
                                return 1-b if flip else b
                            return prod(coord(l) for l in e)
                        loss = T(0)-(s*T(r)+r*T(-s))/(r+s)
                        check(0 <= loss <= int(i in e and j in e), k,v,e,flip)
                        cases += 1
    print(f"M: {cases} one-step rational rounding checks, both complements")


if __name__ == '__main__':
    local_difference()
    recoupling()
    allocation()
    sign_laws()
    rounding()
    print("Finite checks only. No proof of integer recovery or of a limit.")
