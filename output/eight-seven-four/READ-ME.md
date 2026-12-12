# Eight, Seven, Four

## Second edition · December 2026

Start with the PDF. The title at the top of each page returns to the contents. The first chapter and the computation interlude can be read independently of the recent manuscripts. Pages 90–92 identify the sources. Results relying on the preprints are conditional. The proof guides teach selected steps and do not certify the full proofs.

## A short route for a seminar on computation

1. Read pages 13–18. In the Verify experiment, predict the first inconsistent record before sorting. Try problems P1 and P2 on page 88.
2. Read pages 35–45. List the estimates that hold for every controller. Circle the identity that holds for the chosen one. Try problem D1 before turning to page 45.
3. Read pages 64–65 and 71. Follow one application through pages 72–81. Ask which comparison is used, what a hypothetical counterexample supplies, and which estimate needs a separate arithmetic proof.

## A twelve-meeting course

1. Pages 3–7. Try Multiply in lab.html and problem 1B on page 12.
2. Pages 8–12. Try Extract and work through the sphere construction.
3. Pages 13–18. Cook–Levin, exact witness counts, quasilinear verification and Kleene. Try Verify and run trace.py.
4. Pages 19–30. Try Measure and problem 2A.
5. Pages 31–38. Try Perturb after predicting the determinant.
6. Pages 39–45. Reconstruct the two branches on the board. Identify each use of the computation interlude.
7. Pages 46–52. Work through the sums of squares bound and workshop 3.
8. Pages 53–61. Compare large divisible errors with small real errors. Try workshop 4.
9. Pages 62–70. Trace the modular plane into the height estimate. Work through the fixed-endpoint example.
10. Pages 71–75. Compare Schanuel and odd zeta values. Try 6A.
11. Pages 76–78. Contrast the direct abc argument with the specialization of Vojta. Try 6B.
12. Pages 79–83. Track the digits in the RH argument. Try 6C, then return to Strassen.

Pages 84–89 contain problems and worked answers. Solutions to the four chapter workshops begin on page 86.

## Reproduce the small examples

Extract the folder and open lab.html in a modern browser. All five experiments run locally. Keep the PDF beside it for the book link.

With Python 3.9 or newer, from this folder run

    python3 chapter_one.py
    python3 trace.py
    python3 examples.py
    python3 board_checks.py

The files use only the standard library. The trace example checks the Boolean encoding, signed cancellation, stale read and two-branch toy identity. The scripts do not implement the full asymptotic constructions.

## Rebuild

The editable source uses plain pdfTeX with Computer Modern and AMS fonts. From this folder, with TeX Live installed, run

    pdftex -ini -interaction=nonstopmode -halt-on-error eight-seven-four.tex
