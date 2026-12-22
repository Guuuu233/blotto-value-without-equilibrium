# Value Without Equilibrium in the Continuous Colonel Blotto Game with Split Ties

Dawei Liu, Shanxi Normal University. Version 2.0.0, December 2026.

This directory contains the paper, its LaTeX source and figures, and the code that checks the paper's
exact computations and draws its figures.

## Summary

In the continuous Colonel Blotto game with common battlefield values, an additive payoff, budgets
1 and b < 1 and equally split ties, the paper gives the value in closed form on an explicit parameter
set Ω and shows that an exact Nash equilibrium exists there if and only if no battlefield is worth more
than b/2. Elsewhere on Ω the weaker player has an optimal strategy and the stronger player has none.
At the critical budget b = 1/n, and somewhat above it, the game is solved with finite-support
strategies; this extends Roberson's (2006) solution for equal values to unequal values and split ties. For
equal values existence is then settled for every budget.

Version 1.0.0 proved non-existence only under two counting conditions. `CHANGELOG.md` lists the changes.

The paper was written with substantial help from AI systems (Claude, Gemini and ChatGPT) and has not
been peer reviewed; [AI_DISCLOSURE.md](AI_DISCLOSURE.md) describes who did what.

## Contents

| Path | |
|---|---|
| `paper/main.pdf`, `paper/main.tex` | The paper and its source |
| `paper/figures/` | Figures 1–3 |
| `code/regions.py` | Exact classification of parameter points; used by the next two files |
| `code/verify_exact.py` | Checks for version 2.0.0 (154 checks; standard library only) |
| `code/make_figures.py` | Draws the figures and writes the data behind Figures 2 and 3 (Matplotlib) |
| `code/verify_v1_checks.py` | The verification script of version 1.0.0, unchanged (95 checks) |
| `output/` | Stored output of the programs |
| `run_all.sh` | Reruns everything in a scratch copy and rebuilds the paper |
| `logs/` | Output of the reference rerun |
| `REPRODUCIBILITY.md`, `VERSIONS.txt` | How to rerun, and the software versions used |

## Quick check

```sh
python3 -I code/verify_exact.py     # 154 PASS lines and ALL PASS
python3 -I code/verify_v1_checks.py # 95 PASS lines and ALL PASS
sh run_all.sh /tmp/blotto-rerun     # full rerun in a new directory
```

## Licence

The paper, figures, stored outputs, logs and documentation are licensed under CC BY 4.0
([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)); the code (`code/*.py`, `run_all.sh`) under the MIT
License ([LICENSE](LICENSE)).

## Citation

See [CITATION.cff](CITATION.cff).
