"""Recomputes the security figures that bip-sundial.md quotes from the proof notes.

Run: python3 -I -B bip_figures.py > bip_figures.out   (standard library only; a second run prints the same bytes)

It loads the bound functions of proofs/proof_e2_r12b.py (the notes' figure script for these bounds) and prints,
for each bound the draft quotes, log2 B(1), log2 B(2^128), max log2(B(Q)/Q) over 1 <= Q <= 2^128 and the crossover
(the Q at which the bound reaches one). It then recomputes the charge eps_TB for the analysis cap TB with the sharper
discard bound of the notes' PROOF-E2-E2E.md revision 8 (5.6 item 4: the exponent c(13), the minimiser x* and c(x*),
and the earlier union exponent for comparison), the prefix route for a repeated seed (3.4 item 2: C(K, 2) 2^-256 with
K = 14 N_A, against delta_R), and the recovery rows with 2^-1000 >= eps_TB added, as proofs/proof_e2_r13b.py and
proofs/proof_e2_r14b.py do. It also recomputes the limits of the generic content-binding bound (PROOF-E2-E2E.md
6.4): the real Q at which it stops meeting the per-query criterion, the last certified integer Q of the binding term
alone (exact integer arithmetic), and, with the composed hash bound added, the last certified integer of the sum
(integer bisection, as proofs/proof_e2_r15b.py G3 does) and the share of Q 2^-128 the composed hash bound uses
(PROOF-E2-E2E.md revision 9, 6.4). It recomputes the record-target counts of PROOF-E2.md revision 16, 2.2: N_e per
owner identity (at most P_alpha = 144 heights of 6,553 ordinals), 64 N_e with one owner identity per field, 64 m N_e
with m = 2, and the classical and quantum record terms at Q = 2^128. Then the reorganisation slack W + C <= P - M_T and
the recovery window.
"""

import importlib.util
import os
from decimal import ROUND_CEILING, Decimal as D, localcontext

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.join(HERE, "proofs", "proof_e2_r12b.py")
spec = importlib.util.spec_from_file_location("proof_e2_r12b", NOTES)
N = importlib.util.module_from_spec(spec)
spec.loader.exec_module(N)


def crossover(f, lo=100, hi=200):
    """log2 Q at which log2 f(Q) = 0, by bisection (f increasing in Q)."""
    lo, hi = D(lo), D(hi)
    for _ in range(80):
        mid = (lo + hi) / 2
        if N.lg(f(N.p2(mid))) < 0:
            lo = mid
        else:
            hi = mid
    return lo


def line(name, f):
    q1, qh, mx, conv = N.profile(f)
    return (f"  {name:46s} Q=1 {N.f9(q1)}  Q=2^128 {float(qh):.6f}  max {float(mx):.6f}  "
            f"crossover 2^{float(crossover(f)):.4f}  convex {conv}")


def log2_binom_ub(nn, k):
    """Upper bound on log2 C(nn, k): nn H2(k / nn)."""
    x = D(k) / D(nn)
    return D(nn) * (-(x * N.lg(x)) - (1 - x) * N.lg(1 - x))


def c_tb(x, lp):
    """Per-N_A exponent of the discard bound p^(13A) (1 + x/2)^(A/2) (1 + x)^(27A/2) x^(-13A), log2 p = lp."""
    x = D(x)
    return 13 * lp + N.lg(1 + x / 2) / 2 + D(27) / 2 * N.lg(1 + x) - 13 * N.lg(x)


def x_star():
    """Minimiser of c_tb in x: root of 1/(4 (1 + x/2)) + 27/(2 (1 + x)) - 13/x, by bisection."""
    g = lambda x: D(1) / (4 * (1 + x / 2)) + D(27) / (2 * (1 + x)) - D(13) / x
    lo, hi = D(1), D(100)
    for _ in range(300):
        mid = (lo + hi) / 2
        if g(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def tb_lines():
    """eps_TB = Pr[TB_fire and not Rep_K] <= 2^(c(13) N_A), p = N_A 2^-128 (1 + 2^-63) (PROOF-E2-E2E.md revision 8,
    5.6 item 4); the earlier union C(14 N_A, 13 N_A) p^(13 N_A) for comparison; the prefix route for a repeated seed;
    then the recovery rows with the charge 2^-1000 (an upper bound on eps_TB at both budgets) added where the notes
    add it: outside the Spoof bound, outside Lemma BB, and inside the composed bound through Lemma BB."""
    print("Analysis cap TB charged (eps_TB), and the recovery rows with 2^-1000 >= eps_TB added")
    tbc = N.p2(-1000)
    xs = x_star()
    for k, e in (("I", 32), ("II", 40)):
        lp = D(e) - 128 + N.lg(1 + N.p2(-63))
        c13, cs = c_tb(13, lp), c_tb(xs, lp)
        old = log2_binom_ub(14, 13) + 13 * lp
        print(f" budget {k}: eps_TB <= 2^(c N_A), c = c(13) = {float(c13):.9f}; x* = {float(xs):.9f}, "
              f"c(x*) = {float(cs):.9f}; below 2^-1000: {c13 * N.p2(e) < -1000}")
        print(f"   earlier union C(14 N_A, 13 N_A) p^(13 N_A), entropy form: {float(old):.9f} per N_A "
              f"(above -{1242 if k == 'I' else 1138}.803: {old > -(1242 if k == 'I' else 1138) - D('0.803')})")
        na = N.p2(e)
        kk = 14 * na
        rep = N.lg(kk * (kk - 1) / 2) - 256
        dr = N.lg((16 * na) ** 2) - 257
        outw = rep.quantize(D("0.0001"), rounding=ROUND_CEILING)
        print(f"   prefix route: C(K, 2) 2^-256 = 2^{float(rep):.9f} <= 2^{outw} (outward) at K = 14 N_A; plus "
              f"2^-1000 below delta_R = 2^{float(dr):.0f}: {N.p2(rep) + tbc < N.p2(dr)}")
        B = N.BUD[k]
        sp, bb = N.spoof(B), N.bb(B)
        bb_tb = (lambda Q, bb=bb: bb(Q) + tbc)
        print(line("Spoof (Theorem RC) + eps_TB", lambda Q, sp=sp: sp(Q) + tbc))
        print(line("Lemma BB + eps_TB", bb_tb))
        print(line("composed, through Lemma BB + eps_TB", N.composed(B, bb_tb)))


def content_binding_lines():
    """Generic bound 8 (Q + 1)^2 N 2^-256 on a second preimage of one of N Merkle nodes (PROOF-E2-E2E.md 6.4): the
    largest real Q with bound <= Q 2^-128 (Q + 2 + 1/Q <= 2^128 / (8 N)), the Q at which the bound reaches one, and the
    last certified integer Q (8 N (Q + 1)^2 <= Q 2^128 in integers; the certified set is an interval because the
    left side minus the right is convex in Q). Then, for N = 2^16, the same bound added to the composed hash bound
    (through Lemma BB, with 2^-1000 >= eps_TB): the last integer Q at which the sum meets Q 2^-128 (integer bisection
    from 2^100, which meets it, to 2^109, which does not), whether the next integer fails, the real crossover in bits
    below 109, and the share of Q 2^-128 that the composed hash bound alone uses at its worst Q."""
    print("Bitcoin content binding, generic bound 8 (Q + 1)^2 N 2^-256")
    for ln in (16, 24):
        t = N.p2(128) / (8 * N.p2(ln))
        # largest root of Q^2 - (t - 2) Q + 1 = 0
        u = t - 2
        qs = (u + (u * u - 4).sqrt()) / 2
        one = N.p2((D(256) - 3 - ln) / 2) - 1
        nn = 2 ** ln
        cert = lambda q, nn=nn: 8 * nn * (q + 1) ** 2 <= q * 2 ** 128  # noqa: E731
        lo, hi = 1, 2 ** 128
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if cert(mid):
                lo = mid
            else:
                hi = mid
        top = 128 - 3 - ln
        print(f"  N = 2^{ln}: per-query criterion certified up to Q = 2^{float(N.lg(qs)):.9f}; "
              f"bound reaches one at Q = 2^{float(N.lg(one)):.3f}; last certified integer Q = 2^{top} - "
              f"{2 ** top - lo} (Q = 1 certified: {cert(1)})")
    print(" with the composed hash bound added (N = 2^16)")
    tbc = N.p2(-1000)
    with localcontext() as ctx:
        ctx.prec = 100
        c = N.p2(-128)
        bind = lambda Q: 8 * (Q + 1) ** 2 * N.p2(16) * N.p2(-256)  # noqa: E731
        for k, B in N.BUD.items():
            bb_tb = (lambda Q, bb=N.bb(B): bb(Q) + tbc)
            comp = N.composed(B, bb_tb)
            meets = lambda Q, comp=comp: comp(D(Q)) + bind(D(Q)) <= D(Q) * c  # noqa: E731
            lo, hi = 2 ** 100, 2 ** 109
            assert meets(lo) and not meets(hi)
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if meets(mid):
                    lo = mid
                else:
                    hi = mid
            a, b = D(108), D(109)
            for _ in range(300):
                mid = (a + b) / 2
                q = N.p2(mid)
                if comp(q) + bind(q) <= q * c:
                    a = mid
                else:
                    b = mid
            share = N.profile(comp)[2] + 128
            print(f"  budget {k}: sum meets Q 2^-128 up to Q = 2^(109 - {float(D(109) - a):.4e}); last certified "
                  f"integer Q = 2^109 - 2^{float(N.lg(D(2 ** 109 - lo))):.6f}; next integer fails: {not meets(lo + 1)}; "
                  f"Q = 1 meets it: {meets(1)}; the composed hash bound alone uses at most 2^{float(share):.9f} of "
                  f"Q 2^-128 (an allowance Q 2^-129 fits beside it: {share < -1})")


def record_target_lines():
    """N_e = P_alpha 6,553 targets per owner identity (truncation, every transcript); 64 N_e per record input with one
    owner identity per field; 64 m N_e on a B_coll branch; the classical record term 64 q_c N_e 2^-320 and the quantum
    record term 8 (Q + 1)^2 64 N_e 2^-320, both at Q = q_c = 2^128 (PROOF-E2.md 2.2 and Lemma C)."""
    print("Record targets (truncation to 6,553 ordinals per height)")
    ne = 144 * 6553
    t64 = 64 * ne
    print(f"  N_e = {ne:,}; 64 N_e = {t64:,} (log2 {float(N.lg(D(t64))):.6f}); 64 m N_e = {64 * 2 * ne:,} (m = 2)")
    cl = N.lg(D(t64) * N.p2(128) * N.p2(-320))
    qu = N.lg(8 * (N.p2(128) + 1) ** 2 * D(t64) * N.p2(-320))
    print(f"  record terms at Q = 2^128: classical 2^{float(cl):.6f}, quantum 2^{float(qu):.6f}")


def main():
    print("Security figures (budgets I and II of the notes)")
    for k, B in N.BUD.items():
        print(f" budget {k}")
        print(line("Theorem 1-Q', single chain, as printed", N.printed_1qp(B)))
        print(line("Lemma BB (birth binding, Lemma DP)", N.bb(B)))
        print(line("Spoof (Theorem RC)", N.spoof(B)))
        print(line("composed (Lemma W, delta_R, Theorem F, Spoof)", N.composed(B, N.bb(B))))
        bf = N.BF(B)
        print(line("Theorem F, B_F(Q + V_F)", lambda Q, bf=bf: bf(D(Q) + N.V_F)))
    print(f" V_F = {N.V_F}")
    tb_lines()
    content_binding_lines()
    record_target_lines()

    print("Wallet slack at the earliest release: largest W with W + C <= P - M_T, C = 3")
    pairs = [(P, M) for P in (6, 12, 36, 144) for M in (3, 6, 20, 50, 100) if M <= P - 3]
    print("  " + "; ".join(f"P {P}, M_T {M}: W <= {P - M - 3}" for P, M in pairs))

    print("Recovery window L P (10-minute blocks) and the last useful restore, (L - 2) P - 1 - W blocks after birth")
    for lam, L in ((1, 1023), (4, 255)):
        cells = []
        for P in (6, 12, 36, 144):
            days = D(L * P * 10) / D(1440)
            last = D(((L - 2) * P - 1) * 10) / D(1440)
            sweep = D((L * P // 2 - 2 * P - 1) * 10) / D(1440)
            cells.append(f"P {P}: window {float(days):.1f} days, last restore {float(last):.1f} days (W = 0), "
                         f"with the RC8 sweep {float(sweep):.1f} days after the loss")
        print(f"  Lambda {lam} (L {L}): " + "; ".join(cells))


if __name__ == "__main__":
    main()
