#!/bin/sh
# Re-run the verification, figures and paper build in a scratch copy.
# Usage: sh run_all.sh <scratch directory>
#   The scratch directory must not exist yet or must be empty, and must lie
#   outside this package directory. Nothing outside it is written, and no
#   existing file is deleted or overwritten.
# Each step's exit code is printed and kept in <scratch>/logs/exit_codes.txt;
# each step's output is kept in <scratch>/logs/<step>.txt.
set -u

fail() { echo "run_all.sh: $*" >&2; exit 2; }

[ $# -eq 1 ] || fail "usage: sh run_all.sh <scratch directory that does not exist or is empty>"
[ -n "$1" ] || fail "empty scratch directory name"

PKG=$(cd "$(dirname "$0")" && pwd -P) || fail "cannot resolve the package directory"

# Resolve the target to an absolute physical path before anything is created.
if [ -e "$1" ] || [ -L "$1" ]; then
  # An existing target must be an empty plain directory (not a file or a link).
  { [ -d "$1" ] && [ ! -L "$1" ]; } || fail "target exists and is not a plain directory: $1"
  W=$(cd "$1" && pwd -P) || fail "cannot enter the target directory: $1"
  NEW=0
else
  # A new target is created as one directory inside an existing parent.
  base=$(basename "$1")
  case "$base" in .|..) fail "invalid target name: $1" ;; esac
  parent=$(cd "$(dirname "$1")" 2>/dev/null && pwd -P) || fail "parent directory of the target does not exist: $1"
  W="$parent/$base"
  NEW=1
fi

# Refuse a target that overlaps the package: equal to it, inside it, or containing it.
case "$W/" in "$PKG/"*) fail "target overlaps the package directory (equal to it or inside it): $W" ;; esac
case "$PKG/" in "$W/"*) fail "target contains the package directory: $W" ;; esac

if [ "$NEW" -eq 1 ]; then
  mkdir "$W" || fail "cannot create the target directory: $W"
else
  [ -z "$(ls -A "$W")" ] || fail "target directory is not empty: $W"
fi

# Copy the inputs; stop at the first failure.
cp -R "$PKG/code" "$PKG/paper" "$PKG/output" "$W"/ || fail "copy into $W failed"
mkdir "$W/logs" "$W/newfig" || fail "cannot create logs and newfig in $W"
cd "$W" || fail "cannot change into $W"
# From here on every path is relative to the fresh copy in $W.

python3 -I code/verify_exact.py > logs/verify.txt 2>&1; e1=$?
python3 -I code/verify_v1_checks.py > logs/verify_v1.txt 2>&1; e8=$?
diff logs/verify_v1.txt output/verify_v1_output.txt > logs/verify_v1_diff.txt 2>&1; e9=$?
python3 -I code/make_figures.py newfig > logs/figures.txt 2>&1; e2=$?
cmp newfig/fig2_endpoints.txt output/fig2_endpoints.txt > logs/fig2_cmp.txt 2>&1; e3=$?
cmp newfig/fig3_counts.txt output/fig3_counts.txt > logs/fig3_cmp.txt 2>&1; e4=$?
diff logs/verify.txt output/verify_output.txt > logs/verify_diff.txt 2>&1; e5=$?
# Rebuild the paper from the regenerated figures. The copied PDF is moved
# aside inside the scratch copy (not deleted) so that latexmk must rebuild it.
mv paper/main.pdf paper/main.copied.pdf > logs/pdf_aside.txt 2>&1
cp newfig/fig1_spending.pdf newfig/fig2_equal_values.pdf newfig/fig3_regions.png paper/figures/ > logs/figcopy.txt 2>&1; e6=$?
(cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex) > logs/latex.txt 2>&1; e7=$?

{
  echo "verify_exit=$e1"
  echo "verify_v1_exit=$e8"
  echo "verify_v1_output_same=$e9"
  echo "figures_exit=$e2"
  echo "fig2_endpoints_same=$e3"
  echo "fig3_counts_same=$e4"
  echo "verify_output_same=$e5"
  echo "figure_copy_exit=$e6"
  echo "latex_exit=$e7"
} > logs/exit_codes.txt
cat logs/exit_codes.txt
grep -h -E "checks run|ALL PASS|FAIL" logs/verify.txt logs/verify_v1.txt
for e in $e1 $e2 $e3 $e4 $e5 $e6 $e7 $e8 $e9; do
  [ "$e" -eq 0 ] || { echo "run_all.sh: at least one step failed; see $W/logs" >&2; exit 1; }
done
echo "all steps exit 0; outputs in $W"
