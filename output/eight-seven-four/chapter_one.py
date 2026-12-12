"""Exact checks for Eight, Seven, Four. Python 3.9+ with no dependencies."""
from collections import Counter
from itertools import product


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
    steps = {1, 2, 4, 5}
    assert all(a == b for a, b, c in product(steps, repeat=3) if a+b == 2*c)
    triangles = {(x, x+a, x+2*a) for x in range(1, 6) for a in steps}
    assert not extra_triangles(triangles)
    print("The extra term is (3, 4, 7). The progression-free example keeps 20 terms.")
    # Rank of the repeated two-by-two slice equals twice rank(A) over F_2.
    ranks = Counter()
    for a, b, c, d in product(range(2), repeat=4):
        r = 2 if (a*d-b*c) % 2 else int(any((a,b,c,d)))
        ranks[2*r] += 1
    assert ranks == {0: 1, 2: 9, 4: 6}
    print("Slice ranks over the two-element field and their frequencies", dict(ranks))
    for n in (2, 4, 8, 16):
        x = [i+2 for i in range(n)]
        y = [i*i-3 for i in range(n)]
        direct = [sum(x[i]*y[i ^ s] for i in range(n)) for s in range(n)]
        transformed = walsh([a*b for a, b in zip(walsh(x), walsh(y))])
        assert transformed == [n*c for c in direct]
    print("All four Walsh convolution examples verified.")


if __name__ == '__main__':
    main()
