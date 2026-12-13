"""Section 6. Test all four blocks, including an empty block.

The solver shifts the explicit particular solution by R times an integer
vector. Each target is checked again from its integer coordinates.
"""
from math import factorial, gcd, lcm, prod
from random import Random
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
sys.dont_write_bytecode = True
from crt import adjugate, exact, dot, ceil_root

# Three active blocks and one completely empty block. Several vertices
# have offsets in more than one block. Each block's final sum is empty.
h, H, J, g = 2, 40, 20, 3
plan = {(18, 2): [(3, 15), (5, 13)], (18, 0): [(7, 11)],
        (38, 1): [(3, 35), (5, 33)], (58, 0): [(23, 35)]}
a = h*H//J
b = h*a+1
d = h*b+1
inc = {}
edges = []
for (s, slot), group in plan.items():
    for edge in group:
        assert sum(edge) == s and s % J <= J-h and edge not in edges
        edges.append(edge)
        for i, v in enumerate(edge):
            assert (v, s//J) not in inc and 2 < v < H-2
            inc[v, s//J] = (i, slot)
vertices = sorted({v for v, _ in inc})
assert all(y-x >= 2 for x, y in zip(vertices, vertices[1:]))
for edge in edges:
    for t in range(a):
        assert not all((v, t) in inc for v in edge) or sum(edge)//J == t

rng = Random(7113)
U = {}
for v in vertices:
    rows = []
    for j in range(d-1):
        t, pos = divmod(j, h)
        if (v, t) in inc:
            rows.append([int(pos == 1 and inc[v, t][0] == 0)] + [0]*(b-1))
        else:
            rows.append([rng.randint(-2, 2) for _ in range(b)])
    rows.append([int(i == 0)-sum(row[i] for row in rows) for i in range(b)])
    U[v] = rows

matrices = {}
for edge in edges:
    keep = [j for j in range(d) if j != h*(sum(edge)//J)]
    W = [[x for v in edge for x in U[v][j]] for j in keep]
    det, B = adjugate(W)
    assert all(dot(row, col) == det*(i == j)
               for i, row in enumerate(B) for j, col in enumerate(zip(*W)))
    matrices[edge] = keep, W, det, B

D = lcm(factorial(d), *(r[2] for r in matrices.values()))
p = 1 + 10**6*D**2
m = [p+j*D for j in range(d)]
assert all(gcd(x, y) == 1 for j, x in enumerate(m) for y in m[:j])
P = prod(m)
L = [P//x for x in m]
inv = [pow(k, -1, x) for k, x in zip(L, m)]
q = ceil_root(max(m), g, h)
assert (g-1)*q**h < min(m) and max(m) <= g*q**h < 2*p
R = {}
bound = 0
for edge, (keep, W, det, B) in matrices.items():
    R[edge] = []
    for i, row in enumerate(B):
        r = [exact(sum(x*y*m[j] for x, y, j in zip(row, col, keep)), det)
             for col in zip(*W)]
        R[edge].append(r)
        bound = max(bound, sum(abs(x-p*(i == k)) for k, x in enumerate(r)))
    assert all(dot(row, col) == m[j]*row[k] for row, j in zip(W, keep)
               for k, col in enumerate(zip(*R[edge])))
E = 4*h*a*(d-1)*D
C = E + 2*bound
assert 100*C < p


def solve(edge, slot, z, y):
    keep, W, det, B = matrices[edge]
    o = h*(sum(edge)//J)
    digits = z[o]-slot*q**h
    assert 0 <= digits < q**h
    offsets = []
    for v in edge:
        digits, r = divmod(digits, q)
        u = [0]*d
        for t in range(a):
            if (v, t) in inc:
                i, ell = inc[v, t]
                u[h*t] = q**i*r + (ell*q**h if i == h-1 else 0)
        u[-1] = -sum(u)
        offsets.append(u)
    O = list(map(sum, zip(*offsets)))
    assert digits == 0 and O[o] == z[o] and sum(O) == 0
    eP = dot(L, O)
    assert p*abs(eP) <= E*P
    rhs = [(1-m[j])*(z[j]-O[j]) for j in keep]
    X0 = [exact(dot(row, rhs), det) for row in B]
    assert [dot(row, X0) for row in W] == rhs
    den = P*det
    # Numerators of Y0 = W^{-1} Lambda^{-1} W X0 with denominator den.
    scaled = [x*L[j] for x, j in zip(rhs, keep)]
    Y0 = [dot(row, scaled) for row in B]
    Y = [x % den for x in Y0]
    assert Y[0] == z[o+1]*L[o+1]*det
    Y[b] = det*(y-sum(edge)*P-eP)-Y[0]
    k = [exact(x-x0, den) for x, x0 in zip(Y, Y0)]
    X = [x+dot(row, k) for x, row in zip(X0, R[edge])]
    assert min(X) >= -C and max(X) <= p+C
    assert all((dot(row, X)+O[j]-z[j]) % m[j] == 0 for row, j in zip(W, keep))
    result = []
    for i, v in enumerate(edge):
        x = X[i*b:(i+1)*b]
        out = [dot(row, x)+u for row, u in zip(U[v], offsets[i])]
        point = P*v + dot(L, out)
        assert sum(out) == x[0] and 0 <= point <= H*P
        assert -P <= 4*(point-P*v) <= 5*P
        result.append(point)
    assert result[0] < result[1] and sum(result) == y
    return tuple(result)


def probes(t):
    """Both endpoints of every actual slot, with both carries, plus corners."""
    o = h*t
    ws = {0, P-1}
    assert (g-1)*q**h < m[o] < g*q**h  # final slot strictly truncated
    for slot in range(g):
        for val in [slot*q**h, min(m[o], (slot+1)*q**h)-1]:
            for u in [0, m[o+1]-1]:
                z = [0]*d
                z[o], z[o+1] = val, u
                z[-1] = ((P//2-dot(L, z)) % P)//L[-1]
                w = dot(L, z) % P
                assert (w*inv[o] % m[o], w*inv[o+1] % m[o+1]) == (val, u)
                assert (w < u*L[o+1]) == bool(u)
                ws.add(w)
    return sorted(ws)


def read(y):
    coarse, w = divmod(y, P)
    o = h*(coarse//J)
    z = [w*inv[j] % m[j] for j in range(d)]
    s = (y-z[o+1]*L[o+1])//P
    return s, z[o]//q**h, z


seen = {}
rows = pairs = 0
for (s, slot), group in plan.items():
    o = h*(s//J)
    carries = set()
    for w in probes(s//J):
        if (w*inv[o] % m[o])//q**h != slot:
            continue
        uP = (w*inv[o+1] % m[o+1])*L[o+1]
        carry = int(uP > w)
        carries.add(carry)
        y = w + P*(s+carry)
        assert y//P//J == s//J and 0 <= y < h*H*P and y not in seen
        s2, slot2, z = read(y)
        assert (s2, slot2) == (s, slot)
        solutions = {solve(edge, slot, z, y) for edge in group}
        assert len(solutions) == len(group)
        seen[y] = (s, slot)
        rows += len(group)
        pairs += int(len(group) == 2)
    assert carries == {0, 1}

decoded = set()
for t in range(a):
    empty = hits = unsafe = 0
    got = set()
    for coarse in range(t*J, (t+1)*J):
        for w in probes(t):
            y = w + P*coarse
            s, slot, z = read(y)
            assert s in (coarse, coarse-1) and 0 <= slot < g
            if coarse % J == 0:
                # Never rely on same-block inversion at these boundaries.
                unsafe += int(s//J != t)
                continue
            assert s//J == t and y == w+P*(s+int(z[h*t+1]*L[h*t+1] > w))
            got.add((slot, coarse-s))
            if (s, slot) in plan:
                assert seen[y] == (s, slot)
                decoded.add(y)
                hits += 1
            else:
                assert y not in seen
                empty += 1
    assert len(got) == g*h and unsafe and empty and (hits > 0) == (t < 3)
    print(f"block={t} safe probes at empty slots={empty} filled={hits} "
          f"outside-block inversions at excluded start={unsafe}")
assert decoded == set(seen)
print(f"h={h} H={H} J={J} g={g} actual blocks={a} padded total={b} d={d}")
print("absolute determinants:", *[v[2] for v in matrices.values()])
print(f"targets={len(seen)} paired targets={pairs} exact rows={rows}")
print("PASS: slot endpoints (including truncated last), w=0,P-1, carries=0,1.")
print("Finite probes only. No claim of exhaustive CRT enumeration or asymptotic coverage.")
