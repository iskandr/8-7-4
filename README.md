# Eight, Seven, Four

[Read the book](output/pdf/eight-seven-four.pdf) · [Choose a reading path](output/eight-seven-four/READ-ME.md) · [Open the lab](output/eight-seven-four/lab.html) · [Get the course ZIP](output/eight-seven-four-course.zip)

Strassen multiplied two 2 × 2 matrices in seven multiplications. How much work can we get out of a matrix product if we run the question in reverse? The book starts there, then follows the same local operations into geometry, computation and arithmetic.

---

## 1. Provenance and Licensing

This repository is a revised edition of **`rain-1/8-7-4`** (`git@github.com:rain-1/8-7-4.git`, commits on Dec 12 and Dec 14, 2026) and intentionally preserves its connection to that project.

- **Upstream repository (`rain-1/8-7-4`):** The upstream repository contains **no `LICENSE` file and no license headers**, so its licensing terms are unknown (under default copyright law, unlicensed repositories are *All Rights Reserved*). This edition borrows heavily from `rain-1/8-7-4`—including the title, cover visual motif and palette, key worked examples (such as the Strassen table, the three-word triangle seed, the memory trace, the bitonic sort trace, and the voxel example), the offline interactive lab, and the Python companion scripts—and does not claim to be a clean-room rewrite or to sever ties with the original work.
- **Primary mathematical preprints (`openai/math`):** Licensed under **Apache License 2.0 (`Apache-2.0`)**.

### File-by-file status in this repository

| Files | Status |
| --- | --- |
| `output/eight-seven-four/eight-seven-four.tex`, `output/eight-seven-four/eight-seven-four.pdf`, `output/pdf/eight-seven-four.pdf`, `output/eight-seven-four/READ-ME.md`, `README.md` | **Revised LaTeX edition derived from `rain-1/8-7-4`.** Freshly typeset (`book` class, Palatino typography, TikZ figures) with rewritten exposition, problems, solutions, and bibliography, while retaining the title, cover motif, palette, and core worked examples from `rain-1/8-7-4` alongside material from the primary literature and Apache-2.0 `openai/math` preprints. |
| `output/eight-seven-four/lab.html`, `worked.py`, `chapter_one.py`, `trace.py`, `examples.py`, `board_checks.py` | **Adapted from `rain-1/8-7-4`** and updated to stay consistent with the revised chapters, examples, and problems. |
| `seminar.tex`, `short-proofs.tex`, `marking-a-board.tex`, `tensor-geometry.tex`, `tensor-lab.html`, `board_checks.py`, `examples.py`, `output/eight-seven-four-first-edition.zip`, other PDFs in `output/pdf/` | **Untouched originals from `rain-1/8-7-4`.** |

### Redistribution and licensing note

Because this edition builds directly on `rain-1/8-7-4` and its upstream license is unspecified, **keep it as a GitHub fork of `rain-1/8-7-4`** (which preserves attribution and commit history under GitHub’s Terms of Service) rather than a detached standalone repository, **do not add a permissive open license claiming to cover upstream material**, and **contact the original repository author (`rain1@airmail.cc`) or open an issue on `rain-1/8-7-4`** to request permission or an explicit license (e.g., CC-BY-4.0 / MIT) before republishing or redistributing outside a GitHub fork.

---

## 2. The question behind the title

The usual 2 × 2 matrix product takes eight multiplications. Strassen’s algorithm shares work across entries and uses seven. Now run the comparison backwards. Suppose we can call a matrix multiplier once, apply a linear map to each input and take linear combinations of the outputs. How many independent scalar multiplications can we recover?

The answer for a single 2 × 2 multiplication is two. A different operation, taking a leading coefficient in a family of substitutions, gives three. For side length $2^s$, the $s$th root of the number we can recover exactly tends to four. The distinction drives Chapter 1 and Problem 13.

## 3. A guide to the mathematics

| Starting point | What to look for in the book |
| --- | --- |
| Strassen’s algorithm, spectral duality, the eñe product, and Wigderson–Zuiddam | The maximum of a spectral point’s value over the spectrum gives asymptotic rank; the minimum gives asymptotic subrank. Comparing two-site matrices with endomorphisms connects Kronecker products to the eñe product and the big Witt ring. |
| Christandl, Vrana and Zuiddam on quantum functionals, Vrana and Christandl on distillation | Single-site entropies price the wires of a triangle. Check the same rule on a square before extending it to four sites. Two GHZ bits per triangle of Bell pairs is an asymptotic rate. |
| Bryant and Tupper on mean width, Loomis and Whitney on projections | In the plane, a normalized average of projection lengths gives half the perimeter of the hull. In three dimensions, an extra index turns the number of visible pixels into a matrix rank. |
| Williams on algorithms and lower bounds | A faster way to verify a computation can create a contradiction when a program checks its own description. An unconstrained bit can spoil the count. |
| Gaudron and Rémond, Bost and Chen on lattices | Rank gives a lower bound on height. The matrix example uses Smith normal form, the arithmetic–geometric mean inequality and a volume bound. |
| Stepanov and Bombieri on curves, Dwork on prime powers | Chapter 5 separates the cost of revealing a digit from the analytic argument about the distribution of primes. |
| Stothers and Mason on polynomial sums, Fontaine on first-order arithmetic | A derivative detects repeated factors. Chapter 6 asks what can play the same role for integers. |
| Monodromy, Brown’s motivic multiple zeta values | Chapter 7 starts with a path around zero and asks which changes of path preserve polynomial relations. |

### How the recent papers fit together

The [preprints](https://github.com/openai/math/tree/main/preprints) use different comparison theorems. The book gives complete arguments for selected examples and outlines the longer proofs. The references in §8.4 identify the inputs to each outline.

| Papers | Where to look |
| --- | --- |
| Families 107 and 379 | §§2.4–2.8 and Chapter 3 cover geometric prices, circuit lower bounds, sunflowers, Fourier transforms, tape multiplication and the matrix multiplication exponent. The Fourier rectangle calculation needs a separate gate-count argument. The tape lower bound assumes variable-count Weak ETH. |
| Family 382 | §§4.6 and 7.1–7.4 cover the comparison across places, period orbits, Schanuel’s inequality and odd zeta values. |
| Family 383 | §§6.1–6.4 move from polynomial sums to integer sums and the marked projective line. |
| Family 384 | Chapter 5 treats the extended Riemann hypothesis for Dedekind zeta functions. It follows the prime-count argument over the rationals. |
| Family 385 | §§4.5–4.7 and 6.5 describe simultaneous adelic comparison, Bose’s statistical law on prime powers, logarithmic circles, spectral heights, the Beal and Fermat arguments and gaps in progressions of powerful numbers. |

The Lean project describes the scope of its formal proofs for [Dedekind zeta functions](https://github.com/openai/math/blob/main/lean/docs/384.md), [abc, Vojta and Lang](https://github.com/openai/math/blob/main/lean/docs/383.md) and [Beal and Fermat](https://github.com/openai/math/blob/main/lean/docs/385.md). In particular, a formal proof may take a different route from the corresponding paper. The book itself has no formal verification.

## 4. Reading and revision

The [reader’s guide](output/eight-seven-four/READ-ME.md) gives entry points by question, with page links and matching experiments. Linear algebra and basic algorithms are the starting point; a short Preliminaries chapter reviews fields, products, tensors and limiting rates, and the preface links to nine optional background notes and reading-group connections woven through the text.

The [reader’s report](BOOK-REVIEW.md) records issues in the previous 97-page version. Its page and line numbers refer to that draft. The revision proceeded in four sweeps.

1. **Mathematics.** Separate one-copy restriction, degeneration and limiting rates. Restore full quantifiers, hypotheses and proof steps across all eight chapters (including Strassen’s 1988 asymptotic spectrum, the eñe product, §4.7 on Bose’s law, logarithmic circles and prime derivatives, simultaneous adelic weights, Riemann’s explicit formula, Witt coordinates, Baker’s theorem, and Problem 10); identify where proofs depend on 2026 preprints versus pre-2026 results.
2. **Organization.** Lead with the historical story of how separate pre-2026 specialties converged in 2026, add a Preliminaries chapter and a first-reading guide, and introduce each arithmetic conjecture in Chapters 5–7 from scratch.
3. **Prose and figures.** Rewrite the exposition in calm, linear prose with short sentences and airy paragraphs (informed by Timothy Gowers’s *Examples first* / *Motivated proofs*, Terence Tao’s guides on notation and key jumps in difficulty, John Baez’s *Azimuth*, and *Explain My Data*) with concrete warm-ups before formal definitions, inline reminders of earlier notation and Preliminaries concepts throughout Chapters 1–8, and concise domain notes where they clarify the mathematics, and design all 19 numbered TikZ figures as single clean diagrams with zero multi-panel sub-figures.
4. **Verification.** Check the typeset pages and links, run all five Python scripts and exercise all six lab activities. The book now has 112 PDF pages including front matter, Preliminaries, eight chapters, a plain-English paper-trail appendix (Appendix A), 19 single-diagram numbered figures, 15 problems with solutions, and 77 linked references.

## 5. Files and build

The [course folder](output/eight-seven-four/) contains the PDF, LaTeX source, reader’s guide, offline lab and five standard-library Python scripts. The [course archive](output/eight-seven-four-course.zip) packages these nine files together. The [PDF mirror](output/pdf/eight-seven-four.pdf) is identical to the copy in that folder.

The [build and test commands](output/eight-seven-four/READ-ME.md#check-the-examples) use Python 3.9 or newer and TeX Live with `newpxtext`, `newpxmath`, `microtype`, `tikz`, `tcolorbox`, `booktabs`, `hyperref`, `needspace` and `placeins`. Figures are in the LaTeX source.
