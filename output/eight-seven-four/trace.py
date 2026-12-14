"""Small exact checks for Eight, Seven, Four, pages 23–29 and 57.

This script illustrates the verifier and the two branches. It does not
implement the acceleration theorem. Run with Python 3.9 or later.
"""
from itertools import product


def formula(x, y, z, b):
    """Check z = x AND y, b = NOT z, and b = 1."""
    return all((not x or not y or z, x or not z, y or not z,
                b or z, not b or not z, b))


def signed_count(free):
    """A helper bit is permitted to vary on the negative branch if free."""
    return sum((-1)**g for g, z in product(range(2), repeat=2)
               if z == 0 or (free and g == 1))


def memory_errors(last):
    """Check consistency between accesses. The time-order program is fixed."""
    events = [(1, 'A', 0, 7), (2, 'B', 0, 4), (3, 'A', 7, 2),
              (4, 'B', 4, 4), (5, 'A', last, last)]
    previous = {}
    errors = []
    for time, cell, old, new in sorted(events, key=lambda r: (r[1], r[0])):
        expected = previous.get(cell, 0)
        if old != expected:
            errors.append((time, cell, expected, old))
        previous[cell] = new
    return errors


def subtract_plan(extra_bit=False):
    """The second branch gets either one or two witnesses per contribution."""
    plan = ((2, -1), (5, 3))
    result = []
    for a in range(2):
        row = []
        for b in range(2):
            f = plan[a][b]
            z = int(a == b) + sum(f for _ in range(2 if extra_bit else 1))
            row.append(z - f)
        result.append(row)
    return result


if __name__ == '__main__':
    bits = list(product(range(2), repeat=2))
    counts = [sum(formula(x, y, z, b) for z, b in bits) for x, y in bits]
    assert counts == [1, 1, 1, 0]
    assert (signed_count(False), signed_count(True)) == (0, -1)
    assert memory_errors(7) == [(5, 'A', 2, 7)] and not memory_errors(2)
    assert subtract_plan() == [[1, 0], [0, 1]]
    assert subtract_plan(True) == [[3, -1], [5, 4]]
    print('Extensions for inputs 00, 01, 10, 11', counts)
    print('Signed count before and after freeing one bit', signed_count(False), signed_count(True))
    print('Stale read (time, cell, expected, observed)', memory_errors(7))
    print('After repair', memory_errors(2))
    print('Z - F with unique histories', subtract_plan())
    print('Z - F with a free bit in the second branch', subtract_plan(True))
