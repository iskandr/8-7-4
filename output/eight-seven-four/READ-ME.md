# Eight, Seven, Four

[Open the book](eight-seven-four.pdf) · [Try the lab](lab.html) · [Edit the source](eight-seven-four.tex)

The ordinary rule for multiplying two 2 × 2 matrices uses **eight** scalar multiplications. Strassen uses **seven**. Reverse the question. If someone offers to multiply two matrices for you, how many independent products can you coax out of the result?

For one 2 × 2 multiplication the answer is two. Double the side length *s* times starting at one. The *s*th root of the number of products you can recover tends to **four**. Chapter 1 explains why. Problem 13 finishes the argument for a single copy.

## Where to start

You’ll use linear maps, matrix rank, logarithms and basic algorithms. Later chapters use some calculus and probability. The preface links to eleven optional notes, including the quantum conversion model, carry-save adders, and the number theory used later. No physics course is assumed.

| If you’re curious about… | Read | Try |
| --- | --- | --- |
| Why seven products suffice | [§§1.1–1.3](eight-seven-four.pdf#page=5), pp. 1–5 | [Multiply](lab.html#multiply) and [Layers](lab.html#layers) |
| A spellchecker with a tiny vocabulary | [§1.4](eight-seven-four.pdf#page=10), pp. 6–8 | [Extract](lab.html#triangles), then look at the voxels on p. 16 |
| A square that defeats a rule for triangles | [Chapter 2](eight-seven-four.pdf#page=14), pp. 10–20 | [Measure](lab.html#rulers) and Problems 2–4 |
| The price of computing a Fourier transform | [§2.7](eight-seven-four.pdf#page=23), pp. 19–20 | Problem 11 |
| A computation checking its own work | [Chapter 3](eight-seven-four.pdf#page=25), pp. 21–24 | [Verify](lab.html#historytrace) and Problem 5 |
| How two changes can halve the rank | [Chapter 4](eight-seven-four.pdf#page=29), pp. 25–33 | [Perturb](lab.html#errors) and Problems 6–8 |

From Chapter 4, choose [prime counts](eight-seven-four.pdf#page=38) (pp. 34–40), [prime powers in a sum](eight-seven-four.pdf#page=45) (pp. 41–48) or [loops and polynomial relations](eight-seven-four.pdf#page=53) (pp. 49–53). Each chapter works through an example and outlines a research argument. [Chapter 8](eight-seven-four.pdf#page=58) has thirteen problems, worked solutions and a guide to the papers ([§8.4](eight-seven-four.pdf#page=61) links to the formalization notes). [Chapter 9](eight-seven-four.pdf#page=62) (pp. 58–65) explores four applications of the same tools to open problems in cryptography.

Page numbers in the text are printed page numbers. Links count the four front pages too. Keep `lab.html` beside `eight-seven-four.pdf`. All six experiments run offline.

## Check the examples

Run these commands here with Python 3.9 or later. They use only the standard library.

```sh
python3 -B chapter_one.py
python3 -B worked.py
python3 -B trace.py
python3 -B examples.py
python3 -B board_checks.py
```

The first two scripts check Strassen’s identity, Problem 13’s $15^2$ hyperplane pairs over $\mathbb{F}_2$, the spellchecker, Behrend’s sphere, the leading coefficient, the §1.5 cut table, the missing voxel, Batcher’s network, the soft rank calculations, the masked digit, and length-two Witt addition. The last three check Chapter 3’s AND-gate tensor, signed counts, and memory trace (`trace.py`), Chapter 4’s rank halving, XOR sums of squares, an extended Theorem 4.4 rounding test, and Chapter 9’s cryptography checks (`examples.py`), and §4.3’s symmetrized tensor alongside the combinatorial grid/sheet reformulation from `marking-a-board.tex` (`board_checks.py`). These are finite checks. The asymptotic arguments are in the book and the cited papers.

## Rebuild the book

With TeX Live installed, run three passes to settle the contents and links. The figures are drawn in TikZ inside the source file.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error eight-seven-four.tex || break
done
```
