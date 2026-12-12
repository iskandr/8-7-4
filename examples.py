"""Examples for How Far Does an Index Travel? -- Python 3.9+, standard library.

Run python3 examples.py for the XOR expansions and a controlled failure
of a coefficient identity. These experiments do not assume the preprints.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import log2, sqrt


def xor_expansion(n):
    """Page 15. Expand sum_s (sum_{i xor j=s} x_i y_j)^2 over the integers."""
    terms = Counter()
    for s in range(n):
        for i, k in product(range(n), repeat=2):
            j, l = i ^ s, k ^ s
            # A monomial is unchanged by exchanging its x's or its y's.
            key = (min(i, k), max(i, k), min(j, l), max(j, l))
            terms[key] += 1
    for i, j in product(range(n), repeat=2):
        if terms.pop((i, i, j, j), 0) != 1:
            raise AssertionError("Missing or incorrect diagonal coefficient")
    if any(c != 4 for c in terms.values()) or len(terms) != n * n * (n - 1) // 4:
        raise AssertionError("Unexpected off-diagonal coefficient")
    return len(terms)


def square(form):
    """Expand one bilinear square. Variables are indexed starting at zero."""
    polynomial = Counter()
    for (i, j), a in form.items():
        for (k, l), b in form.items():
            key = (min(i, k), max(i, k), min(j, l), max(j, l))
            polynomial[key] += a * b
    return polynomial


def error_table(n, t):
    """Sparse calculation of Z - T on page 20.

    In the naive n^2-square expression for Q replace x_0 y_0 by
    x_0 y_0 + t x_1 y_1. The other n^2 - 1 squares cancel from P-Q.
    """
    if n < 2:
        raise ValueError("The example uses two variables in each list.")
    delta = square({(0, 0): 1, (1, 1): t})
    delta.subtract(square({(0, 0): 1}))
    error = {}
    for (i, k, j, l), c in delta.items():
        if not c:
            continue
        xs = {(i, k), (k, i)}
        ys = {(j, l), (l, j)}
        for (a, b), (u, v) in product(xs, ys):
            error[a, u, b, v] = Fraction(c, len(xs) * len(ys))
    return sum(c % 8 != 0 for c in delta.values()), error


def check_rounding(n, t):
    wrong, error = error_table(n, t)
    if any(c.denominator > 2 for c in error.values()):
        raise AssertionError("Expected half-integral entries")
    # Changing Z-T to T-Z just reverses the signs. Ties may go either way.
    residual = [c - 2 * round(c / 2) for c in error.values()]
    small_sq = sum(c * c for c in residual)
    raw_sq = sum(c * c for c in error.values())
    if small_sq > 4 * wrong or raw_sq != t**4 + t**2:
        raise AssertionError("Check the expansion or the rounding bound")
    if t % 2 and (wrong != 2 or small_sq != 2):
        raise AssertionError("Expected two errors with squared residual norm 2")
    theta = 0.5 - log2(1 + 3 * sqrt(small_sq) / n)
    return wrong, sqrt(raw_sq), sqrt(small_sq), theta


def main():
    print("XOR squares (p. 15)    n     coefficients equal to 1     equal to 4")
    for n in (2, 4, 8, 16, 32):
        print(f"{n:24} {n*n:26} {xor_expansion(n):14}")
    print("\nOne perturbed square, n=32 (pp. 20 and 30)")
    print("       t   wrong mod 8      raw norm    residual norm   theta (b=q=1)")
    for t in (1, 2, 3, 4, 8, 101, 1000001):
        wrong, raw, small, theta = check_rounding(32, t)
        print(f"{t:8} {wrong:13} {raw:13.5g} {small:16.6f} {theta:15.6f}")


if __name__ == "__main__":
    main()
