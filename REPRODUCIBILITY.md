# Reproducing the results

## Requirements

- Python 3.8 or later. The two verification scripts use only the standard library.
- Matplotlib for `code/make_figures.py`.
- A TeX distribution with `latexmk` and `pdflatex` to rebuild the paper.

The versions used for the stored outputs are listed in `VERSIONS.txt`.

## Exact verification

```sh
python3 -I code/verify_exact.py
python3 -I code/verify_v1_checks.py
```

`verify_exact.py` works in exact rational arithmetic (`fractions.Fraction`) and checks

1. the points of Table 1 and one further point: the spending equation, membership in Ω, the capped set,
   the weaker player's strategy and the key inequality of Theorem 2. Six of them lie where the counting
   conditions of version 1.0.0 fail; two have κ = 1, three have integer 1/b, one has battlefields exactly
   at the cap threshold;
2. the strategies of Theorem 3 and Proposition 4 at 60 parameter points with n = 2, …, 5, by enumerating
   all payoff-relevant responses, including the left endpoints of the budget intervals;
3. the classification of all budgets for equal values, n = 3, …, 10;
4. on grids for n = 2, …, 5: Ω implies (n−1)b ≥ 1, D is empty exactly when max v_i ≤ b/2, and the
   regions of version 1.0.0 are contained in the new ones;
5. the strict comparative statics at low budgets.

`verify_v1_checks.py` is the script of version 1.0.0; the theorem numbers it prints are those of that
version. Both scripts print one line per check and exit with code 0 only if all pass. Their output should
match the files in `output/` exactly. The checks cover finitely many points; the results rest on the proofs
in the paper.

## Full rerun

```sh
sh run_all.sh <new or empty directory outside this one>
```

`run_all.sh` copies the code, paper and stored outputs into the given directory and works only there. It
runs both verification scripts, regenerates the figures, compares outputs and figure data with the stored
files, and rebuilds the paper from the regenerated figures. Each step's output is kept in `<dir>/logs/`.
The script exits with code 0 only if every step succeeds. It refuses a target that is not empty, is not a
plain directory, or overlaps this directory, and it never deletes files.

## Notes on the figures

Figure 2 uses exact endpoints. Figure 3 applies the exact tests in `code/regions.py` to the centre of each
cell and colours the whole cell accordingly; it does not certify the other points of a cell. The counts per
region are in `output/fig3_counts.txt`. The PNG can differ in its bytes between environments; the counts are
the check for that figure.
