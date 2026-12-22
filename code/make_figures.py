"""Figures for 'Value Without Equilibrium in the Continuous Colonel Blotto Game
with Split Ties'.  Figure 2 is drawn from exact interval endpoints.  Figure 3
classifies grid points with the exact rational tests in regions.py.
Usage: python3 -I make_figures.py OUTDIR
"""
import sys, os, math
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from regions import classify
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "blotto"
matplotlib.rcParams["pdf.compression"] = 9
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Polygon

OUT = sys.argv[1] if len(sys.argv) > 1 else "figures"
os.makedirs(OUT, exist_ok=True)
META = {"Creator": "make_figures.py", "CreationDate": None, "Producer": None}

# one colour per region, used in Figures 2 and 3
C_LOTTO = "#257de0"   # exact equilibrium, uniform marginals (max v_i <= b/2)
C_NONE = "#f47230"    # value but no exact equilibrium (Theorem 2)
C_LOW = "#1baf7a"     # exact equilibrium with finite support (low budgets)
C_ZERO = "#ececec"    # n b < 1, value 0
C_OPEN = "#b9b9b9"    # not covered
INK, INK2 = "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "font.family": "serif"})

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), metadata=META, bbox_inches="tight")
    plt.close(fig)

# ---------- Figure 1: spending function ----------
b, lam = 0.55, 0.45
vs = [i / 400 * 0.6 for i in range(1, 401)]
s = [v / (2 * lam) if v <= lam * b else b - lam * b * b / (2 * v) for v in vs]
lin = [v / (2 * lam) for v in vs]
fig, ax = plt.subplots(figsize=(4.6, 2.9))
ax.plot(vs, lin, color=INK2, lw=1, ls=(0, (3, 2)))
ax.plot(vs, s, color=C_LOTTO, lw=2)
ax.axvline(lam * b, color=INK2, lw=0.8)
ax.axhline(b, color=INK2, lw=0.8, ls=":")
ax.text(lam * b + 0.005, 0.03, r"cap threshold $v=\lambda b=B^*$", color=INK, fontsize=8)
ax.text(0.003, b + 0.012, r"budget $b$", color=INK, fontsize=8)
ax.text(0.46, 0.345, r"$s(v,\lambda)$", color=C_LOTTO, fontsize=9)
ax.text(0.40, 0.62, r"$v/(2\lambda)$", color=INK2, fontsize=8)
ax.set_xlabel(r"battlefield value $v$")
ax.set_ylabel("expected spending by S")
ax.set_xlim(0, 0.6); ax.set_ylim(0, 0.7)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
save(fig, "fig1_spending.pdf")

# ---------- Figure 2: equal values, the whole line ----------
fig, ax = plt.subplots(figsize=(5.8, 3.2))
rows = list(range(3, 11))
for r, n in enumerate(rows):
    a = Fr(n, n - 1)                                    # n b at b = 1/(n-1)
    for x0, x1, c in [(Fr(3, 4), Fr(1), C_ZERO), (Fr(1), a, C_LOW), (a, Fr(2), C_NONE), (Fr(2), Fr(5, 2), C_LOTTO)]:
        h = ax.barh(r, float(x1 - x0), left=float(x0), height=0.62, color=c, edgecolor="white", linewidth=1.2)
        if c == C_NONE:
            h[0].set_hatch("////")
    ax.text(float(a) + 0.03, r, rf"$b=1/{n-1}$", va="center", ha="left", fontsize=7, color=INK,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
for x in (1, 2):
    ax.axvline(x, color=INK, lw=0.9)
ax.text(1, -0.62, "critical budget $b=1/n$", ha="center", va="bottom", fontsize=7.5, color=INK)
ax.text(2, -0.62, "$b=2/n$", ha="center", va="bottom", fontsize=7.5, color=INK)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([f"n = {n}" for n in rows])
ax.set_xlabel(r"normalized budget $nb$ (equal values $v_i=1/n$)")
ax.set_xlim(0.75, 2.5); ax.set_ylim(len(rows) - 0.55, -0.55)
for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", length=0)
leg = [Patch(facecolor=C_ZERO, label="$V=0$, S wins everywhere"),
       Patch(facecolor=C_LOW, label="equilibrium with finite support"),
       Patch(facecolor=C_NONE, hatch="////", edgecolor="white", label="value, no equilibrium"),
       Patch(facecolor=C_LOTTO, label="equilibrium with uniform marginals")]
ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False, fontsize=7.5)
save(fig, "fig2_equal_values.pdf")

# ---------- Figure 3: n = 3, unequal values ----------
from matplotlib.colors import to_rgb
COL = {"zero": C_ZERO, "low": C_LOW, "none": C_NONE, "lotto": C_LOTTO, "open": C_OPEN}
fig, axes = plt.subplots(2, 2, figsize=(6.6, 6.6), gridspec_kw={"wspace": 0.18, "hspace": 0.36})
counts = {}

# (a) the plane (v_1, b) for v = (v_1, (1-v_1)/2, (1-v_1)/2); cell centres are rational
ax, K = axes[0, 0], 240
img, cnt = [], {}
for j in range(K):
    b = Fr(2 * j + 1, 2 * K)
    row = []
    for i in range(K):
        x = Fr(2 * i + 1, 2 * K)
        cl = classify([x, (1 - x) / 2, (1 - x) / 2], b)
        cnt[cl] = cnt.get(cl, 0) + 1
        row.append(to_rgb(COL[cl]))
    img.append(row)
counts["plane"] = cnt
ax.imshow(img, origin="lower", extent=(0, 1, 0, 1), aspect="auto", interpolation="nearest")
ax.axhline(1 / 3, color=INK, lw=0.9)
ax.text(0.985, 1 / 3 - 0.012, "critical budget $b=1/3$", ha="right", va="top", fontsize=7.5, color=INK)
for y, t in ((2 / 5, "$2/5$"), (1 / 2, "$1/2$")):
    ax.axhline(y, color=INK, lw=0.5, ls=(0, (3, 2)))
for y0, lab in ((11 / 20, "c"), (9 / 20, "b"), (4 / 5, "d")):
    ax.plot([0, 0.02], [y0, y0], color=INK, lw=1.6, clip_on=False)
    ax.text(0.03, y0, f"({lab})", fontsize=7, color=INK, va="center")
ax.set_xlabel(r"$v_1$, with $v_2=v_3=(1-v_1)/2$"); ax.set_ylabel("$b$")
ax.set_yticks([0, 1/3, 2/5, 1/2, 1]); ax.set_yticklabels(["0", "1/3", "2/5", "1/2", "1"])
ax.set_xticks([0, 1/3, 1/2, 1]); ax.set_xticklabels(["0", "1/3", "1/2", "1"])
ax.set_title("(a) one value against the other two", fontsize=9, color=INK)

def tern(v):
    return (v[1] + 0.5 * v[2], v[2] * math.sqrt(3) / 2)

N, d = 120, 1 / 120
HEX = ((2, -1, -1), (1, 1, -2), (-1, 2, -1), (-2, 1, 1), (-1, -1, 2), (1, -2, 1))   # cell around a grid point
for ax, b, t in ((axes[0, 1], Fr(9, 20), "(b)"), (axes[1, 0], Fr(11, 20), "(c)"), (axes[1, 1], Fr(4, 5), "(d)")):
    cnt, memo = {}, {}                                  # classification is symmetric in v
    for i in range(1, N):
        for j in range(1, N - i):
            w = (Fr(i, N), Fr(j, N), Fr(N - i - j, N))
            key = tuple(sorted(w))
            cl = memo.get(key) or memo.setdefault(key, classify(list(key), b))
            cnt[cl] = cnt.get(cl, 0) + 1
            v = [float(x) for x in w]
            ax.add_patch(Polygon([tern([v[m] + h[m] * d / 3 for m in range(3)]) for h in HEX],
                                 closed=True, facecolor=COL[cl], edgecolor=COL[cl], lw=0.2))
    counts[str(b)] = cnt
    ax.add_patch(Polygon([tern(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], closed=True, fill=False, edgecolor=INK2, lw=0.8))
    ax.plot(*tern((1/3, 1/3, 1/3)), marker="o", ms=3.5, color=INK)
    for lab, pt, off in (("$v_1$", (1, 0, 0), (-10, -9)), ("$v_2$", (0, 1, 0), (2, -9)), ("$v_3$", (0, 0, 1), (-5, 3))):
        ax.annotate(lab, tern(pt), xytext=off, textcoords="offset points", fontsize=8, color=INK)
    ax.set_title(f"{t} $b={b.numerator}/{b.denominator}$", fontsize=9, color=INK)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.06, 1.06); ax.set_ylim(-0.08, 0.92)
leg = [Patch(facecolor=C_ZERO, label="$V=0$"), Patch(facecolor=C_LOW, label="equilibrium, finite support"),
       Patch(facecolor=C_NONE, label="value, no equilibrium"),
       Patch(facecolor=C_LOTTO, label="equilibrium, uniform marginals"), Patch(facecolor=C_OPEN, label="not covered")]
fig.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False, fontsize=7.5)
fig.savefig(os.path.join(OUT, "fig3_regions.png"), dpi=300, bbox_inches="tight", metadata={"Software": None}); plt.close(fig)
with open(os.path.join(OUT, "fig3_counts.txt"), "w") as f:
    f.write("n=3, exact classification of grid points\n")
    f.write("plane: (v_1, b) at cell centres (2i+1)/480; simplex panels: interior points with denominator 120\n")
    for key, cnt in counts.items():
        f.write(f"{key}: " + ", ".join(f"{k}={cnt[k]}" for k in sorted(cnt)) + "\n")
with open(os.path.join(OUT, "fig2_endpoints.txt"), "w") as f:
    f.write("n, 1/n, 1/(n-1), 2/n  (exact)\n")
    for n in rows: f.write(f"{n}, {Fr(1, n)}, {Fr(1, n-1)}, {Fr(2, n)}\n")
print("figures written", counts)
