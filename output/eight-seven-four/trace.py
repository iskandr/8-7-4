"""Small exact checks for Eight, Seven, Four (Chapter 3: Checking a computation against itself).

This script checks the AND-gate tensor (§3.2), the optional-checkbox signed
count (§3.2 and Problem 5), the five-record memory trace (§3.3), and the
two-branch subtraction Z - F (§3.5). Run with Python 3.9 or later.
"""
from itertools import product


def and_gate_tensor(x, y, z):
    """§3.2: the 3-tensor A_{xyz} equal to 1 iff z = x AND y."""
    return int(z == (x & y))


def signed_count(free):
    """§3.2 Worked Example: an optional checkbox on a no vote (g=1)."""
    return sum((-1) ** g for g, z in product(range(2), repeat=2)
               if z == 0 or (free and g == 1))


def problem5_sum(r):
    """Problem 5: three histories (+1, +1, -1) with r free bits on the last."""
    return 1 + 1 - sum(1 for _ in product(range(2), repeat=r))


def memory_errors(last):
    """§3.3 Figure 3.1: check consistency between accesses after sorting."""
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
    """§3.5: the second branch gets either one or two witnesses per contribution."""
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
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks.')
    bits = list(product(range(2), repeat=2))
    extensions = [sum(and_gate_tensor(x, y, z) for z in range(2)) for x, y in bits]
    assert extensions == [1, 1, 1, 1]
    assert sum(and_gate_tensor(x, y, z) for x, y, z in product(range(2), repeat=3)) == 4
    assert (signed_count(False), signed_count(True)) == (0, -1)
    assert [problem5_sum(r) for r in range(4)] == [1, 0, -2, -6]
    assert memory_errors(7) == [(5, 'A', 2, 7)] and not memory_errors(2)
    assert subtract_plan() == [[1, 0], [0, 1]]
    assert subtract_plan(True) == [[3, -1], [5, 4]]
    print('§3.2  AND-gate tensor extensions for inputs 00, 01, 10, 11', extensions)
    print('§3.2  Signed count before and after freeing one bit', signed_count(False), signed_count(True))
    print('§3.3  Stale read (time, cell, expected, observed)', memory_errors(7))
    print('§3.3  After repair', memory_errors(2))
    print('§3.5  Z - F with unique histories', subtract_plan())
    print('§3.5  Z - F with a free bit in the second branch', subtract_plan(True))
