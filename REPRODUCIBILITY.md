# Reproducing the results

## Requirements

- Python 3.8 or later. `code/verify_exact.py` uses only the standard library.
- NumPy and Matplotlib for `code/make_figures.py`.
- A TeX distribution with `latexmk` and `pdflatex` to rebuild the paper.

The versions used for the stored outputs are listed in `VERSIONS.txt`.

## Exact verification

```sh
python3 -I code/verify_exact.py
```

The script recomputes, in exact rational arithmetic (`fractions.Fraction`), the witness points F1–F4
and their membership in the subdomain Ω°, both forms of condition (C3), the counting bound
m\*b < 1 ≤ (m\*+1)b, the intervals of Table 1 for n = 3, …, 10, the two examples for
Proposition 4(b) and the comparative-statics examples. It prints one line per check and exits with
code 0 only if all 95 pass. The output is deterministic and should match `output/verify_output.txt`
exactly. The checks cover finitely many points and interval endpoints; the general results rest on the
proofs in the paper's appendix.

## Full rerun

```sh
sh run_all.sh <new or empty directory outside the repository>
```

`run_all.sh` copies the code, paper and stored outputs into the given directory and works only there.
It runs the verification, regenerates the figures, compares the verification output and the figure
data files (`fig2_endpoints.txt`, `fig3_counts.txt`) with the stored ones, and rebuilds the paper from
the regenerated figures. Each step's output is kept in `<dir>/logs/` and the exit codes in
`<dir>/logs/exit_codes.txt`; the script exits with code 0 only if every step succeeds. It refuses a
target that is not empty, is not a plain directory, or overlaps the repository, and it never deletes
files.

## Notes on the figures

Figure 2 and Table 1 use exactly computed boundaries. Figure 3 classifies grid points by evaluating the
exact conditions in floating point and is illustrative. The PDF figures and both data files are
reproduced byte for byte in the reference environment. The PNG of Figure 3 can differ in its bytes, or
by a few pixels in width, between environments (for example with a fresh Matplotlib font cache); the
region counts in `fig3_counts.txt` are the check for that figure.
