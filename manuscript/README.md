# A sharp Gross–Wigner support threshold for Thio et al.’s question

The written proof gives the sharp threshold for realizing a uniform Wigner
law on every set of a given cardinality in odd dimension. For a qutrit the
feasible cardinalities are 3, 5, 6, 7, 8 and 9.

## Build and check

Run `SOURCE_DATE_EPOCH=1797724800 tectonic note.tex` with Tectonic 0.17.0, or run `pdflatex note.tex` twice
with Latin Modern and the preamble packages available. The bibliography is
in `note.tex`.

Run `python3 verify.py` with the Python standard library. Exact arithmetic in
the third cyclotomic field gives the nine Strange-state coordinates, trace,
purity and phase-point orthogonality. The program tests the principal minors
of the inverse Wigner matrix for each nonempty qutrit support. Its output is
provided in `verify-output.txt`.

The [Lean declaration `D5.S3.Quantum.Magic.ThioSaturationRefutation.result`](https://github.com/the-omega-institute/trureturing/blob/b004f338e0135068e9be077ee3abb86442fc248c/D5/S3/Quantum/Magic/ThioSaturationRefutation.lean)
proves the negation of the support-divisibility assertion for the MUB
Kirkwood–Dirac and Gross–Wigner frame classes together using the eight-point
qutrit witness. The sharp threshold and its corollary are written proofs.
The qutrit support counts are a finite exact calculation.

The note is licensed under Creative Commons Attribution 4.0 International.
