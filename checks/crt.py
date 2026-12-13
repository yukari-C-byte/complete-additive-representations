"""Section 6. Test selected integer targets for two prescribed edge families.

Only blocks containing edges are encoded here. The companion blocks.py
also checks the inverse map for empty slots in a completely empty block.
"""
from fractions import Fraction
from itertools import product
from math import factorial, gcd, lcm, prod
from random import Random


if not __debug__:
    raise RuntimeError("Run without -O")


def adjugate(matrix):
    """Return d = absolute determinant and d * inverse, over the integers."""
    n = len(matrix)
    aug = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
           for i, row in enumerate(matrix)]
    det = Fraction(1)
    for i in range(n):
        j = next(j for j in range(i, n) if aug[j][i])
        aug[i], aug[j] = aug[j], aug[i]
        a = aug[i][i]
        det *= a
        aug[i] = [x/a for x in aug[i]]
        for j in range(n):
            if i != j and (a := aug[j][i]):
                aug[j] = [x-a*y for x, y in zip(aug[j], aug[i])]
    det = abs(det)
    assert det.denominator == 1 and det > 1
    d = int(det)
    return d, [[exact(x.numerator*d, x.denominator) for x in row[n:]] for row in aug]


def exact(num, den):
    k, r = divmod(num, den)
    assert r == 0
    return k


def dot(row, vector):
    return sum(x*y for x, y in zip(row, vector, strict=True))


def ceil_root(m, g, h):
    a, b = 0, 1
    while g*b**h < m:
        b *= 2
    while b-a > 1:
        c = (a+b)//2
        if g*c**h < m:
            a = c
        else:
            b = c
    assert g*(b-1)**h < m <= g*b**h
    return b


def verify(vertices, edges, h):
    H, J, g = 64, 8, 3
    rng = Random(10891+h)
    groups = sorted({sum(e)//J for e in edges})
    assert len(groups) == 3
    assert all(len(set(e)) == h and sum(e) % J <= J-h for e in edges)
    assert min(y-x for x,y in zip(vertices, vertices[1:])) >= 2
    incident = {}
    for e in edges:
        g0 = groups.index(sum(e)//J)
        for i, v in enumerate(e):
            assert (v, g0) not in incident
            incident[v, g0] = i
    for e in edges:
        for j in range(len(groups)):
            if j != groups.index(sum(e)//J):
                assert any((v, j) not in incident for v in e)
    assert set(vertices) == {v for v, _ in incident}
    assert sum(edges[0]) == sum(edges[1])
    b = h*len(groups)+1
    d = h*b+1
    U = {}
    for v in vertices:
        rows = []
        for j in range(d-1):
            group, pos = divmod(j, h)
            if (v, group) in incident:
                i = incident[v, group]
                rows.append([int(pos == i+1)] + [0]*(b-1))
            else:
                rows.append([rng.randrange(-2, 3) for _ in range(b)])
        rows.append([int(k == 0)-sum(row[k] for row in rows) for k in range(b)])
        U[v] = rows
    data = {}
    for e in edges:
        a = h*groups.index(sum(e)//J)
        keep = [j for j in range(d) if j != a]
        W = [[z for v in e for z in U[v][j]] for j in keep]
        det, B = adjugate(W)
        for i, row in enumerate(B):
            for j, col in enumerate(zip(*W)):
                assert dot(row, col) == det*int(i == j)
        data[e] = (a, keep, W, det, B)
    D = lcm(factorial(d), *(r[3] for r in data.values()))
    p = 1+10**8 * D**2
    m = [p+j*D for j in range(d)]
    assert all(gcd(x, y) == 1 for i,x in enumerate(m) for y in m[:i])
    P = prod(m)
    scale = [P//x for x in m]
    inv = [pow(y, -1, x) for y,x in zip(scale, m)]
    q = ceil_root(max(m), g, h)
    assert (g-1)*q**h < min(m)

    def residues(w):
        return [w*inv[j] % m[j] for j in range(d)]

    # Bound p*|sum_j O_j/m_j| by E for every choice of slots and digits.
    E = 4*h*len(groups)*(d-1)*D
    bound = 0
    for a, keep, W, det, B in data.values():
        for row in B:
            weight = [val*j*D for val,j in zip(row, keep)]
            bound = max(bound, sum(abs(exact(dot(weight,col), det)) for col in zip(*W)))
    C = E + 2*bound
    assert p > 100*C
    tests = count = pairs = zero = right = 0
    slots_seen = set()
    carries = set()

    def solve(e, z, y, plan):
        a, keep, W, det, B = data[e]
        r = z[a] - plan[a//h]*q**h
        assert 0 <= r < q**h
        O = {}
        for v in e:
            r, digit = divmod(r, q)
            o = [0]*d
            for j, slot in enumerate(plan):
                if (v,j) in incident:
                    k = incident[v,j]
                    o[j*h] = q**k*digit + (slot*q**h if k == h-1 else 0)
            o[-1] = -sum(o)
            O[v] = o
        assert r == 0
        offset = [sum(O[v][j] for v in e) for j in range(d)]
        assert offset[a] == z[a]
        # Choose representatives z-O mod m divisible by |det W|.
        dz = [z[j]-offset[j] for j in keep]
        lifts = [(x+(-x % det)*m[j]) for x,j in zip(dz,keep)]
        assert all(t % det == 0 for t in lifts)
        # Y0 = W^{-1} Lambda^{-1} lifts with common denominator det*P.
        rhs = [x*scale[j] for x,j in zip(lifts, keep)]
        den = det*P
        Y = [dot(row, rhs) % den for row in B]
        # Cross-check the manuscript's explicit X0, also after reduction mod 1.
        lifted0 = [(1-m[j])*x for x,j in zip(dz, keep)]
        X0 = [exact(dot(row, lifted0), det) for row in B]
        assert [dot(row, X0) for row in W] == lifted0
        assert all((v-x)%m[j] == 0 for v,x,j in zip(lifted0,dz,keep))
        rhs0 = [x*scale[j] for x,j in zip(lifted0, keep)]
        assert [dot(row,rhs0)%den for row in B] == Y
        for i in range(h-1):
            assert Y[i*b] == det*scale[a+1+i]*z[a+1+i]
        last = (h-1)*b
        eP = dot(offset, scale)
        assert p*abs(eP) <= E*P
        target = det*(y-sum(e)*P-eP)-sum(Y[0:last:b])
        assert target % den == Y[last]
        Y[last] = target
        # X = W^{-1} Lambda W Y. Check exact integrality and the common box.
        WY = [dot(row, Y)*m[j] for row,j in zip(W,keep)]
        X = [exact(dot(row, WY), den*det) for row in B]
        assert min(X) >= -C and max(X) <= p+C
        assert all((dot(row,X)+offset[j]-z[j]) % m[j] == 0 for row,j in zip(W,keep))
        result = []
        for i,v in enumerate(e):
            part = X[i*b:(i+1)*b]
            linear = [dot(row, part)+off for row,off in zip(U[v],O[v])]
            L = v*P + dot(scale, linear)
            assert 0 <= L <= H*P and -P <= 4*(L-v*P) <= 5*P
            result.append(L)
        assert sum(result) == y and len(set(result)) == h
        return tuple(sorted(result))

    for group in range(len(groups)):
        a = h*group
        these = [e for e in edges if data[e][0] == a]
        s = sum(these[0])
        assert all(sum(e) == s for e in these)
        for corner in [None, 0, P-1]:
            plan = [1, 0, 2] if corner is None else [
                residues(corner)[i*h]//q**h for i in range(len(groups))]
            slot = plan[group]
            slots_seen.add(slot)
            low, high = slot*q**h, min((slot+1)*q**h, m[a])-1
            targets = set()
            if corner is None:
                for j0 in [low, high]:
                    for direction in product([0, 1], repeat=h-1):
                        z = [0]*d
                        z[a] = j0
                        for i, bit in enumerate(direction):
                            z[a+1+i] = bit*(m[a+1+i]-1)
                        # Tune an unrelated coordinate to attain all possible carries.
                        z[-1] = ((P//3-dot(scale,z)) % P)//scale[-1]
                        targets.add(dot(scale,z) % P)
                for _ in range(12):
                    z = [rng.randrange(x) for x in m]
                    z[a] = rng.randrange(low,high+1)
                    targets.add(dot(scale,z) % P)
            else:
                targets.add(corner)
            for w in sorted(targets):
                z = residues(w)
                assert low <= z[a] <= high
                uP = sum(z[j]*scale[j] for j in range(a+1,a+h))
                y = w+P*(s-((w-uP)//P))
                coarse = y//P
                carries.add(coarse-s)
                assert s <= coarse <= s+h-1 and coarse//J == groups[group]
                assert 0 <= y < h*H*P
                # Read backwards from the target only.
                a2 = h*groups.index((y//P)//J)
                z2 = residues(y)
                recovered = (y-sum(z2[j]*scale[j] for j in range(a2+1,a2+h)))//P
                assert recovered == s and z2[a2]//q**h == slot and y % P == w
                rows = {solve(e, z, y, plan) for e in these}
                assert len(rows) == len(these)
                tests += 1
                count += len(rows)
                pairs += int(len(rows) == 2)
                zero += int(w == 0)
                right += int(w == P-1)
    assert carries == set(range(h)) and slots_seen == set(range(g))
    print(f'h={h}, vertices={len(vertices)}, edges={len(edges)}, buckets={len(groups)}, d={d}')
    print('  |det W|:', *[r[3] for r in data.values()])
    print(f'  targets={tests}, exact rows={count}, paired targets={pairs}, '
          f'w=0: {zero}, w=P-1: {right}, carries={sorted(carries)}, slots={sorted(slots_seen)}')


if __name__ == '__main__':
    verify([2,7,9,14,42], [(2,14),(7,9),(2,42),(7,42)], 2)
    verify([4,9,14,19,24,34,44], [(4,14,34),(9,19,24),(4,9,44),(14,19,44)], 3)
