# Concentration on lines near complete Johnson families

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.2.0](https://github.com/Kohze/kleitman-west-line-concentration/releases/tag/v1.2.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-line-concentration/releases/download/v1.2.0/Concentration-on-Lines-Near-Complete-Johnson-Families.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.2.0/Concentration-on-Lines-Near-Complete-Johnson-Families.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.2.0/Concentration-on-Lines-Near-Complete-Johnson-Families.bib) · [Download all files](https://github.com/Kohze/kleitman-west-line-concentration/releases/download/v1.2.0/Concentration-on-Lines-Near-Complete-Johnson-Families-source.zip)

Near a complete family, at most j + 2 coordinate lines cover the first diagram up to a bounded number of cells when j positions remain free. If j + 1 lines leave an unbounded error along a sequence, we give necessary constraints on the leading lengths and on the two remaining lines.

The result assumes a shifted optimum containing the stated complete family and the size conditions in Theorem 1. Whether all j + 2 lines are ever necessary remains open here.

## Changes in v1.2.0

Reduces the line count from j + 3 to j + 2. A saturation argument restricts when the last line could be needed, and direct exchange counting handles the distant remainder. [Previous edition](https://github.com/Kohze/kleitman-west-line-concentration/releases/tag/v1.1.0).

## Formal checks

The formal checks cover full stars, score identities, packing inequalities, absorption and the final length bounds. The comparison of families and the limiting arguments are on paper.

[LineComparisons.lean](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.2.0/lean/LineComparisons.lean) (15) · [Saturation.lean](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.2.0/lean/Saturation.lean) (5)

The [Lean log](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.2.0/evidence/lean.txt) records 20 axiom reports, module source hashes and kernel replay. The main theorems rely on the written proofs.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The numerical checks use only the standard library.

```text
python -B checks/line_comparisons.py
```

The program checks the boundary modulus on supplied tables through dimension thirteen and recounts the edges in examples with and without discarded prefixes. The supplied tables are inputs to this test.

### New numerical checks

These scripts test planar packing, saturation with several low coordinates and the encoding of exchanges. The finite examples test feasibility and arithmetic without assuming optimality.

Run from the top of a fresh source copy. These programs use the Python standard library. The expected JSON results are in [evidence](https://github.com/Kohze/kleitman-west-line-concentration/tree/v1.2.0/evidence).

```text
python -B checks/saturation.py
python -B checks/axes.py
python -B checks/incidence.py
```

### Kernel replay

To repeat the kernel replay, use Lean 4.34.1 with a [built Mathlib checkout](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) including dependencies in .lake/packages. The optional argument `--prefix` accepts the Lean installation directory containing bin.

```text
python -B checks/replay.py --mathlib PATH_TO_BUILT_MATHLIB
```

## Build the paper

Run the following command three times with a TeX installation including newtx and microtype.

```text
pdflatex -interaction=nonstopmode -halt-on-error Concentration-on-Lines-Near-Complete-Johnson-Families.tex
```

## Generative AI disclosure

OpenAI Codex contributed substantially to the mathematical development, checking, literature search, writing, formalization and numerical tests. This preprint awaits independent mathematical and author review.
