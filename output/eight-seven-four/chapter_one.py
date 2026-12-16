"""Exact checks for Eight, Seven, Four. Python 3.9+ with no dependencies."""
from collections import Counter
from itertools import combinations, product


def seven(x, y):
    a, b, c, d = x
    e, f, g, h = y
    p1 = (a+d)*(e+h)
    p2 = (c+d)*e
    p3 = a*(f-h)
    p4 = d*(g-e)
    p5 = (a+b)*h
    p6 = (c-a)*(e+f)
    p7 = (b-d)*(g+h)
    return p1+p4-p5+p7, p3+p5, p2+p4, p1-p2+p3+p6


def ordinary(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def extra_triangles(triples):
    edges_x = {(i, j) for i, j, k in triples}
    edges_y = {(j, k) for i, j, k in triples}
    edges_z = {(k, i) for i, j, k in triples}
    kept = {(i, j, k) for i, j in edges_x for mid, k in edges_y
            if j == mid and (k, i) in edges_z}
    return kept - triples


def walsh(xs):
    return [sum((-1)**bin(i & a).count('1') * x for i, x in enumerate(xs))
            for a in range(len(xs))]


def rank_f2(matrix):
    m = [row[:] for row in matrix]
    r = 0
    for j in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][j]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(len(m)):
            if i != r and m[i][j]:
                m[i] = [a ^ b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def verify_no_d3_over_f2():
    """Problem 13: check all 15^2 hyperplane pairs (V, W) over F_2 for Q(M_2) = 2."""
    nonzero = [m for m in product(range(2), repeat=4) if any(m)]

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b)) % 2

    def tr_xyz(x, y, z):
        # x = (x00, x01, x10, x11), etc.
        yz = (
            (y[0]*z[0] + y[1]*z[2]) % 2, (y[0]*z[1] + y[1]*z[3]) % 2,
            (y[2]*z[0] + y[3]*z[2]) % 2, (y[2]*z[1] + y[3]*z[3]) % 2,
        )
        return (x[0]*yz[0] + x[1]*yz[2] + x[2]*yz[1] + x[3]*yz[3]) % 2

    def hyperplane_basis(normal):
        basis, span = [], {(0, 0, 0, 0)}
        for m in nonzero:
            if dot(normal, m) == 0 and m not in span:
                basis.append(m)
                span = span | {tuple(a ^ b for a, b in zip(m, s)) for s in span}
                if len(basis) == 3:
                    return basis
        raise AssertionError("Expected a 3-dimensional hyperplane")

    bases = [hyperplane_basis(h) for h in nonzero]
    for v_basis in bases:
        for w_basis in bases:
            rank1 = []
            for x in nonzero:
                mat = [[tr_xyz(x, y, z) for z in w_basis] for y in v_basis]
                if rank_f2(mat) == 1:
                    col = next(j for j in range(3) if any(mat[i][j] for i in range(3)))
                    left = [mat[i][col] for i in range(3)]
                    right = next(row for row in mat if any(row))
                    rank1.append((left, right))
            for a, b, c in combinations(rank1, 3):
                assert not (
                    rank_f2([a[0], b[0], c[0]]) == 3
                    and rank_f2([a[1], b[1], c[1]]) == 3
                ), "Found an impossible D_3 restriction over F_2"
    return len(bases) ** 2


def main():
    if not __debug__:
        raise RuntimeError("Use python3 without -O to enable the checks")
    # Bilinearity makes testing all pairs of basis vectors sufficient.
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    for x, y in product(basis, repeat=2):
        assert seven(x, y) == ordinary(x, y)
    print("All 16 basis pairs verified.")
    seeds = {(3, 4, 5), (1, 4, 7), (3, 5, 7)}
    assert extra_triangles(seeds) == {(3, 4, 7)}
    dictionary = {tuple(word) for word in ("CAR", "BAT", "COT")}
    assert extra_triangles(dictionary) == {tuple("CAT")}
    assert all(not extra_triangles(dictionary - {word}) for word in dictionary)
    # Leading coefficient in Section 1.4. Plain deletion would leave one more term.
    degrees = {}
    for i, j, k in product((1, 2), repeat=3):
        degree = (i*i + 2*i*j) + (j*j + 2*j*(k-4)) + ((k-4)**2 + 2*(k-4)*i)
        assert degree == (i+j+k-4)**2
        degrees[i, j, k] = degree
    constant = {t for t in degrees if degrees[t] == 0}
    assert len(constant) == 3 and extra_triangles(constant) == {(1, 1, 1)}
    assert degrees[1, 1, 1] == 1
    steps = {1, 2, 4, 5}
    assert all(a == b for a, b, c in product(steps, repeat=3) if a+b == 2*c)
    triangles = {(x, x+a, x+2*a) for x in range(1, 6) for a in steps}
    assert not extra_triangles(triangles)
    print("The extra word is CAT, the triangle (3, 4, 7). The progression-free example keeps 20 terms.")
    # Rank of the repeated two-by-two slice equals twice rank(A) over F_2.
    ranks = Counter()
    for a, b, c, d in product(range(2), repeat=4):
        r = 2 if (a*d-b*c) % 2 else int(any((a,b,c,d)))
        ranks[2*r] += 1
    assert ranks == {0: 1, 2: 9, 4: 6}
    print("Slice ranks over the two-element field and their frequencies", dict(ranks))
    pairs_checked = verify_no_d3_over_f2()
    assert pairs_checked == 225
    print(f"Problem 13 verified over F_2: all {pairs_checked} hyperplane pairs exclude D_3.")
    for n in (2, 4, 8, 16):
        x = [i+2 for i in range(n)]
        y = [i*i-3 for i in range(n)]
        direct = [sum(x[i]*y[i ^ s] for i in range(n)) for s in range(n)]
        transformed = walsh([a*b for a, b in zip(walsh(x), walsh(y))])
        assert transformed == [n*c for c in direct]
    print("All four Walsh convolution examples verified.")


if __name__ == '__main__':
    main()
