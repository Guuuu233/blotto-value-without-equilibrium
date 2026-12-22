"""Exact checks for version 2.0.0 of "Value Without Equilibrium in the Continuous
Colonel Blotto Game with Split Ties".  Rational arithmetic only.

Run:  python3 -I verify_exact.py        (Python 3.8+, standard library only)
Every check prints PASS or FAIL; exit code 0 iff all pass.  The 95 checks of
version 1.0.0 are kept unchanged in verify_v1_checks.py.  The theorems rest on the
proofs in the paper; the checks below guard the arithmetic and the formulas at
finitely many points.
"""
import math, os, sys
from fractions import Fraction as Fr
from itertools import product
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from regions import (balanced, capped, classify, classify_v1, in_omega,
                     interval_index, low_budget_value, spend)

COUNT, FAILS = 0, []


def check(name, cond):
    global COUNT
    COUNT += 1
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond:
        FAILS.append(name)


def fs(v):
    return "(" + ", ".join(str(x) for x in v) + ")"


def simplex(n, N):
    """Decreasing positive integer vectors of length n with sum N."""
    def rec(k, rest, top):
        if k == 1:
            if 1 <= rest <= top:
                yield (rest,)
            return
        for a in range(min(top, rest - k + 1), 0, -1):
            for t in rec(k - 1, rest - a, a):
                yield (a,) + t
    return rec(n, N, N)


def point(v, b, B):
    """Derived quantities at (v, b) with claimed value B; F(lambda) = 1 is checked."""
    lam = B / b
    D = [x for x in v if x > B]
    c = [b if x > B else x / lam for x in v]
    kap = b / (sum(c) - 1)
    p = [kap * B / x if x > B else kap for x in v]
    q = [1 - B / x for x in D]
    return dict(F=sum(spend(x, lam, b) for x in v), D=D, c=c, kap=kap, p=p, q=q, k=len(D),
                ms=math.ceil(1 / b) - 1, c3=sum(c) - b - 1, B=B)


print("== 1. Theorem 2 where the counting conditions of version 1.0.0 do not apply ==")
F = Fr
W = [("G1 threshold equality", [F(3, 7), F(2, 7), F(2, 7)], F(3, 5), F(2, 7)),
     ("G2 equal values", [F(1, 3)] * 3, F(3, 5), F(8, 27)),
     ("G3 one capped battlefield, b<1/2", [F(2, 5), F(1, 5), F(1, 5), F(1, 5)], F(4, 9), F(1, 5)),
     ("G4 integer 1/b", [F(5, 14), F(4, 14), F(3, 14), F(2, 14)], F(1, 2), F(5, 21)),
     ("G5 kappa=1, D full", [F(1, 3)] * 3, F(1, 2), F(2, 9)),
     ("G6 kappa=1, M nonempty", [F(8, 14), F(3, 14), F(3, 14)], F(2, 3), F(2, 7)),
     ("G7 integer 1/b, D full", [F(1, 5)] * 5, F(1, 3), F(4, 25))]
for name, v, b, B in W:
    P = point(v, b, B)
    check(f"{name}: v={fs(v)}, b={b}: sum v=1 and F(lambda)=1 at lambda b={B}", sum(v) == 1 and P["F"] == 1)
    check(f"{name}: in Omega (margin of (C3) = {P['c3']}, kappa = {P['kap']} <= 1)",
          P["c3"] >= 0 and P["kap"] <= 1 and in_omega(v, b))
    check(f"{name}: k={P['k']}, max v > b/2, D from the root-free test agrees",
          P["k"] > 0 and max(v) > b / 2 and sorted(capped(v, b)) == sorted(P["D"]))
    A, S = 2 * max(P["q"]) > 1, sum(2 * x for x in P["q"])
    if name[:2] != "G5":
        check(f"{name}: (A) fails (max q={max(P['q'])}), (B) fails (sum 2q={S} <= m*={P['ms']})",
              not A and S <= P["ms"])
    check(f"{name}: not certified by version 1.0.0", classify_v1(v, b) in ("undecided", "out"))
    # W*: means sum to b; each p in (0,1]; guarantee rho (sum c - 1) = B
    check(f"{name}: W* means sum to b, 0<p<=1, rho(sum c - 1)=B",
          sum(p * c / 2 for p, c in zip(P["p"], P["c"])) == b and all(0 < p <= 1 for p in P["p"])
          and P["kap"] * B / b * (sum(P["c"]) - 1) == B)
    # Key inequality: over a in [0,1], Z >= 0 with v(1-a/2)+Z/2 <= B the maximum of v(1-a)+Z is 2B-v
    for x in sorted(set(P["D"])):
        grid = [(F(i, 40), 2 * B - 2 * x + F(i, 40) * x) for i in range(41)]
        top = max(x * (1 - a) + Z for a, Z in grid if Z >= 0) if any(Z >= 0 for _, Z in grid) else None
        check(f"{name}: v_j={x}: bound 2B-v_j={2*B-x} < B={B}", (top is None or top == 2 * B - x) and 2 * B - x < B)
P = point([F(1, 3)] * 3, F(11, 20), F(26, 99))
check("first row of Table 1: v=(1/3,1/3,1/3), b=11/20, B*=26/99, k=3, kappa=11/13, in the interior (margin of (C3) > 0)",
      P["F"] == 1 and P["k"] == 3 and P["kap"] == F(11, 13) and P["c3"] > 0)
check("G5 and G6 have kappa exactly 1", all(point(v, b, B)["kap"] == 1 for n_, v, b, B in W if n_[:2] in ("G5", "G6")))
check("G6: on M, W* has p=1, so its marginal has no atom at 0", point(*W[5][1:])["p"][1:] == [1, 1])
check("G1: battlefields 2 and 3 sit exactly at the threshold, c=b", W[0][1][1] == W[0][3] and point(*W[0][1:])["c"][1] == W[0][2])

print("\n== 2. Low budgets: finite-support strategies, exact best responses ==")


def pair_probs(p):
    """Distribution on pairs with inclusion probabilities p_i in [0,1], sum 2 (systematic sampling)."""
    n, c = len(p), [F(0)]
    for x in p:
        c.append(c[-1] + x)
    cuts, out = sorted({z % 1 for z in c}) + [F(1)], {}
    for lo, hi in zip(cuts, cuts[1:]):
        u = (lo + hi) / 2
        at = lambda t: next(i for i in range(n) if c[i] <= t < c[i + 1])
        key = tuple(sorted((at(u), at(u + 1))))
        assert key[0] != key[1]
        out[key] = out.get(key, F(0)) + hi - lo
    return out


def strategies(v, b):
    n, H = len(v), sum(1 / x for x in v)
    r = [1 / (H * x) for x in v]
    m = interval_index(n, b)
    if m == 2:                                         # Theorem 3
        a_min = b / 2
        c = b + (1 - (n - 1) * b - a_min) / (2 * (n - 1))
        a = 1 - (n - 1) * c
        assert c > b and a > b / 2
        return (m, [(r[i], [b if l == i else F(0) for l in range(n)]) for i in range(n)],
                [(r[i], [a if l == i else c for l in range(n)]) for i in range(n)])
    s, eps = b / (m - 1), (1 - b * F((n - 1) * m + 1, m)) / (2 * n)
    assert eps > 0
    t = [None] + [F(j, m) * b + eps for j in range(1, m + 1)]
    Ws, Ss = [], []
    for (p, q), w in pair_probs([2 * x for x in r]).items():
        for i in range(m):
            y = [F(0)] * n; y[p] = i * s; y[q] = (m - 1 - i) * s; Ws.append((w / m, y))
        for j in range(1, m + 1):
            x = [t[m]] * n; x[p] = t[j]; x[q] = t[m + 1 - j]; Ss.append((w / m, x))
    return m, Ws, Ss


def best(own, budget, v, low):
    """Exact optimum of the opponent with the given budget against the finite mixture `own`.
    low=True: min over S's responses x of W's payoff (own = W's strategy);
    low=False: sup over W's responses y (own = S's strategy).
    On each battlefield only 'equal to a support point' or 'just above it' (or 0) matters."""
    n, menu = len(v), []
    for i in range(n):
        opt = {}
        for l in sorted({z[i] for _, z in own} | {F(0)}):
            win = sum((w * v[i] for w, z in own if (z[i] > l if low else z[i] < l)), F(0))
            tie = sum((w * v[i] for w, z in own if z[i] == l), F(0)) / 2
            above = win if low else win + 2 * tie
            opt[(l, 0)], opt[(l, 1)] = win + tie, above
        menu.append([(l, up, g) for (l, up), g in opt.items() if l <= budget])
    res = None
    for ch in product(*menu):
        tot = sum(c[0] for c in ch)
        if tot < budget or (tot == budget and not any(c[1] for c in ch)):
            g = sum(c[2] for c in ch)
            res = g if res is None else (min if low else max)(res, g)
    return res


vals = [[F(1, 2)] * 2, [F(7, 10), F(3, 10)], [F(1, 3)] * 3, [F(1, 2), F(3, 10), F(1, 5)],
        [F(9, 10), F(1, 20), F(1, 20)], [F(3, 5), F(3, 10), F(1, 10)], [F(1, 4)] * 4,
        [F(2, 5), F(3, 10), F(1, 5), F(1, 10)], [F(1, 5)] * 5]
for v in vals:
    n = len(v)
    for m in range(2, 5 if n <= 3 else 4):
        if m > 2 and not balanced(v):
            continue
        lo, hi = F(m - 1, (n - 1) * (m - 1) + 1), F(m, (n - 1) * m + 1)
        for b in (lo, (lo + hi) / 2, lo + (hi - lo) * F(99, 100)):
            mm, Ws, Ss = strategies(v, b)
            ok = (mm == m and sum(w for w, _ in Ws) == 1 == sum(w for w, _ in Ss)
                  and all(sum(y) <= b for _, y in Ws) and all(sum(x) <= 1 for _, x in Ss))
            V = low_budget_value(v, b)
            check(f"v={fs(v)}, b={b}, m={m}: both guarantees equal V={V}",
                  ok and best(Ws, F(1), v, True) == V == best(Ss, b, v, False)
                  and classify(v, b) in ("low", "lotto"))
check("critical budget: at b=1/n the value is 1/H (n=3, v=(1/2,3/10,1/5): 6/62=3/31)",
      low_budget_value([F(1, 2), F(3, 10), F(1, 5)], F(1, 3)) == F(3, 31))
check("the restriction in Proposition 4 binds: v=(3/5,3/10,1/10) is not balanced", not balanced([F(3, 5), F(3, 10), F(1, 10)]))

print("\n== 3. Equal values: the whole range of b (Corollary 5) ==")
for n in range(3, 11):
    v = [F(1, n)] * n
    ok = True
    for b in [F(1, 2 * n), F(1, n), F(2, 2 * n - 1), F(2 * n - 1, 2 * n * (n - 1)), F(1, n - 1),
              (F(1, n - 1) + F(2, n)) / 2, F(2, n) - F(1, 10**6), F(2, n), (F(2, n) + 1) / 2]:
        want = "zero" if b < F(1, n) else "low" if b < F(1, n - 1) else "none" if b < F(2, n) else "lotto"
        ok = ok and classify(v, b) == want
    check(f"n={n}: equilibrium fails exactly on [{F(1,n-1)}, {F(2,n)}) at the sampled b, nothing left open", ok)
    B = 2 * (n * F(1, n - 1) - 1) / (F(1, n - 1) * n * n)
    check(f"n={n}: value at b=1/(n-1) is 2/H={F(2,n*n)}, the limit of 2(m-1)/(mH)", B == F(2, n * n))

print("\n== 4. Region map on exact grids (Proposition 6) ==")
for n, N in ((2, 24), (3, 30), (4, 18), (5, 14)):
    bs = sorted({F(p, q) for q in range(2, 13) for p in range(1, q)} | {F(2, 2 * n - 1), F(3, 3 * n - 2)})
    tot, bad, cnt = 0, dict(dom=0, eqv=0, old=0, lam=0), {}
    for t in simplex(n, N):
        v = [F(x, N) for x in t]
        for b in bs:
            new = classify(v, b); cnt[new] = cnt.get(new, 0) + 1; tot += 1
            om = in_omega(v, b)
            bad["dom"] += om and (n - 1) * b < 1
            if n * b > 1:
                bad["eqv"] += (not capped(v, b)) != (max(v) <= b / 2)
                old = classify_v1(v, b)
                bad["old"] += (old in ("none", "undecided") and new != "none") or ((old == "lotto") != (new == "lotto"))
            bad["lam"] += new == "none" and not om
    print(f"   n={n}: {tot} points: " + ", ".join(f"{k}={cnt[k]}" for k in sorted(cnt)))
    check(f"n={n}: Omega implies (n-1)b >= 1", bad["dom"] == 0)
    check(f"n={n}: D empty if and only if max v <= b/2", bad["eqv"] == 0)
    check(f"n={n}: certified and undecided points of version 1.0.0 are all in the new non-existence region; existence region unchanged",
          bad["old"] == 0 and bad["lam"] == 0)
    if n == 2:
        check("n=2: Omega is empty on the grid", cnt.get("none", 0) == 0 and cnt.get("lotto", 0) == 0)
v5, e = [F(48, 193)] * 3 + [F(49, 386)] * 2, F(1, 10**6)
check("at the version 1.0.0 example n=5, b=1/3 where the old set was not open, both sides are now in the region",
      [classify_v1(v5, x) for x in (F(1, 3), F(1, 3) - e)] == ["none", "undecided"]
      and [classify(v5, x) for x in (F(1, 3), F(1, 3) - e)] == ["none", "none"])
check("the new region is not open in the full parameter space: n=3, equal values, b=1/2 in, b=1/2-1e-6 out",
      classify([F(1, 3)] * 3, F(1, 2)) == "none" and classify([F(1, 3)] * 3, F(1, 2) - e) == "low")
check("outside Omega, max v > b/2 does not exclude an equilibrium: n=3, equal values, b=2/5",
      classify([F(1, 3)] * 3, F(2, 5)) == "low" and F(1, 3) > F(1, 5))
check("uncovered points exist: (3/5,3/10,1/10) at b=9/20 and (9/10,1/20,1/20) at b=3/5",
      classify([F(3, 5), F(3, 10), F(1, 10)], F(9, 20)) == "open" == classify([F(9, 10), F(1, 20), F(1, 20)], F(3, 5)))

print("\n== 5. Concentration at low budgets (Theorem 7(b)) ==")
pairs = [([F(1, 2), F(3, 10), F(1, 5)], [F(2, 5), F(3, 10), F(3, 10)]),
         ([F(2, 5), F(3, 10), F(3, 10)], [F(1, 3)] * 3),
         ([F(3, 10), F(3, 10), F(1, 5), F(1, 5)], [F(1, 4)] * 4)]
for x, y in pairs:
    n = len(x)
    for b in (F(1, n), F(3, 3 * n - 2)):
        check(f"b={b}: V{fs(x)}={low_budget_value(x,b)} < V{fs(y)}={low_budget_value(y,b)}",
              (b == F(1, n) or (balanced(x) and balanced(y))) and low_budget_value(x, b) < low_budget_value(y, b))

print("\n== Summary ==")
print(f"checks run: {COUNT}; passed: {COUNT - len(FAILS)}; failed: {len(FAILS)}")
print("ALL PASS" if not FAILS else "FAILED: " + "; ".join(FAILS))
sys.exit(1 if FAILS else 0)
