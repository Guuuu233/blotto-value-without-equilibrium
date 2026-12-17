"""Figures for 'Value Without Equilibrium in the Continuous Colonel Blotto Game
with Split Ties'.  Figure 2 is drawn from exact interval endpoints (rational
arithmetic).  Figure 3 is an ILLUSTRATIVE grid classification computed in
floating point; it is not a certificate.  Usage: python3 -I make_figures.py OUTDIR
"""
import sys, os, math
from fractions import Fraction as Fr
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "blotto"
matplotlib.rcParams["pdf.compression"] = 9
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Polygon

OUT = sys.argv[1] if len(sys.argv) > 1 else "figures"
os.makedirs(OUT, exist_ok=True)
META = {"Creator": "make_figures.py", "CreationDate": None, "Producer": None}

# categorical palette (fixed order), recessive neutrals
C_EXIST = "#257de0"   # blue: exact equilibrium exists (known)
C_NONEX = "#f47230"   # orange: no exact equilibrium (Theorem 2)
C_UNDEC = "#f2a600"   # yellow: undecided
C_OUT   = "#d9d9d9"   # gray: outside the domain of Theorem 1 / not covered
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
ax.plot(vs, s, color=C_EXIST, lw=2)
ax.axvline(lam * b, color=INK2, lw=0.8)
ax.axhline(b, color=INK2, lw=0.8, ls=":")
ax.text(lam * b + 0.005, 0.03, r"cap threshold $v=\lambda b=B^*$", color=INK, fontsize=8)
ax.text(0.003, b + 0.012, r"budget $b$", color=INK, fontsize=8)
ax.text(0.33, 0.405, r"$s(v,\lambda)$", color=C_EXIST, fontsize=9)
ax.text(0.40, 0.62, r"$v/(2\lambda)$", color=INK2, fontsize=8)
ax.set_xlabel(r"battlefield value $v$")
ax.set_ylabel("expected spending by S")
ax.set_xlim(0, 0.6); ax.set_ylim(0, 0.7)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
save(fig, "fig1_spending.pdf")

# ---------- Figure 2: equal values, exact regions in nb ----------
def nonex_upper(n):
    """Right end of the (B)-certified b-interval that starts at 1/(n-1) (exact).
    On the piece b in [1/(m+1), 1/m) one has m*(b)=m and (B) reads b < 4/(2n+m)."""
    m = n - 2                            # piece containing b slightly above 1/(n-1)
    while m >= 1:
        cut = Fr(4, 2 * n + m)
        if cut < Fr(1, m):               # condition fails inside this piece
            return max(cut, Fr(1, m + 1))
        m -= 1                           # whole piece certified; continue
    return Fr(1)

fig, ax = plt.subplots(figsize=(5.6, 3.1))
rows = list(range(3, 11))
for r, n in enumerate(rows):
    a = Fr(n, n - 1)                     # nb at b = 1/(n-1)
    u = n * nonex_upper(n)               # nb at upper end of certified interval
    segs = [(1, a, C_OUT), (a, u, C_NONEX), (u, Fr(2), C_UNDEC), (Fr(2), Fr(5, 2), C_EXIST)]
    for x0, x1, c in segs:
        h = ax.barh(r, float(x1 - x0), left=float(x0), height=0.62, color=c,
                    edgecolor="white", linewidth=2)
        if c == C_NONEX:
            h[0].set_hatch("////"); h[0].set_edgecolor("white")
    ax.plot([float(a)], [r], marker="|", color=INK, ms=9)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([f"n = {n}" for n in rows])
ax.set_xlabel(r"normalized budget ratio $nb$ (equal values $v_i=1/n$)")
ax.set_xlim(1, 2.5); ax.invert_yaxis()
for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", length=0)
leg = [Patch(facecolor=C_OUT, label=r"outside $\Omega$: value not covered"),
       Patch(facecolor=C_NONEX, hatch="////", edgecolor="white", label="no exact equilibrium (Thm 2, cond. B)"),
       Patch(facecolor=C_UNDEC, label="undecided (Conjecture 1)"),
       Patch(facecolor=C_EXIST, label="exact equilibrium exists (known, $D=\\emptyset$)")]
ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False, fontsize=7.5)
save(fig, "fig2_equal_values.pdf")

# ---------- Figure 3: heterogeneous values, n=3, b=11/20 (ILLUSTRATIVE) ----------
def classify(v, b):
    n = len(v)
    if n * b <= 1: return None
    F = lambda L: sum(x / (2 * L) if x <= L * b else b - L * b * b / (2 * x) for x in v)
    lo, hi = 1e-9, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if F(mid) > 1: lo = mid
        else: hi = mid
    L = (lo + hi) / 2; B = L * b
    D = [x for x in v if x > B]; M = [x for x in v if x <= B]
    if not D: return "exist"
    k = len(D)
    c3 = (k - 1) * b + sum(x / L for x in M) - 1
    if c3 < 0: return "out"
    q = [1 - B / x for x in D]
    msum = k * b + sum(x / L for x in M) - 1
    kappa = b / msum
    p = [kappa * B / x for x in D]
    tol = 1e-9
    interior = (min(abs(x - B) for x in v) > tol and c3 > tol and max(p) < 1 - tol
                and (not M or kappa < 1 - tol))
    if not interior: return "boundary"
    mstar = math.ceil(1 / b) - 1
    if max(q) > 0.5 or sum(2 * x for x in q) > mstar: return "nonex"
    return "undec"

def tern(v):  # barycentric -> 2D
    return (v[1] + 0.5 * v[2], v[2] * math.sqrt(3) / 2)

N = 150
col = {"exist": C_EXIST, "nonex": C_NONEX, "undec": C_UNDEC, "out": C_OUT, "boundary": "#ffffff"}
panels = [(Fr(11, 20), "$b=11/20$"), (Fr(3, 5), "$b=3/5$"), (Fr(4, 5), "$b=4/5$")]
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.9))
counts = {}
for ax, (bfr, title) in zip(axes, panels):
    bb = float(bfr); cnt = {}
    for i in range(1, N):
        for j in range(1, N - i):
            kk = N - i - j
            v = (i / N, j / N, kk / N)
            cl = classify(v, bb); cnt[cl] = cnt.get(cl, 0) + 1
            d = 1 / N
            ax.add_patch(Polygon([tern((v[0] + d / 3 * 2, v[1] - d / 3, v[2] - d / 3)),
                                  tern((v[0] - d / 3, v[1] + d / 3 * 2, v[2] - d / 3)),
                                  tern((v[0] - d / 3, v[1] - d / 3, v[2] + d / 3 * 2))],
                                 closed=True, facecolor=col[cl], edgecolor=col[cl], lw=0.3))
    counts[str(bfr)] = cnt
    tri = [tern((1, 0, 0)), tern((0, 1, 0)), tern((0, 0, 1))]
    ax.add_patch(Polygon(tri, closed=True, fill=False, edgecolor=INK2, lw=0.8))
    if bfr == Fr(11, 20):
        ax.plot(*tern((1/3, 1/3, 1/3)), marker="o", ms=3.5, color=INK)
        ax.annotate("F1", tern((1/3, 1/3, 1/3)), xytext=(-12, 4), textcoords="offset points", fontsize=7.5)
        ax.plot(*tern((0.36, 0.33, 0.31)), marker="s", ms=3, color=INK)
        ax.annotate("F2", tern((0.36, 0.33, 0.31)), xytext=(5, -7), textcoords="offset points", fontsize=7.5)
    for lab, pt, off in (("$v_1$", tern((1, 0, 0)), (-10, -9)), ("$v_2$", tern((0, 1, 0)), (2, -9)),
                         ("$v_3$", tern((0, 0, 1)), (-5, 3))):
        ax.annotate(lab, pt, xytext=off, textcoords="offset points", fontsize=8, color=INK)
    ax.set_title(title, fontsize=9, color=INK)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.06, 1.06); ax.set_ylim(-0.08, 0.92)
leg = [Patch(facecolor=C_EXIST, label=r"$D=\emptyset$: equilibrium exists (known)"),
       Patch(facecolor=C_NONEX, label="no exact equilibrium (Thm 2)"),
       Patch(facecolor=C_UNDEC, label=r"in $\Omega^\circ$, $D\neq\emptyset$: undecided"),
       Patch(facecolor=C_OUT, label=r"outside $\Omega$: not covered")]
fig.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, 0.10), ncol=4, frameon=False, fontsize=7)
fig.savefig(os.path.join(OUT, "fig3_simplex.png"), dpi=300, bbox_inches="tight", metadata={"Software": None}); plt.close(fig)
with open(os.path.join(OUT, "fig3_counts.txt"), "w") as f:
    f.write("Illustrative grid, n=3, N=%d, interior grid points (float classification)\n" % N)
    for bk, cnt in counts.items():
        f.write(f"b={bk}: " + ", ".join(f"{k}={cnt[k]}" for k in sorted(cnt, key=str)) + "\n")
# exact endpoints used in Figure 2
with open(os.path.join(OUT, "fig2_endpoints.txt"), "w") as f:
    f.write("n, 1/(n-1), certified upper end b_B(n), 2/n  (exact)\n")
    for n in rows: f.write(f"{n}, {Fr(1,n-1)}, {nonex_upper(n)}, {Fr(2,n)}\n")
print("figures written", counts)
