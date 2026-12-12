"""Finite checks for Eight, Seven, Four (Chapters 3 and 4). Run with python3 board_checks.py.

Cells are tuples, boxes are tuples of inclusive intervals, and a sheet is a
set of cells. These checks are independent of the asymptotic preprint inputs.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb


def cells(shape):
    return list(product(*(range(n) for n in shape)))


def box(u, v):
    return tuple((min(i, j), max(i, j)) for i, j in zip(u, v))


def inside(u, rect):
    return all(lo <= i <= hi for i, (lo, hi) in zip(u, rect))


def examine(shape, sheets, modulus):
    """Compute counts directly, then check the bounding-box and error lemmas."""
    grid = cells(shape)
    a = sum(sum(u in s for s in sheets) % 2 == 0 for u in grid)
    local = Counter(box(u, v) for s in sheets for u, v in combinations(s, 2))
    bad = 0
    for rect in product(*(combinations_with_replacement(range(n), 2) for n in shape)):
        count = sum(comb(sum(inside(u, rect) for u in s), 2) for s in sheets)
        bad += count % modulus != 0
        assert count == sum(value for sub, value in local.items()
                            if all(lo <= x <= y <= hi
                                   for (lo, hi), (x, y) in zip(rect, sub)))
    failed_boxes = sum(value % modulus != 0 for value in local.values())
    assert bool(bad) == bool(failed_boxes)
    assert failed_boxes <= 4 ** len(shape) * bad
    return a, bad


def xor_sheets(n):
    return [{(i, i ^ s) for i in range(n)} for s in range(n)]


def residue_sets(q):
    """The special seven-label table and the general private-label construction."""
    if q == 4:
        return [set(), {1, 2, 3, 4, 5}, {1, 2, 6, 7}, {3, 4, 5, 6, 7}]
    sets = [set() for _ in range(q)]
    for a, b in combinations(range(q), 2):
        shared = {(a, b, i) for i in range(a * b % q)}
        sets[a].update(shared)
        sets[b].update(shared)
    for a in range(q):
        sets[a].update((a, a, i) for i in range((a * a - len(sets[a])) % q))
    return sets


def check_identity(shape, forms, q):
    """Check all polynomial coefficients modulo 2q, then convert to sheets."""
    grid = cells(shape)
    coefficients = Counter()
    sheets = []
    labels = residue_sets(q)
    for form in forms:
        for u, v in product(grid, repeat=2):
            coefficients[box(u, v)] += form[u] * form[v]
        for label in set.union(*labels):
            sheets.append({u for u in grid if label in labels[form[u] % q]})
    for u in grid:
        coefficients[box(u, u)] -= 1
    assert all(c % (2*q) == 0 for c in coefficients.values())
    assert examine(shape, sheets, q) == (0, 0)


def main():
    assert __debug__, "Run without -O to enable the checks."
    for n in (2, 4, 8):
        sheets = xor_sheets(n)
        assert examine((n, n), sheets, 2) == (0, 0)
        a, b = examine((n, n), sheets, 4)
        assert a == 0 and b > 0
        print(f"{n} by {n} XOR board passes parity and fails {b} rectangles mod 4.")
    grid = cells((2, 2))
    patterns = [set(pattern) for size in range(1, 5)
                for pattern in combinations(grid, size)]
    for q, minimum in [(2, 2), (4, 4)]:
        for r in range(1, minimum + 1):
            feasible = [s for s in combinations_with_replacement(patterns, r)
                        if examine((2, 2), s, q) == (0, 0)]
            assert bool(feasible) == (r == minimum)
        print(f"Minimum on the 2 by 2 board modulo {q} is {minimum}.")
    for q in (2, 4, 8, 16):
        sets = residue_sets(q)
        assert all((len(sets[a] & sets[b]) - a*b) % q == 0
                   for a, b in product(range(q), repeat=2))
        # Real and imaginary parts of a product of k complex numbers.
        for k in (2, 3, 4):
            shape = (2,) * k
            forms = [{u: cycle[sum(u) % 4] for u in cells(shape)}
                     for cycle in ((1, 0, -1, 0), (0, 1, 0, -1))]
            check_identity(shape, forms, q)
    print("All intersection tables and 12 square-to-board conversions passed.")


if __name__ == "__main__":
    main()
