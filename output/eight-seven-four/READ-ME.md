# Eight, Seven, Four

## Expanded second edition · December 2026

Start with the PDF. The title at the top of each page returns to the contents. The first chapter and the computation interlude can be read independently of the recent manuscripts. Pages 103–105 identify the sources. Results relying on the preprints are conditional. The proof guides teach selected steps and do not certify the full proofs.

## A first reading of tensor notation

On pages 6–11 follow the same two lists, (2, 3) and (5, 7). Draw the four possible products first. Then draw a second table with a 1 for each product you want to keep and a 0 for each one you leave out. Read the two tables aloud before going on.

| Pages | Question |
| --- | --- |
| 6–7 | Which entry does each subscript select? How can we keep two answers separate? |
| 8–9 | What does the tensor product symbol tell us to multiply? How many choices are independent? |
| 10–11 | What can Ben do by changing only his variables? What counts as a restriction? |
| 12 | How can a single polynomial record every answer in a matrix product? Find the label for the upper right answer. |
| 13–14 | Which way does the arrow point when we build an algorithm or extract products? |

## Read a tensor in layers

Open lab.html and choose **Layers**. Start with **Parallel wires** on page 9. Find row 12 in the matrix. Select column 12, then column 11. The bottom wire changes from a solid line to a dashed line. Now try column 21 and check both wires.

Pick any square in a small table or in the matrix. The orange outline follows the same entry in both places. Change the matrix grouping to see which indices select the row. The matrix rank is calculated over the real numbers.

1. On pages 7–8, compare Two answers with Add a 5. Only the bottom left square of the second layer changes.
2. On pages 14–15, read each output of polynomial and matrix multiplication as its own layer. Compare with page 12. Select af and bh in layer v of the matrix product. Both terms contribute to the upper right answer.
3. On page 20, select 0101 in Two wires. Compare the three ways to make a matrix. Its ranks are 4, 1 and 4.
4. In Switch the wires, the fifth index chooses one of two wiring rules. Find 01010 and 01011 to see what changes.
5. On page 23, check the same AND inputs against both proposed answers. On page 59, find all four copies of the monomial abcd.

Pages 10, 34 and 40 also use the shaded tables. A tinted square contains a nonzero entry. An orange outline identifies the entry under discussion, which can also be zero.

## Start with eight worked examples

With pencil and paper, try each prediction before reading the next calculation. Run worked.py to check your results.

| Page | Prediction |
| --- | --- |
| 4 | Which two of Strassen’s products change when the entry 2 becomes 3? |
| 10 | What remains if Ben accepts all four pairs? |
| 14 | Can three independent coefficient rows give three independent products? |
| 17 | What goes wrong with base three? |
| 20 | How can four nonzero entries give rank one? |
| 26 | What swaps in the second layer of the sorter? |
| 31 | What does a third reader add to the price? |
| 34 | Which two rows become independent after naming the points? |

## A short route for a seminar on computation

1. Read pages 23–29. In the Verify experiment, predict the first inconsistent record before sorting. Try problems P1 and P2 on page 101.
2. Read pages 48–58. List the estimates that hold for every controller. Circle the identity that holds for the chosen one. Try problem D1 before turning to page 58.
3. Read pages 77–78 and 84. Follow one application through pages 85–94. Ask which comparison is used, what a hypothetical counterexample supplies, and which estimate needs a separate arithmetic proof.

## A twelve-meeting course

1. Pages 3–15. Try Multiply in lab.html and problem 1B on page 22.
2. Pages 16–22. Try Extract and work through the sphere construction.
3. Pages 23–29. Cook–Levin, exact witness counts, quasilinear verification and Kleene. Try Verify and run trace.py.
4. Pages 30–43. Try Measure and problem 2A.
5. Pages 44–51. Try Perturb after predicting the determinant.
6. Pages 52–58. Reconstruct the two branches on the board. Identify each use of the computation interlude.
7. Pages 59–65. Work through the sums of squares bound and workshop 3.
8. Pages 66–74. Compare large divisible errors with small real errors. Try workshop 4.
9. Pages 75–83. Trace the modular plane into the height estimate. Work through the fixed-endpoint example.
10. Pages 84–88. Compare Schanuel and odd zeta values. Try 6A.
11. Pages 89–91. Contrast the direct abc argument with the specialization of Vojta. Try 6B.
12. Pages 92–96. Track the digits in the RH argument. Try 6C, then return to Strassen.

Pages 97–102 contain problems and worked answers. Solutions to the four chapter workshops begin on page 99.

## Reproduce the small examples

Extract the folder and open lab.html in a modern browser. All six experiments run locally. Keep the PDF beside it for the book link.

With Python 3.9 or newer, from this folder run

    python3 worked.py
    python3 chapter_one.py
    python3 trace.py
    python3 examples.py
    python3 board_checks.py

The files use only the standard library. The trace example checks the Boolean encoding, signed cancellation, stale read and two-branch toy identity. The scripts do not implement the full asymptotic constructions.

## Rebuild

The editable source uses plain pdfTeX with Computer Modern and AMS fonts. From this folder, with TeX Live installed, run

    pdftex -ini -interaction=nonstopmode -halt-on-error eight-seven-four.tex
