"""Section 7.4. Exhaust individual finite tables and Bernoulli subsets.
The disjoint comparison tests only a local incidence pattern.
The limiting integer construction is proved in Theorem 7.2.
All probability calculations use exact integer coefficients.
"""
from collections import defaultdict, Counter
from itertools import combinations_with_replacement as multisets, combinations
from math import comb

if not __debug__:
    raise RuntimeError("Tests require assertions")


def hit(rows):
    # Sum p^k (1-p)^(v-k) over every successful choice, then expand.
    vertices = sorted(set().union(*rows))
    n = len(vertices)
    result = Counter()
    for k in range(n+1):
        count = sum(any(r <= set(choice) for r in rows)
                    for choice in combinations(vertices, k))
        for i in range(n-k+1):
            result[k+i] += count * (-1)**i * comb(n-k, i)
    return {k: result[k] for k in sorted(result) if result[k]}


def pairs():
    count = 0
    for size in range(1, 10):
        for A in combinations(range(9), size):
            tables = defaultdict(list)
            for x, y in multisets(A, 2):
                tables[x+y].append({x, y})
            for s, rows in tables.items():
                assert all(a.isdisjoint(b) for a, b in combinations(rows, 2))
                assert len({max(r)-min(r) for r in rows}) == len(rows)
                assert all({(s-d)//2, (s+d)//2} == r
                           for r in rows for d in [max(r)-min(r)])
                # Exact hit probability, accounting for diagonal rows.
                p = {0: 1}
                for r in rows:
                    old = p.copy()
                    for k, c in old.items():
                        p[k+len(r)] = p.get(k+len(r), 0)-c
                assert hit(rows) == {k: -c for k, c in p.items() if k and c}
                count += 1
    print("h=2 nonempty subsets of I_8=511, nonempty tables checked=", count)


def triples(q):
    D = 3*q
    A = [4*(i+D*(i*i % q)+D**2*(i**3 % q))+e for i in range(q) for e in range(2)]
    assert len(set(A)) == 2*q and 0 <= min(A) <= max(A) <= 36*q**3
    tables = defaultdict(list)
    for row in multisets(A, 3):
        tables[sum(row)].append(row)
    good = defaultdict(list)
    for s, table in tables.items():
        bases = {tuple(x//4 for x in row) for row in table}
        assert len(bases) == 1
        b, = bases
        if len(set(b)) < 3:
            continue
        good[b].append((s % 4, len(table)))
        if len(table) == 3:
            rows = list(map(set, table))
            assert len(set().union(*rows)) == 6
            assert all(len(a | b) == 5 for a, b in combinations(rows, 2))
            assert hit(rows) == {3: 3, 5: -3, 6: 1}
    assert len(good) == comb(q, 3)
    assert all(sorted(row) == [(0,1),(1,3),(2,3),(3,1)] for row in good.values())
    print(f"Q={q}, total addresses with rows={len(tables)}, "
          f"distinct-base triples={len(good)}, overlapping tables={2*len(good)}")


if __name__ == "__main__":
    pairs()
    for q in (5, 7, 11, 17, 23):
        triples(q)
    disjoint = hit([{0, 1, 2}, {3, 4, 5}, {6, 7, 8}])
    assert disjoint == {3: 3, 6: -3, 9: 1}
    print("Three disjoint rows hit polynomial, exponent:coefficient", disjoint)
    print("PASS finite incidence and hit identities only.")
