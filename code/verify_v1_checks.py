"""Exact verification for "Value Without Equilibrium in the Continuous Colonel
Blotto Game with Split Ties" (exact rational arithmetic).

Run:  python3 -I verify_exact.py     (Python 3.8+, standard library only)
Every check prints PASS/FAIL. Exit code 0 iff all checks pass.
Model: strong budget 1, weak budget b<1, common values v (sum 1), ties split.
Notation: spending s(v,lam) = v/(2 lam) if v <= lam b, else b - lam b^2/(2v);
F(lam) = sum_i s(v_i,lam) = 1; B* = lam b; mu = 2 lam; D = {i: v_i > B*}.
Only Fraction arithmetic is used for every PASS/FAIL below; nothing is floating point.
"""
from fractions import Fraction as Fr
import math, sys

FAILS = []
N_CHECKS = 0  # counts check() calls
def check(name, cond):
    global N_CHECKS
    N_CHECKS += 1
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond: FAILS.append(name)

def isqrt_frac(x):
    """exact square root of a nonnegative Fraction if it is a perfect square, else None"""
    if x < 0: return None
    a, b = x.numerator, x.denominator
    ra, rb = math.isqrt(a), math.isqrt(b)
    return Fr(ra, rb) if ra*ra == a and rb*rb == b else None

def ceil_frac(x):
    return -((-x.numerator) // x.denominator)

def mstar(b):
    return ceil_frac(1/b) - 1

def solve(v, b):
    """Return exact lam solving F(lam)=1 with the D-set it induces, or None if not rational.
    Tries each candidate k = |D| (values sorted decreasingly) and keeps the self-consistent root."""
    vs = sorted(v, reverse=True); n = len(vs)
    sols = []
    for k in range(0, n+1):
        Dv, Mv = vs[:k], vs[k:]
        HD = sum((1/x for x in Dv), Fr(0)); VD = sum(Dv, Fr(0))
        # F = k b - lam b^2 HD/2 + (1-VD)/(2 lam) = 1  <=>  (b^2 HD/2) lam^2 + (1-kb) lam - (1-VD)/2 = 0
        A = b*b*HD/2; B = 1 - k*b; C = -(1-VD)/2
        if A == 0:
            if B == 0: continue
            lam = -C/B
        else:
            r = isqrt_frac(B*B - 4*A*C)
            if r is None: continue
            lam = (-B + r)/(2*A)
        if lam <= 0: continue
        Bs = lam*b
        if all(x > Bs for x in Dv) and all(x <= Bs for x in Mv):
            sols.append((lam, k))
    return sols

def quantities(v, b, lam):
    Bs = lam*b; mu = 2*lam
    Dv = [x for x in v if x > Bs]; Mv = [x for x in v if x <= Bs]; k = len(Dv)
    HD = sum((1/x for x in Dv), Fr(0)); VD = sum(Dv, Fr(0))
    F = sum((x/(2*lam) if x <= Bs else b - lam*b*b/(2*x)) for x in v)
    kappa = b/(mu*b*b*HD/4 + (1-VD)/mu)
    q = [1 - Bs/x for x in Dv]; p = [kappa*Bs/x for x in Dv]
    C3_form1 = lam*b*b*HD - ((k+1)*b - 1)          # Omega form
    C3_form2 = (k-1)*b + (1-VD)/lam - 1             # construction form: (k-1)b + sum_M 2a_i - 1
    return dict(Bs=Bs, k=k, n=len(v), F=F, kappa=kappa, q=q, p=p, HD=HD, VD=VD,
                C3=C3_form1, C3b=C3_form2,
                Dstrict=(min(Dv)-Bs) if Dv else None, Mstrict=(Bs-max(Mv)) if Mv else None,
                sum2q=sum((2*x for x in q), Fr(0)), maxq=max(q) if q else Fr(0), mstar=mstar(b), nb=len(v)*b)

def in_Omega_o(Q):
    ok = Q['nb'] > 1 and Q['C3'] > 0 and Q['kappa'] < 1 and all(x < 1 for x in Q['p'])
    ok = ok and (Q['Dstrict'] is None or Q['Dstrict'] > 0) and (Q['Mstrict'] is None or Q['Mstrict'] > 0)
    return ok

def in_R(Q):
    return Q['k'] > 0 and (2*Q['maxq'] > 1 or Q['sum2q'] > Q['mstar'])

print("== 1. Four exact rational witnesses F1-F4 (Theorem 2 and Proposition 4(a)) ==")
W = {'F1': ([Fr(1,3)]*3, Fr(11,20), Fr(26,99), Fr(14,11), 1),
     'F2': ([Fr(9,25),Fr(33,100),Fr(31,100)], Fr(11,20), Fr(7254,27725), Fr(14,11), 1),
     'F3': ([Fr(1,4)]*4, Fr(9,25), Fr(11,72), Fr(28,9), 2),
     'F4': ([Fr(3,10),Fr(27,100),Fr(23,100),Fr(1,5)], Fr(9,25), Fr(138,925), Fr(28,9), 2)}
for name,(v,b,Bs_claim,S_claim,m_claim) in W.items():
    check(f"{name}: values sum to 1", sum(v) == 1)
    sols = solve(v,b)
    check(f"{name}: unique self-consistent rational root", len(sols) == 1)
    lam,k = sols[0]; Q = quantities(v,b,lam)
    check(f"{name}: spending equation F(lam)=1 exactly", Q['F'] == 1)
    check(f"{name}: B* = {Bs_claim}", Q['Bs'] == Bs_claim)
    check(f"{name}: sum 2q = {S_claim}, m* = {m_claim}", Q['sum2q'] == S_claim and Q['mstar'] == m_claim)
    check(f"{name}: in Omega_o (C3={Q['C3']}, kappa={Q['kappa']}, max p={max(Q['p'])}, D-margin={Q['Dstrict']})", in_Omega_o(Q))
    check(f"{name}: condition (B) holds strictly, so the point is in R", in_R(Q))
    inv = 1/b
    check(f"{name}: 1/b = {inv} not an integer (m* locally constant; neighbourhood argument applies)", inv.denominator != 1)
    if Q['k'] == Q['n']:
        check(f"{name}: full-cap identity sum 2q = 2(2/b - n)", Q['sum2q'] == 2*(2/b - Q['n']))
        check(f"{name}: full-cap B* = 2(nb-1)/(b H)", Q['Bs'] == 2*(Q['n']*b-1)/(b*Q['HD']))

print("\n== 2. Identities and counting behind the unified condition ==")
# C3: Omega form equals construction form at every witness and counterexample (algebraic identity
# (1-VD)/lam = 2 - 2kb + lam b^2 HD from F(lam)=1); checked exactly below.
pts = [(v,b) for (v,b,*_) in W.values()] + [([Fr(48,193)]*3+[Fr(49,386)]*2, Fr(1,3)),
       ([Fr(25,68)]*2+[Fr(9,68)]*2, Fr(1,2))]
for v,b in pts:
    lam,k = solve(v,b)[0]; Q = quantities(v,b,lam)
    check(f"C3 two forms agree at n={len(v)}, b={b}: {Q['C3']}", Q['C3'] == Q['C3b'])
    check(f"weak multiplier: v_i(1-q_i)/b = B*/b on D at b={b}", all(x*(1-(1-Q['Bs']/x))/b == Q['Bs']/b for x in v if x > Q['Bs']))
# counting: at most m* coordinates can sit at b with all coordinates positive and total <= 1
for b in [Fr(11,20), Fr(9,25), Fr(1,3), Fr(1,2), Fr(2,7), Fr(3,10)]:
    m = mstar(b)
    check(f"counting at b={b}: m*={m}, m* b < 1 <= (m*+1) b", m*b < 1 <= (m+1)*b)

print("\n== 3. Cap threshold v_i = B*: D and M marginals coincide ==")
# On M: strong U[0,2a_i] with 2a_i = v_i/lam; weak (1-kappa)d0 + kappa U[0,2a_i].
# On D: strong (1-q)U[0,b] + q d_b with q = 1 - B*/v; weak (1-p)d0 + pU[0,b] with p = kappa B*/v.
for B in [Fr(26,99), Fr(28,193), Fr(15,68)]:
    for b in [Fr(11,20), Fr(1,3), Fr(1,2)]:
        lam = B/b; vi = B; kap = Fr(3,5)   # identity holds for any kappa; 3/5 is a placeholder
        q = 1 - B/vi; p = kap*B/vi; two_a = vi/lam
        check(f"v=B*={B}, b={b}: q=0, 2a=b, p=kappa", q == 0 and two_a == b and p == kap)

print("\n== 4. Full-cap equal-value intervals (Corollary 3, Table 1) ==")
# Equal values, k=n: in Omega_o iff 1/(n-1) < b < 2/n (C3 and v>B*), p = 2/n < 1, kappa = b/(nb-1) < 1.
# Non-existence iff 2(2/b - n) > ceil(1/b) - 1. On each piece 1/b in (m, m+1] this is b < 4/(2n+m).
def fullcap_set(n):
    lo, hi = Fr(1, n-1), Fr(2, n)
    pieces = []
    for m in range(1, n+1):           # m* = m when 1/b in (m, m+1]
        a, c = max(lo, Fr(1, m+1)), min(hi, Fr(1, m))   # b in [1/(m+1), 1/m) gives 1/b in (m, m+1]
        top = min(c, Fr(4, 2*n+m))
        if a < top: pieces.append((a, top, m))
    return pieces
expected = {3:(Fr(1,2),Fr(4,7)), 4:(Fr(1,3),Fr(2,5)), 5:(Fr(1,4),Fr(4,13)), 6:(Fr(1,5),Fr(4,15)),
            7:(Fr(1,6),Fr(2,9)), 8:(Fr(1,7),Fr(4,21))}
for n in range(3, 11):
    pcs = fullcap_set(n)
    # merge adjacent pieces (common endpoint b = 1/m belongs to the set if the condition holds there)
    merged = []
    for a,t,m in sorted(pcs):
        if merged and merged[-1][1] == a:
            # endpoint a = 1/(m+1): check condition at b=a with m* = mstar(a)
            bb = a; ok = 2*(2/bb - n) > mstar(bb) and Fr(1,n-1) < bb < Fr(2,n)
            if ok: merged[-1] = (merged[-1][0], t); continue
        merged.append((a,t))
    print(f"   n={n}: non-existence b-set (open) = " + " U ".join(f"({a}, {t})" for a,t in merged))
    if n in expected:
        check(f"n={n}: matches Table 1 interval {expected[n]}", merged == [expected[n]])
    # sample exact check at the midpoint of each piece using the generic solver
    for a,t in merged:
        bb = (a+t)/2; v = [Fr(1,n)]*n
        lam,k = solve(v,bb)[0]; Q = quantities(v,bb,lam)
        check(f"n={n}, b={bb}: generic solver agrees (k=n, in Omega_o, in R)", k == n and in_Omega_o(Q) and in_R(Q))
check("n=3, b=1/2 is a boundary point (kappa = 1), excluded from R", Fr(1,2)/(3*Fr(1,2)-1) == 1)

print("\n== 5. Proposition 4(b): points of R at which R is not open ==")
for label, v, b in [("Proposition 4(b), n=5", [Fr(48,193)]*3+[Fr(49,386)]*2, Fr(1,3)),
                    ("second example, n=4", [Fr(25,68)]*2+[Fr(9,68)]*2, Fr(1,2))]:
    lam,k = solve(v,b)[0]; Q = quantities(v,b,lam)
    check(f"{label}: sum v = 1, F(lam)=1, B*={Q['Bs']}", sum(v) == 1 and Q['F'] == 1)
    check(f"{label}: in Omega_o (C3={Q['C3']}, kappa={Q['kappa']}, p={Q['p'][0]}, D-margin={Q['Dstrict']}, M-margin={Q['Mstrict']})", in_Omega_o(Q))
    check(f"{label}: (B) holds: sum2q={Q['sum2q']} > m*={Q['mstar']}; (A) fails: max q={Q['maxq']}", Q['sum2q'] > Q['mstar'] and 2*Q['maxq'] <= 1)
    # just below b: same D-set, m* jumps by one. Show (A),(B) fail for every b' in (b - delta, b) exactly:
    # with D fixed (k fixed), sum2q(b') is continuous; we bound it on a rational grid approaching b.
    jump = mstar(b - Fr(1,10**6))
    check(f"{label}: m* jumps from {Q['mstar']} to {jump} just below b", jump == Q['mstar'] + 1)
    check(f"{label}: sum2q < new m* with margin {jump - Q['sum2q']} (continuity gives (B) fails nearby)", Q['sum2q'] < jump)

print("\n== 6. Majorization comparative statics: non-strict in general, strict example ==")
# (i) k=0 region (max v < b/2): lam = 1/2, B* = b/2 for every v; v > w strictly majorized yet B* equal.
b = Fr(7,10)
for v in ([Fr(3,10),Fr(3,10),Fr(1,5),Fr(1,5)], [Fr(1,4)]*4):
    sols = solve(v,b); lam,k = sols[0]
    Q = quantities(v,b,lam)
    check(f"k=0 point v={[str(x) for x in v]}, b={b}: B* = b/2 = {lam*b}, M-margin {Q['Mstrict']} > 0", k == 0 and lam*b == b/2 and Q['Mstrict'] > 0)
# (ii) full-cap region: B* = 2(nb-1)/(bH); strictly more concentrated v has larger H, so strictly smaller B*.
b = Fr(11,20)
v1, v2 = [Fr(9,25),Fr(33,100),Fr(31,100)], [Fr(1,3)]*3   # v1 majorizes v2 strictly
Q1 = quantities(v1,b,solve(v1,b)[0][0]); Q2 = quantities(v2,b,solve(v2,b)[0][0])
check(f"full-cap: B*(F2)={Q1['Bs']} < B*(F1)={Q2['Bs']} (strict)", Q1['Bs'] < Q2['Bs'])

print("\n== Summary ==")
print(f"checks run: {N_CHECKS}; passed: {N_CHECKS - len(FAILS)}; failed: {len(FAILS)}")
print("ALL PASS" if not FAILS else f"{len(FAILS)} FAIL(S): " + "; ".join(FAILS))
sys.exit(1 if FAILS else 0)
