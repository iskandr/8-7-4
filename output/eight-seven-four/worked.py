"""Worked examples for Chapters 1–6. Run with python3 worked.py.

The examples print intermediate values, and assertions check the printed book.
No packages beyond the Python standard library are needed.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import comb, dist, log, sqrt

from chapter_one import extra_triangles, ordinary, seven


def rank(rows):
    """Count pivots by exact row elimination over the rationals."""
    matrix = [list(map(Fraction, row)) for row in rows]
    pivots = 0
    for j in range(len(matrix[0])):
        i = next((i for i in range(pivots, len(matrix)) if matrix[i][j]), None)
        if i is None:
            continue
        matrix[pivots], matrix[i] = matrix[i], matrix[pivots]
        pivot = matrix[pivots]
        for k in range(pivots + 1, len(matrix)):
            factor = matrix[k][j] / pivot[j]
            matrix[k] = [a - factor * b for a, b in zip(matrix[k], pivot)]
        pivots += 1
    return pivots


def multiplication():
    y = (5, 6, 7, 8)
    before = seven((1, 2, 3, 4), y)
    after = seven((1, 3, 3, 4), y)
    assert before == ordinary((1, 2, 3, 4), y) == (19, 22, 43, 50)
    assert after == ordinary((1, 3, 3, 4), y) == (26, 30, 43, 50)
    print('§1.1  Strassen, before and after changing one entry', before, after)


def polynomial_product():
    """§1.3 Worked Example: Karatsuba product (a + bt)(c + dt), R(T)=3, Q(T)=2."""
    a, b, c, d = 2, 3, 5, 7
    low, high = a * c, b * d
    middle = (a + b) * (c + d) - low - high
    assert (low, middle, high) == (10, 29, 21) and middle == a * d + b * c
    # 3 x 4 flattening with rows (u, v, w) and columns (ac, ad, bc, bd).
    flat_z = [[1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1]]
    # 2 x 6 flattening with rows (a, b) and columns (uc, ud, vc, vd, wc, wd).
    flat_x = [[1, 0, 0, 1, 0, 0], [0, 0, 1, 0, 0, 1]]
    assert rank(flat_z) == 3 and rank(flat_x) == 2
    print('§1.3  Polynomial product', (low, middle, high),
          '  Flattening ranks (z | xy, x | yz)', (rank(flat_z), rank(flat_x)))


def behrend_sphere():
    """§1.4 Behrend sphere encoding phi(v) = 1 + sum v_t (2b)^t."""
    d, b = 3, 3
    spheres = defaultdict(list)
    for v in product(range(b), repeat=d):
        code = 1 + sum(v[t] * (2 * b) ** t for t in range(d))
        spheres[sum(x * x for x in v)].append(code)
    best_r2, steps = max(spheres.items(), key=lambda kv: len(kv[1]))
    step_set = set(steps)
    # No nontrivial 3-term arithmetic progression on a sphere.
    assert all(x == y for x, y, z in product(steps, repeat=3) if x + y == 2 * z)
    m = max(steps)
    triangles = {(x, x + a, x + 2 * a) for x in range(1, 6) for a in step_set}
    assert len(triangles) == 5 * len(steps) and not extra_triangles(triangles)
    print(f'§1.4  Behrend sphere (d={d}, b={b}, r^2={best_r2})',
          f'size {len(steps)}, max step {m}, {len(triangles)} disjoint triangles')


def cuts():
    """§1.5 Cut-rank table for two wires and four-party shared bit D_2."""
    pairs = list(product(range(2), repeat=2))
    wire_ranks, shared_ranks = [], []
    for rows in [(0, 1), (0, 2), (0, 3)]:
        cols = tuple(i for i in range(4) if i not in rows)
        w_mat = [[0] * 4 for _ in range(4)]
        d_mat = [[0] * 4 for _ in range(4)]
        for i, j in pairs:
            entry = (i, j, i, j)
            r = pairs.index(tuple(entry[p] for p in rows))
            c = pairs.index(tuple(entry[p] for p in cols))
            w_mat[r][c] = 1
        for bit in range(2):
            entry = (bit, bit, bit, bit)
            r = pairs.index(tuple(entry[p] for p in rows))
            c = pairs.index(tuple(entry[p] for p in cols))
            d_mat[r][c] = 1
        wire_ranks.append(rank(w_mat))
        shared_ranks.append(rank(d_mat))
    assert wire_ranks == [4, 1, 4] and shared_ranks == [2, 2, 2]
    print('§1.5  Cut ranks (ij|kl, ik|jl, il|jk)  Two wires', wire_ranks, '  D_2', shared_ranks)


def geometry():
    """§§2.3–2.4 Equilateral triangle + center weights, and 3-4-5 mean width."""
    # §2.3: equilateral triangle of side 1 plus its center.
    verts = [(0.0, 0.0), (1.0, 0.0), (0.5, sqrt(3) / 2), (0.5, 1 / (2 * sqrt(3)))]
    weights = [0.5, 0.5, 0.5, 1 / sqrt(3) - 0.5]
    for i in range(4):
        for j in range(i + 1, 4):
            assert abs(dist(verts[i], verts[j]) - (weights[i] + weights[j])) < 1e-12
    # §2.4 & Problem 2: collinear triple and 3-4-5 right triangle.
    a, b = (0, 0), (5, 0)
    prices = [(dist(a, b) + dist(b, c) + dist(c, a)) / 2 for c in [(2, 0), (1.8, 2.4)]]
    assert prices == [5, 6] and 2 * prices[1] == 12
    print('§2.4  Mean width on segment and 3-4-5 triangle', *prices)


def shadows():
    """§2.6 Missing voxel 000 and Loomis-Whitney inequality."""
    points = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)]
    alphabet = ("CB", "AO", "TR")
    words = ["".join(pair[bit] for pair, bit in zip(alphabet, p)) for p in points]
    assert words == ["CAT", "CAR", "COT", "BAT"]
    pairs = list(product(range(2), repeat=2))
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        def view(voxels):
            return {(v[i], v[j]) for v in voxels}

        assert view(points) == view(points[1:])
        plain = [[0] * 2 for _ in pairs]
        named = [[0] * len(points) for _ in pairs]
        for index, p in enumerate(points):
            row = pairs.index((p[i], p[j]))
            plain[row][p[k]] = named[row][index] = 1
        assert rank(plain) == 2 and rank(named) == 3
    print('§2.6  Each shadow has rank 2 before naming and 3 after. 4 squared <= 3 cubed.')


def network(keys):
    """Return the state after each layer of Batcher's 4-input network, including input."""
    states = [tuple(keys)]
    data = list(keys)
    # Send the smaller record to position i and the larger to j.
    for layer in [((0, 1), (3, 2)), ((0, 2), (1, 3)), ((0, 1), (2, 3))]:
        for i, j in layer:
            data[i], data[j] = sorted((data[i], data[j]))
        states.append(tuple(data))
    return states


def sorting():
    """§3.3 Figure 3.2: Batcher's four-input bitonic sorter."""
    keys = ('A1', 'B2', 'A3', 'B4')
    for ordering in permutations(keys):
        assert network(ordering)[-1] == tuple(sorted(keys))
    print('§3.3  All 24 input orders passed. Each layer for the book example')
    for state in network(keys):
        print('    ', *state)


def soft_counts():
    """§§4.4–4.5 Smith normal form soft count and Proposition 4.4 bound."""
    for m, expected in [(2, Fraction(3, 2)), (4, Fraction(5, 4))]:
        orig = [[1, 1], [1, 1 + m]]
        a = [row[:] for row in orig]
        assert rank(a) == 2 and rank([[x % 2 for x in row] for row in a]) == 1
        a[1] = [x - y for x, y in zip(a[1], a[0])]
        for row in a:
            row[1] -= row[0]
        assert a == [[1, 0], [0, m]]
        count = sum(Fraction(1, a[i][i]) for i in range(2))
        assert count == expected
        # Proposition 4.4 at lambda = 1: ln(2 / count) <= ln ||T||_F - (1/2) ln 2.
        frob_sq = sum(x * x for row in orig for x in row)
        assert log(2 / float(count)) <= 0.5 * log(frob_sq) - 0.5 * log(2)
        print('§4.4  Diagonal', (1, m), '  Soft count at 2', count)


def masked_digit():
    """§5.4 & Problem 9: masked base-5 digit with q = m = 5, u = 7, c = 4."""
    q = m = 5
    u, c = 7, 4
    outputs = []
    for v in range(q):
        b = (v - c) % q
        y = u + q ** m * v
        residue = u + q ** m * c
        assert (y - q ** m * b) % q ** (m + 1) == residue
        assert (y - (q * b) ** m) % q ** (m + 1) == residue
        outputs.append(y)
    assert outputs == [7, 3132, 6257, 9382, 12507]
    assert {y % q for y in outputs} == {2}
    print('§5.4  Five outputs with a single masked residue', outputs)


def witt_addition():
    """§6.3 & Problem 12: length-two Witt addition at p = 3."""
    p = 3
    teich = {0: 0, 1: 1, 2: -1}

    def witt_add(z, d):
        s0 = (z[0] + d[0]) % p
        carry = -sum((comb(p, a) // p) * (z[0] ** (p - a)) * (d[0] ** a) for a in range(1, p))
        s1 = (z[1] + d[1] + carry) % p
        # Verify against Teichmuller lifts modulo p^2.
        lhs = (teich[z[0]] + p * teich[z[1]] + teich[d[0]] + p * teich[d[1]]) % (p * p)
        rhs = (teich[s0] + p * teich[s1]) % (p * p)
        assert lhs == rhs
        return s0, s1

    r1 = witt_add((1, 0), (1, 0))
    r2 = witt_add((2, 0), (2, 0))
    assert r1 == (2, 1) and r2 == (1, 2)
    print('§6.3  Length-two Witt sums at p=3: (1,0)+(1,0)=', r1, '  (2,0)+(2,0)=', r2)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks.')
    multiplication()
    polynomial_product()
    behrend_sphere()
    cuts()
    geometry()
    shadows()
    sorting()
    soft_counts()
    masked_digit()
    witt_addition()
