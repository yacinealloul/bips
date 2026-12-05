"""Checks for the second parts of PROOF-E2.md revision 15, PROOF-E2-QROM.md revision 13 and PROOF-E2-E2E.md
revision 9 (internal check 11, PROOF-E2-CHECK11.md).

Run with `python3 -I -B proof_e2_r15b.py` (standard library only); a second run prints the same bytes. The toy
ledger of proof_e2_r15.py and the bound functions of proof_e2_e2e9.py are imported (their directory is put on the
path explicitly, since -I does not add it); neither module runs its checks on import.

  G1  Strict "published before tau" (finding 2). On the exact two-height toy of proof_e2_r15.py (tau_1 = 2, times
      0, 2 and never), the creation body read strictly before tau_1 equals P_rho on every LP0 run, so Fork_P = Fork on
      every LP0 pair; read "at or before tau_1" (a candidate published at exactly tau_1 counts), it differs from
      P_rho on some LP0 runs and Fork_P differs from that Fork on some LP0 pairs. Counts on LP0 and on LP.
  G2  Theorem 2 without L5b (finding 1). On the same toy: on LP0, not Fork implies not Fork_P on every pair (so L4,
      no Fork at the members, gives not Fork_P there); off LP0 there are pairs with not Fork and Fork_P, so L4 alone
      does not give the event the per-address theorem excludes, and LP0 must be stated.
  G3  Content binding with the composed hash bound (finding 7). For both budgets: the real Q* at which
      B_comb(Q) + 8 (Q + 1)^2 2^16 2^-256 = Q 2^-128, as 109 minus a small number of bits; the last integer Q_int
      meeting the criterion and its distance 2^109 - Q_int (as a power of two); the next integer fails; Q = 1 meets
      it. The certified set is an interval because log(B_comb(Q)/Q) and log((Q + 1)^2 / Q) are convex in log Q (the
      first checked on proof_e2_e2e9.py's grid, the second analytic: 2 ln(e^x + 1) - x), and a sum of log-convex
      functions is log-convex; the grid check is repeated here for the sum. The binding term alone: last integer
      2^109 - 3 (2^16 targets), 2^101 - 3 (2^24), in integers.
  G4  Text: the check-11 answers are in the three notes, the replaced sentences are gone, and no note claims human
      review.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import proof_e2_r15 as T  # noqa: E402  (toy ledger)
import proof_e2_e2e9 as E  # noqa: E402  (bound functions)
from decimal import Decimal, getcontext  # noqa: E402

RESULTS = []


def say(s=""):
    print(s)


def check(label, ok):
    RESULTS.append(bool(ok))
    say(("  PASS  " if ok else "  FAIL  ") + label)


# ------------------------------------------------------------------------------------------------ G1, G2 toy
def nonstrict_star(C0, C1):
    lim = T.TAU1 + 1  # "at or before tau_1": times are integers, so pub < tau_1 + 1
    s0 = T.first_valid(C0, None, lim)
    s1 = None if s0 is None else T.first_valid(C1, s0, lim)
    return (s0, s1)


def g1_g2():
    st = dict(runs=0, pairs=0, L0=0, L=0, strict_wrong_L0=0, strict_ne_L0=0,
              ns_wrong_L0=0, ns_wrong_L=0, ns_ne_L0=0, ns_ne_L=0,
              l4_fail_L0=0, l4_gap_off=0)
    example = None
    for C0, C1 in T.runs():
        st["runs"] += 1
        r = T.analyse(C0, C1)
        ns = nonstrict_star(C0, C1)
        st["L0"] += r["L0"]
        st["L"] += r["L"]
        if r["L0"]:
            st["strict_wrong_L0"] += r["star"] != r["P"]
            if ns != r["P"]:
                st["ns_wrong_L0"] += 1
                st["ns_wrong_L"] += r["L"]
        for fin in T.finals(C0, C1):
            st["pairs"] += 1
            F = T.fork(fin, r["star"])
            FP = T.fork(fin, r["P"])
            FN = T.fork(fin, ns)
            if r["L0"]:
                st["strict_ne_L0"] += F != FP
                if FN != FP:
                    st["ns_ne_L0"] += 1
                    st["ns_ne_L"] += r["L"]
                    if example is None:
                        example = (T.describe(C0, C1), fin, r, ns, F, FP, FN)
                st["l4_fail_L0"] += (not F) and FP
            else:
                st["l4_gap_off"] += (not F) and FP
    say(f"    toy ledger of proof_e2_r15.py: {st['runs']:,} runs, {st['pairs']:,} (run, final chain) pairs; LP0 on "
        f"{st['L0']:,} runs, LP on {st['L']:,}")
    say("G1  strict publication before tau in body*")
    say(f"    strict body*: runs in LP0 with body* != P_rho: {st['strict_wrong_L0']}; pairs in LP0 with Fork != Fork_P: "
        f"{st['strict_ne_L0']}")
    say(f"    non-strict body* (published at or before tau_1): runs in LP0 with body* != P_rho: "
        f"{st['ns_wrong_L0']:,} (in LP: {st['ns_wrong_L']:,}); pairs in LP0 with Fork != Fork_P: {st['ns_ne_L0']:,} "
        f"(in LP: {st['ns_ne_L']:,})")
    if example:
        d, fin, r, ns, F, FP, FN = example
        say(f"    example: {d}")
        say(f"      strict body* = {r['star']}, P_rho = {r['P']}, non-strict body* = {ns}; C_inf = {fin}: "
            f"Fork {F}, Fork_P {FP}, non-strict Fork {FN}")
    check("G1 with the strict reading Fork_P = Fork on every LP0 pair; with the non-strict reading Lemma FP fails on "
          "some LP0 pairs (none of them in LP on this toy)",
          st["strict_wrong_L0"] == 0 and st["strict_ne_L0"] == 0 and st["ns_ne_L0"] > 0 and st["ns_wrong_L0"] > 0)
    say("G2  Theorem 2 without L5b: what L4 gives")
    say(f"    pairs in LP0 with not Fork and Fork_P: {st['l4_fail_L0']}; pairs outside LP0 with not Fork and Fork_P: "
        f"{st['l4_gap_off']:,}")
    check("G2 on LP0, no Fork gives no Fork_P on every pair; off LP0 it does not, so the conclusion needs LP0",
          st["l4_fail_L0"] == 0 and st["l4_gap_off"] > 0)


# ------------------------------------------------------------------------------------------------ G3 binding
def g3():
    say("G3  content binding: the generic binding bound alone, and added to the composed hash bound")
    getcontext().prec = 100
    D = Decimal
    ok = True
    for le, top in ((16, 109), (24, 101)):
        N = 2 ** le
        lo, hi = 1, 2 ** 128
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if E.certified(mid, N):
                lo = mid
            else:
                hi = mid
        say(f"    binding term alone, N = 2^{le}: last certified integer Q = 2^{top} - {2 ** top - lo}")
        ok &= lo == 2 ** top - 3
    c = E.pw(-128)
    bind = lambda Q: 8 * (Q + 1) ** 2 * E.pw(16) * E.pw(-256)  # noqa: E731
    for bud in ("I", "II"):
        B = E.BUD[bud]
        meets = lambda Q: E.COMP(B, D(Q), E.TBC) + bind(D(Q)) <= D(Q) * c  # noqa: E731
        lo, hi = 2 ** 100, 2 ** 109
        assert meets(lo) and not meets(hi)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if meets(mid):
                lo = mid
            else:
                hi = mid
        qint = lo
        nxt = not meets(qint + 1)
        one = meets(1)
        # real crossover, in bits below 109
        a, b2 = D(108), D(109)
        for _ in range(300):
            m = (a + b2) / 2
            Q = E.pw(m)
            if E.COMP(B, Q, E.TBC) + bind(Q) <= Q * c:
                a = m
            else:
                b2 = m
        below = D(109) - a
        gap = 2 ** 109 - qint
        lgap = E.log2(D(gap))
        # log-convexity of the sum on the grid of proof_e2_e2e9.py (2,049 points in log2 Q from 0 to 128)
        mx, at, cv = E.scan(E.COMP, B, E.TBC, extra=bind)
        say(f"    budget {bud:2}: B_comb + binding meets Q 2^-128 up to Q* = 2^(109 - {float(below):.4e}); last "
            f"integer Q_int = 2^109 - 2^{lgap:.6f}; Q_int + 1 fails: {nxt}; Q = 1 meets it: {one}; sum log-convex on "
            f"the grid: {cv}")
        ok &= nxt and one and cv and below > 0
        if bud == "I":
            ok &= f"{float(below):.3e}" == "1.672e-13" and f"{lgap:.2f}" == "66.03"
        else:
            ok &= f"{float(below):.3e}" == "4.274e-11" and f"{lgap:.2f}" == "74.03"
    check("G3 binding term alone: last integer 2^109 - 3 (2^101 - 3); with B_comb added: Q* = 2^(109 - 1.672e-13) (I), "
          "2^(109 - 4.274e-11) (II), last integer about 2^66.03 (I) and 2^74.03 (II) below 2^109; an interval from 1",
          ok)


# ------------------------------------------------------------------------------------------------ G4 text
def g4():
    say("G4  text")
    rd = lambda f: " ".join(open(os.path.join(HERE, f), encoding="utf-8").read().split())  # noqa: E731
    main = rd("PROOF-E2.md")
    qrom = rd("PROOF-E2-QROM.md")
    e2e = rd("PROOF-E2-E2E.md")
    need = [
        (main, "### 14.17 Revision 15, second part (eleventh internal check, `PROOF-E2-CHECK11.md`)"),
        (main, "**published strictly before tau**"),
        (main, "a header with no body published strictly before tau_rho that is valid on V(tau_rho) below it"),
        (main, "created at or after tau"),
        (main, "Pr[an unauthorised consumption of an owner coin at a member address, and LP0] <= eps_cl + Adv_fb"),
        (main, "T_P(X) is fixed before it"),
        (main, "the bound eps_cl + Adv_fb on BAD and not Fork_P stands"),
        (main, "Pr[BAD and not Fork_P] <= (sqrt(eps_G) + 2 Q sqrt(eps_S))^2"),
        (main, "- **Fork_P, and on LP0 Fork:**"),
        (main, "proof_e2_r15b.py"),
        (qrom, "## 29. Revision 13, second part: the eleventh internal check (`PROOF-E2-CHECK11.md`)"),
        (qrom, "Revision 12's sentence, kept for the record"),
        (qrom, "`PROOF-E2-QROM-r13.md`"),
        (e2e, "## 23. Revision 9, second part (eleventh internal check, `PROOF-E2-CHECK11.md`)"),
        (e2e, "every honest validator's verdict with its time and the prefix it judges"),
        (e2e, "BAD and not Fork_P are admissible"),
        (e2e, "2^(109 - 1.672e-13)"),
        (e2e, "that is Fork_P(rho_g)"),
    ]
    gone = [
        (main, "(revision 8) is not edited by this revision; its displays still print the semantic Fork"),
        (main, "`PROOF-E2-E2E.md` revision 8 is not edited by this revision: its displays"),
        (main, "Since revision 14 each of them also assumes premise TD, or TV with CB, on every execution"),
        (main, "Every \"no theft\" below rests on Theorem 1 and so, since revision 14, on premise TD or TV with CB"),
        (main, "Theorem 1 in its per-address form (no Fork_alpha, given by L4) says the consuming transaction"),
        (main, "and T*(X) is fixed before it.)"),
        (qrom, "so this item, and Theorems 1-Q and 1-Q', are conditional on TD. TV with CB"),
        (qrom, "commitments, recovery, ledger) are in `PROOF-E2-E2E.md` (revision 8)."),
        (e2e, "BAD and not Fork are admissible"),
        (e2e, "only up to a real Q slightly below 2^109 - 3"),
    ]
    miss = [s for t, s in need if s not in t]
    stale = [s for t, s in gone if s in t]
    say(f"    missing: {miss or 'none'}")
    say(f"    stale: {stale or 'none'}")
    for name, t in (("PROOF-E2.md", main), ("PROOF-E2-QROM.md", qrom), ("PROOF-E2-E2E.md", e2e)):
        bad = [p for p in ("has been reviewed by a human", "reviewed by a human cryptographer and",
                           "human review is complete") if p in t]
        say(f"    {name}: claims of human review: {bad or 'none'}")
        stale += bad
    check("G4 the check-11 answers are in the notes, the replaced sentences are gone, and no note claims human review",
          not miss and not stale)


if __name__ == "__main__":
    g1_g2()
    g3()
    g4()
    say(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
