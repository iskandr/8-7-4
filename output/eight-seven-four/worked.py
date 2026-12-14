"""Eight worked examples from the opening chapters. Run with python3 worked.py.

The examples print intermediate values, and assertions check the printed book.
No packages beyond the Python standard library are needed.
"""
from fractions import Fraction
from itertools import permutations, product
from math import dist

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
    print(' 4  Strassen, before and after changing one entry', before, after)


def wires_and_polynomials():
    a, b = 2, 3
    c, d = 5, 7
    same = a*c + b*d
    crossed = a*d + b*c
    total = (a+b)*(c+d)
    assert (same, crossed, total) == (31, 29, 60)
    print('10  Equal, different and unrestricted', same, crossed, total)
    low, high = a*c, b*d
    middle = total - low - high
    assert middle == crossed
    rows = [[1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1]]
    assert rank(rows) == 3
    print('14  Polynomial coefficients', low, middle, high, '  Row rank', rank(rows))


def steps(base):
    return sorted(1 + i + base*j + base**2*k for i, j, k in permutations((2, 1, 0)))


def triangles():
    small = {(x, x+a, x+2*a) for x in range(1, 4) for a in (1, 3)}
    assert len(small) == 6 and not extra_triangles(small)
    assert steps(3) == [6, 8, 12, 16, 20, 22]
    safe = steps(6)
    assert safe == [9, 14, 39, 49, 74, 79]
    assert all(i == j for i, j, k in product(safe, repeat=3) if i+j == 2*k)
    large = {(x, x+a, x+2*a) for x in range(1, 80) for a in safe}
    assert len(large) == 474 and not extra_triangles(large)
    assert max(k for i, j, k in large) == 237
    print('17  Safe steps', safe, '  Triangles in the two examples', len(small), len(large))


def cuts():
    pairs = list(product(range(2), repeat=2))
    ranks = []
    for rows in [(0, 1), (0, 2), (0, 3)]:
        cols = tuple(i for i in range(4) if i not in rows)
        matrix = [[0]*4 for _ in range(4)]
        for i, j in pairs:
            entry = (i, j, i, j)
            row = pairs.index(tuple(entry[p] for p in rows))
            col = pairs.index(tuple(entry[p] for p in cols))
            matrix[row][col] = 1
        ranks.append(rank(matrix))
    assert ranks == [4, 1, 4]
    print('20  Ranks for ij, ik and il against the other pair', ranks)


def network(keys):
    """Return the state after each layer, including the input."""
    states = [tuple(keys)]
    data = list(keys)
    # Send the smaller record to position i and the larger to j.
    for layer in [((0, 1), (3, 2)), ((0, 2), (1, 3)), ((0, 1), (2, 3))]:
        for i, j in layer:
            data[i], data[j] = sorted((data[i], data[j]))
        states.append(tuple(data))
    return states


def sorting():
    keys = ('A1', 'B2', 'A3', 'B4')
    for ordering in permutations(keys):
        assert network(ordering)[-1] == tuple(sorted(keys))
    print('26  All 24 input orders passed. Each layer for the book example')
    for state in network(keys):
        print('    ', *state)


def geometry():
    a, b = (0, 0), (5, 0)
    prices = []
    for c in [(2, 0), (1.8, 2.4)]:
        prices.append((dist(a, b) + dist(b, c) + dist(c, a))/2)
    assert prices == [5, 6] and 2*prices[1] == 12
    print('31  Shared bit on the line and on the triangle', *prices)


def shadows():
    points = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)]
    pairs = list(product(range(2), repeat=2))
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        plain = [[0]*2 for _ in pairs]
        named = [[0]*len(points) for _ in pairs]
        for index, p in enumerate(points):
            row = pairs.index((p[i], p[j]))
            plain[row][p[k]] = named[row][index] = 1
        assert rank(plain) == 2 and rank(named) == 3
    print('34  Each shadow has rank 2 before naming and 3 after. 4 squared <= 3 cubed.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks.')
    multiplication()
    wires_and_polynomials()
    triangles()
    cuts()
    sorting()
    geometry()
    shadows()
