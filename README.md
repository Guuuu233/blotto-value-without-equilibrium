# Value Without Equilibrium in the Continuous Colonel Blotto Game with Split Ties

Dawei Liu, Shanxi Normal University. Version 1.0.0, December 2026.

This repository contains the paper, its LaTeX source and figures, and the code that checks the
paper's exact computations and draws its figures.

## Summary

In the continuous Colonel Blotto game with common battlefield values, an additive payoff, budgets
1 and b < 1 and equally split ties, the paper obtains the value in closed form on an explicit
parameter set and shows that the weaker player has an exact optimal strategy there. It then gives two
counting conditions on the capped battlefields under which the stronger player has no optimal
strategy, so that the game has a value but no exact Nash equilibrium; the parameters satisfying them
contain a non-empty open set. A final result shows that concentrating the battlefield values lowers
the weaker player's value.

The paper was written with substantial help from AI systems (Claude and ChatGPT) and has not been
peer reviewed; [AI_DISCLOSURE.md](AI_DISCLOSURE.md) describes who did what.

## Contents

| Path | |
|---|---|
| `paper/main.pdf`, `paper/main.tex` | The paper and its source |
| `paper/figures/` | Figures 1–3 |
| `code/verify_exact.py` | Re-derives every rational number in Sections 3–5 in exact arithmetic (95 checks; standard library only) |
| `code/make_figures.py` | Draws the figures and writes the data behind Figures 2 and 3 (NumPy, Matplotlib) |
| `output/` | Stored output of both programs |
| `run_all.sh` | Reruns everything in a scratch copy and rebuilds the paper |
| `logs/` | Output of the reference rerun |
| `REPRODUCIBILITY.md`, `VERSIONS.txt` | How to rerun, and the software versions used |

## Quick check

```sh
python3 code/verify_exact.py        # prints 95 PASS lines and ALL PASS
sh run_all.sh /tmp/blotto-rerun     # full rerun in a new directory; see REPRODUCIBILITY.md
```

## Licence

The paper, figures, stored outputs, logs and documentation are licensed under CC BY 4.0
([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)); the code (`code/*.py`, `run_all.sh`) under the MIT
License ([LICENSE](LICENSE)).

## Citation

See [CITATION.cff](CITATION.cff).
