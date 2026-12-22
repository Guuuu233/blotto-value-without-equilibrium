"""Exact classification of parameter points (v, b) by the results of the paper.

All decisions use rational arithmetic only.  The root lambda of F(lambda) = 1 is
never computed: F is strictly decreasing, so lambda < L if and only if F(L) < 1,
and every condition of the paper can be written as a comparison of lambda with a
rational number.  Shared by verify_exact.py and make_figures.py.
"""
from fractions import Fraction as Fr


def spend(x, L, b):
    return x / (2 * L) if x <= L * b else b - L * b * b / (2 * x)


def lam_lt(v, b, L):
    """True iff lambda(v, b) < L, for L > 0 and n b > 1."""
    return sum(spend(x, L, b) for x in v) < 1


def capped(v, b):
    """Values of the capped battlefields, v_i > lambda b."""
    return [x for x in v if lam_lt(v, b, x / b)]


def in_omega(v, b):
    """n b > 1 and (D empty or (C3)); (C3) reads lambda b^2 H_D >= (k+1) b - 1."""
    if len(v) * b <= 1:
        return False
    D = capped(v, b)
    if not D:
        return True
    L0 = ((len(D) + 1) * b - 1) / (b * b * sum(1 / x for x in D))
    return L0 <= 0 or not lam_lt(v, b, L0)


def balanced(v):
    """2/(H v_i) <= 1 for every i."""
    H = sum(1 / x for x in v)
    return 2 <= H * min(v)


def interval_index(n, b):
    """m with b_m <= b < b_{m+1}, for 1/n <= b < 1/(n-1)."""
    return int(b / (1 - (n - 1) * b)) + 1


def low_budget_value(v, b):
    m = interval_index(len(v), b)
    return Fr(2 * (m - 1), m) / sum(1 / x for x in v)


def classify(v, b):
    """'zero'  n b < 1: equilibrium, value 0
       'lotto' max v_i <= b/2: equilibrium with the uniform marginals
       'none'  in Omega with max v_i > b/2: value but no equilibrium
       'low'   low-budget interval, finite-support equilibrium
       'open'  not covered"""
    n = len(v)
    if n * b < 1:
        return "zero"
    if max(v) <= b / 2:
        return "lotto"
    if in_omega(v, b):
        return "none"
    if (n - 1) * b < 1 and (interval_index(n, b) == 2 or balanced(v)):
        return "low"
    return "open"


def classify_v1(v, b):
    """Classification by the results of version 1.0.0 of the paper:
    'lotto', 'none' (counting conditions (A) or (B) on the subdomain Omega^o),
    'undecided' (D nonempty in Omega^o), 'out' (everything else)."""
    n = len(v)
    if n * b <= 1:
        return "out"
    if max(v) <= b / 2:
        return "lotto"
    D = capped(v, b)
    k, HD = len(D), sum(1 / x for x in D)
    L0 = ((k + 1) * b - 1) / (b * b * HD)
    strict_c3 = L0 <= 0 or sum(spend(x, L0, b) for x in v) > 1          # lambda > L0
    no_tie = all(sum(spend(x, y / b, b) for x in v) != 1 for y in v)     # v_i != lambda b
    if not (strict_c3 and no_tie):
        return "out"
    A = any(lam_lt(v, b, x / (2 * b)) for x in D)                        # v_i > 2 lambda b
    ms = -((-1 / b) // 1) - 1
    LB = (2 * k - ms) / (2 * b * HD)                                     # sum 2q_i > m*
    B = LB > 0 and lam_lt(v, b, LB)
    return "none" if A or B else "undecided"
