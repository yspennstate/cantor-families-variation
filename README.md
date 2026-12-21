# Continuity in variation and Cantor families of measures

Zenodo: [10.5281/zenodo.25479838](https://doi.org/10.5281/zenodo.25479838)

[Read the paper](cantor.pdf) · [LaTeX source](cantor.tex) · [Reproduce the finite checks](#reproduce-the-finite-checks)

[Second edition, 19 December 2026](editions/v2/cantor.pdf) · [its source](editions/v2/cantor.tex) · [about this edition](editions/v2/README.md)

[Third edition, 21 December 2026](editions/v3/cantor.pdf) · [its source](editions/v3/cantor.tex) · [about this edition](editions/v3/README.md)

Can a selection theorem for families of compact sets work with continuity
in total variation? Matheron and Zelený raised this
[question](https://www.impan.pl/shop/en/publication/transaction/download/product/88816#page=14)
in Remark (4) after Theorem 4.1.

Theorem 1.1 gives an affirmative answer. When the coordinates of the
reduction are weakly continuous, norm continuity is needed only at points
outside the class being reduced. The proof constructs Lipschitz tests by
taking an infimum. These tests can lose weak continuity. On a countable
union of compact sets, Proposition B.3 gives a construction that keeps it.

## From one measure to a family

Theorem 2.1 constructs measures supported on disjoint Cantor sets, with a
Cantor set of parameters. Choose any probability distribution on those
parameters and average the measures accordingly. The resulting measure
still belongs to the prescribed class, even when the class is nonconvex.
Finite configurations can be required in each open part of a support at
every sufficiently late index.

## Two applications

- A real closed field can have Hausdorff dimension zero while containing the supports of an entire family of measures with Fourier decay. Each nonempty relatively open part of every support can have full lower box dimension. The paper gives a uniform oscillatory integral bound for products with independently chosen factors.
- A single embedding of an infinite metrizable profinite group makes the image of every finite list of distinct translates of a Haar point a Rajchman law. Decay is uniform for shifts separated in a fixed quotient. Section 6 shows why one cannot simply drop the separation.

The proofs are in appendices B through L. Appendix A lists the notation.

## Reproduce the finite checks

[Scope of the finite checks](AUDIT.md) explains how the computations relate to the proofs.

Use Python 3.10 or later with assertions enabled. All five programs use the standard library and run locally. From this directory run

```sh
python -I -B verify.py
```

The checker reads [SHA256SUMS](SHA256SUMS), then compares each program's output with the archived text, allowing Windows and Unix line endings. It does not modify the inputs. Keep the original files when verifying the byte digests. You can also run each program separately.

| Program | What it tests | Exact output |
| --- | --- | --- |
| [envelope.py](envelope.py) | Variation costs by direct minimization, transport and common mass | [Output](outputs/envelope.txt) |
| [schedules.py](schedules.py) | Choice of reserved cells, intervals and covering assignments | [Output](outputs/schedules.txt) |
| [blocks.py](blocks.py) | Block replacement for single and product laws | [Output](outputs/blocks.txt) |
| [colouring.py](colouring.py) | The second moment for dependent tuples, including prescribed colors | [Output](outputs/colouring.txt) |
| [shifts.py](shifts.py) | Every binary coloring and nonzero translation for groups of orders 4, 8 and 16 | [Output](outputs/shifts.txt) |

To rebuild the paper, copy the TeX file into a clean directory and run `pdflatex -no-shell-escape -halt-on-error cantor.tex` three times. The figures are drawn in TeX. The distribution copy used the UTC build epoch 1797656400. The PDF bytes can vary with the TeX distribution.
