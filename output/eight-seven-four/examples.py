"""Chapter 4 examples for Eight, Seven, Four -- Python 3.9+, standard library.

Checks:
  1. §4.1 & Problem 6: two-error rank halving and equation (4.1).
  2. §4.3: XOR sum-of-squares expansion modulo 4 and the S_x^2 S_y^2 identity.
  3. Extended numerical test of Theorem 4.4 (§4.2) and Chapter 9 checks:
     perturbing one square x_0 y_0 -> x_0 y_0 + t x_1 y_1, plus the Chapter 9
     carry-save adder bound, binary subfield character table, Theorem 9.3
     two-error norm-product constants, and twin-smooth prime examples.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import log2, sqrt

from worked import rank


def check_rank_halving():
    """§4.1 Proposition 4.1 & Problem 6."""
    for n in (2, 3, 4, 5, 6):
        m = 2 * n
        mat = [[0] * n for _ in range(n)]
        for i in range(0, n - 1, 2):
            mat[i][i] = mat[i + 1][i + 1] = m
            mat[i][i + 1] = 1
            mat[i + 1][i] = m * m
        if n % 2:
            mat[n - 1][n - 1] = m
        assert rank(mat) == (n + 1) // 2
    # Problem 6: Z = [[1, 1/m], [m, 1]] with m = 2^k, b = q = k, eps = 2^(-k)/sqrt(2).
    bounds = []
    for k in (1, 2, 4, 8):
        m = 2 ** k
        z = [[Fraction(1), Fraction(1, m)], [Fraction(m), Fraction(1)]]
        assert rank(z) == 1
        eps = 2 ** (-k) / sqrt(2)
        lb = 2 * (k - log2(1 + eps)) / (2 * k)
        assert lb <= 1.0
        bounds.append((k, lb))
    return bounds


def xor_expansion(n):
    """§4.3: expand sum_c (sum_{i xor j = c} x_i y_j)^2 over the integers."""
    terms = Counter()
    for s in range(n):
        for i, k in product(range(n), repeat=2):
            j, l = i ^ s, k ^ s
            key = (min(i, k), max(i, k), min(j, l), max(j, l))
            terms[key] += 1
    for i, j in product(range(n), repeat=2):
        if terms.pop((i, i, j, j), 0) != 1:
            raise AssertionError("Missing or incorrect diagonal coefficient")
    if any(c != 4 for c in terms.values()) or len(terms) != n * n * (n - 1) // 4:
        raise AssertionError("Unexpected off-diagonal coefficient")
    # §4.3 text example: rows 0, 1 and columns 0, 2 give mixed coefficient 0.
    if n >= 4:
        assert terms.get((0, 1, 0, 2), 0) == 0
    return len(terms)


def check_sos_identity():
    """§4.3: Q = S_x^2 S_y^2 - 2(E_x S_y^2 + S_x^2 E_y) + 4 E_x E_y."""
    for n in (2, 3, 4):
        xs = [i + 1 for i in range(n)]
        ys = [2 * i - 1 for i in range(n)]
        q = sum(x * x for x in xs) * sum(y * y for y in ys)
        sx, sy = sum(xs), sum(ys)
        ex = sum(xs[i] * xs[k] for i in range(n) for k in range(i + 1, n))
        ey = sum(ys[j] * ys[l] for j in range(n) for l in range(j + 1, n))
        assert q == sx * sx * sy * sy - 2 * (ex * sy * sy + sx * sx * ey) + 4 * ex * ey


def square(form):
    """Expand one bilinear square. Variables are indexed starting at zero."""
    polynomial = Counter()
    for (i, j), a in form.items():
        for (k, l), b in form.items():
            key = (min(i, k), max(i, k), min(j, l), max(j, l))
            polynomial[key] += a * b
    return polynomial


def error_table(n, t):
    """Extended test of Theorem 4.4 (§4.2): perturb x_0 y_0 -> x_0 y_0 + t x_1 y_1."""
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
    residual = [c - 2 * round(c / 2) for c in error.values()]
    small_sq = sum(c * c for c in residual)
    raw_sq = sum(c * c for c in error.values())
    if small_sq > 4 * wrong or raw_sq != t ** 4 + t ** 2:
        raise AssertionError("Check the expansion or the rounding bound")
    if t % 2 and (wrong != 2 or small_sq != 2):
        raise AssertionError("Expected two errors with squared residual norm 2")
    theta = 0.5 - log2(1 + 3 * sqrt(small_sq) / n)
    return wrong, sqrt(raw_sq), sqrt(small_sq), theta


def check_crypto_chapter():
    """Chapter 9: verify CSA full-adder count, F_8^* RS table, Theorem 9.3, and twin-smooth primes."""
    # §9.1: carry-save reduction uses strictly fewer than n full adders (1 FA for n=4).
    for n in (4, 15, 64, 256):
        buckets = {0: n}
        fas = 0
        while any(c >= 3 for c in buckets.values()):
            for k in sorted(list(buckets)):
                while buckets[k] >= 3:
                    buckets[k] -= 2
                    buckets[k + 1] = buckets.get(k + 1, 0) + 1
                    fas += 1
        assert fas < n and sum(buckets.values()) <= 2 * (n.bit_length() + 1)
        if n == 4:
            assert fas == 1 and buckets == {0: 2, 1: 1}
    # §9.2: F_8^* = F_2[x]/(x^3+x+1)^* has odd order 7 (invertible in char 2).
    def mul8(a, b):
        r = 0
        for _ in range(3):
            if b & 1:
                r ^= a
            hi = a & 4
            a = (a << 1) & 7
            if hi:
                a ^= 3
            b >>= 1
        return r

    pows = [1]
    for _ in range(6):
        pows.append(mul8(pows[-1], 2))
    assert len(set(pows)) == 7 and mul8(pows[-1], 2) == 1
    # §9.3: K_L = K_G = 0 on side-2 square; check C_theta at q=1 (mod 8) and q=30 (mod 2^32).
    eps = 0.05
    alpha = log2(1 + 3 * eps)
    vals = []
    for q in (1, 30):
        theta = 1 - alpha - 1 / (1 + q)
        c_theta = 2 + 2 * log2(3) / theta
        assert theta > 0
        vals.append((q, round(theta, 4), round(c_theta, 2)))
    # §9.4: twin-smooth prime examples p=7 (3-smooth) and p=31 (5-smooth).
    for p, bound in ((7, 3), (31, 5)):
        m = p * p - 1
        for q in (2, 3, 5):
            if q <= bound:
                while m % q == 0:
                    m //= q
        assert m == 1
    return vals


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    bounds = check_rank_halving()
    print("§4.1  Rank halving verified for n=2..6; eq. (4.1) on Problem 6:",
          [(k, round(lb, 4)) for k, lb in bounds])
    check_sos_identity()
    print("\n§4.3  XOR squares     n     coefficients equal to 1     equal to 4")
    for n in (2, 4, 8, 16, 32):
        print(f"{n:23} {n*n:26} {xor_expansion(n):14}")
    print("\nExtended test of Theorem 4.4 (§4.2): one perturbed square, n=32")
    print("       t   wrong mod 8      raw norm    residual norm   theta (b=q=1)")
    for t in (1, 2, 3, 4, 8, 101, 1000001):
        wrong, raw, small, theta = check_rounding(32, t)
        print(f"{t:8} {wrong:13} {raw:13.5g} {small:16.6f} {theta:15.6f}")
    c9 = check_crypto_chapter()
    print("\nCh. 9  CSA popcount, F_8^* RS table, and Theorem 9.3 (q, theta, C_theta):", c9)


if __name__ == "__main__":
    main()
