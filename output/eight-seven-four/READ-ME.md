# Eight, Seven, Four

[Open the book](eight-seven-four.pdf) · [Try the lab](lab.html) · [Edit the source](eight-seven-four.tex)

The ordinary rule for multiplying two 2 × 2 matrices uses **eight** scalar multiplications. Strassen uses **seven**. Reverse the question. If someone offers to multiply two matrices for you, how many independent products can you coax out of the result?

For one 2 × 2 multiplication the answer is two. Double the side length *s* times starting at one. The *s*th root of the number of products you can recover tends to **four**. Chapter 1 explains why. Problem 13 finishes the argument for a single copy.

## Where to start

You’ll use linear maps, matrix rank, logarithms and basic algorithms. Later chapters use some calculus and probability. A short [Preliminaries](eight-seven-four.pdf#page=7) chapter reviews fields, matrix products, tensors and limiting rates, and the preface links to nine optional background notes (including quantum states and the number theory used later). No physics course is assumed.

| If you’re curious about… | Read | Try |
| --- | --- | --- |
| Why seven products suffice | [§§1.1–1.3](eight-seven-four.pdf#page=9), pp. 1–7 | [Multiply](lab.html#multiply) and [Layers](lab.html#layers) |
| Ghost triangles and a small spellchecker | [§1.4](eight-seven-four.pdf#page=15), pp. 7–12 | [Extract](lab.html#triangles), then look at the voxels on p. 28 |
| Strassen’s asymptotic spectrum & the eñe product | [§1.5](eight-seven-four.pdf#page=20), pp. 12–17 | Tables in §1.5 and Problem 1 |
| A square that defeats a rule for triangles | [Chapter 2](eight-seven-four.pdf#page=26), pp. 18–36 | [Measure](lab.html#rulers) and Problems 2–4 |
| VP vs. VNP, sunflowers, and Fourier transforms | [§2.8](eight-seven-four.pdf#page=40), pp. 32–36 | Problems 11 and 14 |
| A computation checking its own work | [Chapter 3](eight-seven-four.pdf#page=45), pp. 37–43 | [Verify](lab.html#historytrace) and Problem 5 |
| How two changes can halve the rank | [Chapter 4](eight-seven-four.pdf#page=52), pp. 44–58 | [Perturb](lab.html#errors) and Problems 6–8, 15 |

From Chapter 4 (including [Bose’s law, logarithmic circles and prime derivatives](eight-seven-four.pdf#page=65) in §4.7, pp. 57–58), choose [prime counts](eight-seven-four.pdf#page=67) (pp. 59–70), [prime powers in a sum](eight-seven-four.pdf#page=79) (pp. 71–80) or [loops and polynomial relations](eight-seven-four.pdf#page=89) (pp. 81–89). Each of Chapters 5–7 introduces the conjectures from scratch, marks what was established before 2026, and sketches how the 2026 preprints apply Chapter 4’s framework. [Chapter 8](eight-seven-four.pdf#page=98) has fifteen problems, worked solutions and a guide to the papers ([§8.4](eight-seven-four.pdf#page=103) includes short cryptographic notes and links to the formalization notes), and [Appendix A](eight-seven-four.pdf#page=105) (pp. 97–101) gives a plain-English paper trail from 1937 to December 2026.

Page numbers in the text are printed page numbers. Links count the eight front pages too. Keep `lab.html` beside `eight-seven-four.pdf`. All six experiments run offline.

## Check the examples

Run these commands here with Python 3.9 or later. They use only the standard library.

```sh
python3 -B chapter_one.py
python3 -B worked.py
python3 -B trace.py
python3 -B examples.py
python3 -B board_checks.py
```

The first two scripts check Strassen’s identity, Problem 13’s $15^2$ hyperplane pairs over $\mathbb{F}_2$, the spellchecker, Behrend’s sphere, the leading coefficient, the §1.5 cut table, the missing voxel, Batcher’s network, the soft rank calculations, the masked digit, and length-two Witt addition. The last three check Chapter 3’s AND-gate tensor, signed counts, and memory trace (`trace.py`), Chapter 4’s rank halving, XOR sums of squares, an extended Theorem 4.4 rounding test, and Problems 14–15’s finite checks (`examples.py`), and §4.3’s symmetrized tensor alongside the combinatorial grid/sheet reformulation from `marking-a-board.tex` (`board_checks.py`). These are finite checks. The asymptotic arguments are in the book and the cited papers.

## Rebuild the book

With TeX Live installed, run three passes to settle the contents and links. The figures are drawn in TikZ inside the source file.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error eight-seven-four.tex || break
done
```
