# Concentration on lines near complete Johnson families

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)  
Research preprint · 30 December 2026 · [v1.1.0](https://github.com/Kohze/kleitman-west-line-concentration/releases/tag/v1.1.0) · [Correspondence](mailto:robin@vaionex.com)

[PDF](https://github.com/Kohze/kleitman-west-line-concentration/releases/download/v1.1.0/Concentration-on-Lines-Near-Complete-Johnson-Families.pdf) · [LaTeX](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.1.0/Concentration-on-Lines-Near-Complete-Johnson-Families.tex) · [BibTeX](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.1.0/Concentration-on-Lines-Near-Complete-Johnson-Families.bib) · [Download all files](https://github.com/Kohze/kleitman-west-line-concentration/releases/download/v1.1.0/Concentration-on-Lines-Near-Complete-Johnson-Families-source.zip)

At every fixed rank the first diagram near a complete family is covered up to a bounded error by a bounded number of coordinate lines.

This is an asymptotic result about shifted optimizers under the stated complete-family hypothesis. The search guarantee has no effective starting dimension.

## Changes in v1.1.0

Pins the papers used in the first refinement to their revised editions. [Previous edition](https://github.com/Kohze/kleitman-west-line-concentration/releases/tag/v1.0.0).

## Formal checks

The checks cover the induction for full stars, score identities and the limiting packing inequalities. Structural limits and the exterior comparison are on paper.

[LineComparisons.lean](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.1.0/lean/LineComparisons.lean) (15)

The [Lean log](https://github.com/Kohze/kleitman-west-line-concentration/blob/v1.1.0/evidence/lean.txt) records 15 axiom reports, module source hashes and the kernel replay. The formalized declarations cover selected steps.

## Reproduce the checks

First check the unmodified source archive from its top-level directory with `python -B verify.py`. This verifies the manifest and the recorded reports. Use a fresh copy for the remaining commands because some regenerate files. Use Python 3.11 with assertions enabled. The numerical checks use only the standard library.

```text
python -B checks/line_comparisons.py
```

The program checks the boundary modulus on supplied tables through dimension thirteen and recounts the edges in examples with and without discarded prefixes. The supplied tables are inputs to this test.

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
