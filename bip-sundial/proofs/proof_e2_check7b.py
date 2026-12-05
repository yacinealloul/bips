"""Seventh check, second independent checker (named check7b to avoid the file proof_e2_check7.py that a concurrent
checker of another workflow run wrote at 15:42 the same day).

Run: python3 -I proof_e2_check7b.py   (standard library only; saved output proof_e2_check7b.out)

Written from the text of PROOF-E2.md revision 11, PROOF-E2-QROM.md revision 9 and PROOF-E2-E2E.md revision 5, not by
importing the authors' scripts. Items:
  H1  Theorem 1-Q' (AC, one chain, D40) from its printed formula; Lemma BB's re-count; composition with Lemma W and
      Theorem F; crossovers and the per-query criterion
  H2  how the restore scan's tree evaluations are charged: four accountings (as written, all potential trees as
      targets, scan tree evaluations counted as honest calls, Spoof outside the square root)
  H3  Theorem RC: Pr[Spoof]
  H4  Theorem F: checksum chain k = 80, worst verification, V_F, B_F(Q + V_F), convexity with the shift
  H5  RC7: W1', NV(W) and e_R on a grid; the "+ 2" in e_R is the smallest that works
  H6  recovery under birth binding with real SHAKE256 at full chain length: programs built from public fields and from
      released chain values, the round-10 scenario replayed, and label-only derivation as control
  H7  the round-10 reviewer's small counterexamples, recomputed exactly
"""
import hashlib
import itertools
from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr

getcontext().prec = 90
TWO = D(2)
LN2 = TWO.ln()
RES = []


def p2(x):
    return TWO ** D(x)


def lg(x):
    x = D(x)
    return float(x.ln() / LN2) if x > 0 else float("-inf")


def check(label, ok):
    RES.append(bool(ok))
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")


# ------------------------------------------------------------------------------------------------ bounds
n = 320
b = 320
m = 2
L = 1023
K = 3072
N_e = 144 * 6553
N_PV = 44
N_BETA = p2(20) * N_PV
N_X = p2(40)
BUD = {"I": dict(NA=p2(32), NT=p2(36), NI=p2(40), NW=p2(32)),
       "II": dict(NA=p2(40), NT=p2(44), NI=p2(44), NW=p2(40))}


def theorem_1qp(bud, mode="printed"):
    """Theorem 1-Q' (one chain) from PROOF-E2-QROM.md section 0.
    mode: printed | recount (Lemma BB as written) | alltrees (re-count + every potential pair's leaf and root as tree
    targets) | scanQ (re-count; the scan's 2 N_A N_beta tree evaluations counted as honest calls in the S' terms)."""
    c = BUD[bud]
    NA, NT, NI = c["NA"], c["NT"], c["NI"]
    if mode == "printed":
        eS = max(64 * m * L * p2(-n), NA * p2(-n))
        J = NA * p2(24) * L + NA * K
        chain_t, tree_t, spoof = D(m), NT, D(0)
    else:
        eS = max(64 * m * L * N_PV * p2(-n), NA * p2(-n), m * N_BETA * p2(-n), N_BETA * p2(-n))
        J = NA * N_BETA * (L + K)
        chain_t, tree_t, spoof = m * N_BETA, NT, N_X * NA * N_BETA * p2(-n)
        if mode == "alltrees":
            tree_t = NT + 2 * NA * N_BETA
    extra = 2 * NA * N_BETA if mode == "scanQ" else D(0)

    def B(Q):
        Q = D(Q)
        Qs = Q + extra
        eG = (Q * eS + 8 * (Qs + 1) ** 2 * (chain_t * p2(-n) + 64 * N_e * p2(-320) + tree_t * p2(-b))
              + 632 * (Qs + NI + 1) ** 3 * p2(-512) + NT ** 2 * p2(-(b + 1)) + spoof)
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))
    return B, eS


def spoof(bud):
    NA = BUD[bud]["NA"]
    eS = theorem_1qp(bud, "recount")[1]
    return lambda Q: ((N_X * NA * N_BETA * p2(-320)).sqrt() + 2 * D(Q) * eS.sqrt()) ** 2


def theorem_f(bud, V=0):
    NT = BUD[bud]["NT"]
    bm = 4987 * NT * p2(-320)

    def F(Q):
        Q = D(Q) + V
        return ((8 * (Q + 1) ** 2 * p2(-320) + bm).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return F


def compose(Bin, bud, F=None, outside=None):
    c = BUD[bud]
    NW, NT = c["NW"], c["NT"]
    es = NW * (p2(-320) + p2(-320))
    de = NW ** 2 * (p2(-321) + p2(-321))
    dR = NT ** 2 * p2(-257)

    def B(Q):
        inner = Bin(Q) + dR + (F(Q) if F else D(0)) + (outside(Q) if outside else D(0))
        return (inner.sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def cross(B):
    lo, hi = 0.0, 300.0
    for _ in range(70):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if B(p2(mid)) >= 1 else (mid, hi)
    return lo


def per_query(B, step=0.25):
    ts = [i * step for i in range(int(128 / step) + 1)]
    ys = [lg(B(p2(t))) - t for t in ts]
    return max(ys), ys[0], ys[-1]


def h1():
    print("H1  Theorem 1-Q' (AC, one chain, D40), Lemma BB re-count, composition (Lemma W v1, s = k_in = 320, delta_R)")
    ok = True
    want = {("I", "printed"): -24.529242, ("II", "printed"): -16.530315,
            ("I", "recount"): -24.527598, ("II", "recount"): -16.530308}
    wantc = {("I", "printed"): -23.973593, ("II", "printed"): -15.974477,
             ("I", "recount"): -23.972237, ("II", "recount"): -15.974472}
    for bud in ("I", "II"):
        for mode in ("printed", "recount"):
            B = theorem_1qp(bud, mode)[0]
            Bc = compose(B, bud, F=theorem_f(bud, 1236))
            a, c = lg(B(p2(128))), lg(Bc(p2(128)))
            mx, y1, y128 = per_query(Bc)
            print(f"    budget {bud:2} {mode:8}: 1-Q' 2^{a:.6f}; composed 2^{c:.6f}; crossover composed 2^{cross(Bc):.4f}; "
                  f"max log2(B/Q) {mx:.3f}; at Q = 1 2^{lg(Bc(1)):.3f}")
            ok &= abs(a - want[(bud, mode)]) < 5e-7 and abs(c - wantc[(bud, mode)]) < 5e-7 and mx <= -128
    check("H1 the printed figures and Lemma BB's re-count reproduce to six decimals; criterion met", ok)


def h2():
    print("H2  charging the restore scan: tree evaluations of the 2 N_A N_beta potential (label, birth) pairs")
    rows = {}
    for bud in ("I", "II"):
        Fb = theorem_f(bud, 1236)
        for mode, lab in (("recount", "re-count as written (scan trees not targets)"),
                          ("alltrees", "every potential leaf and root a tree target"),
                          ("scanQ", "scan tree calls counted as honest calls in Q")):
            Bc = compose(theorem_1qp(bud, mode)[0], bud, F=Fb)
            mx = per_query(Bc)[0]
            rows[(bud, mode)] = mx
            print(f"    budget {bud:2} {lab:46}: composed 2^{lg(Bc(p2(128))):.6f} at 2^128, at Q = 1 2^{lg(Bc(1)):.3f}, "
                  f"max log2(B/Q) {mx:.3f}")
        Bo = compose(theorem_1qp(bud, "printed")[0], bud, F=Fb, outside=spoof(bud))
        print(f"    budget {bud:2} {'printed bound + Pr[Spoof] outside the root':46}: composed 2^{lg(Bo(p2(128))):.6f}, "
              f"max log2(B/Q) {per_query(Bo)[0]:.3f}")
    check("H2 counting every potential pair's tree values as targets fails the criterion at budget II",
          rows[("II", "alltrees")] > -128)
    check("H2 counting the scan's tree evaluations as honest calls (the Lemma S' way) meets it at both budgets",
          rows[("I", "scanQ")] <= -128 and rows[("II", "scanQ")] <= -128)


def h3():
    print("H3  Theorem RC: Pr[Spoof] <= (sqrt(N_X N_A N_beta 2^-320) + 2 Q sqrt(N_A 2^-320))^2")
    ok = True
    for bud, w1, w128 in (("I", -222.54, -30.0), ("II", -214.54, -22.0)):
        S = spoof(bud)
        mx = per_query(S)[0]
        print(f"    budget {bud:2}: Q = 1 2^{lg(S(1)):.3f}; Q = 2^128 2^{lg(S(p2(128))):.3f}; max log2(S/Q) {mx:.3f}")
        ok &= abs(lg(S(1)) - w1) < 0.01 and abs(lg(S(p2(128))) - w128) < 0.001 and mx <= -128
    check("H3 Spoof figures reproduce; criterion met", ok)


def h4():
    print("H4  Theorem F: checksum, terminal verification, B_F(Q + V_F)")
    lead_max, worst = 0, 0
    for C in range(0, 80 * 15 + 1):                     # C = sum (15 - d_i) over the 80 message digits
        digs = [(C >> 8) & 15, (C >> 4) & 15, C & 15]   # RFC 8391 order: most significant first
        lead_max = max(lead_max, digs[0])
        worst = max(worst, C + sum(15 - x for x in digs))
    vf = worst + 1 + 1 + 2 + 1 + 1
    print(f"    checksum <= {80 * 15} = {hex(80 * 15)}; leading digit <= {lead_max}; chain 80 walks >= {15 - lead_max}; "
          f"worst chain steps {worst}; V_F = {vf} (+1 = {vf + 1} if the verifier's intent hash I = SH(SE2/intent, T) "
          f"is counted)")
    ok = lead_max == 4 and worst == 1230 and vf == 1236
    for bud, w1 in (("I", -185.0), ("II", -169.0)):
        for V in (1236, 1237):
            F = theorem_f(bud, V)
            ys = [lg(F(p2(t / 8))) - t / 8 for t in range(0, 1025)]
            conv = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
            print(f"    budget {bud:2} V {V}: 2^{lg(F(p2(128))):.9f} at 2^128, Q = 1 2^{lg(F(1)):.3f}, "
                  f"max log2(B_F/Q) {max(ys):.3f}, convex in log Q on the grid {conv}")
            ok &= abs(lg(F(p2(128))) + 59.456893394) < 1e-8 and abs(max(ys) - w1) < 0.01 and conv
    check("H4 leading checksum digit <= 4, worst 1,230 steps, V_F = 1,236, B_F(Q + V_F) as printed, criterion met", ok)


def h5():
    print("H5  RC7: W1' (record for epoch e only once the view reaches epoch e - 1), NV(W), e_R = floor((h_R+W)/P) + 2")
    bad, cases, bad1 = 0, 0, 0
    for P, M in ((6, 3), (12, 6), (36, 20), (144, 100)):
        for W in (0, 1, 5, P - 1, P, 2 * P + 3):
            for hR in range(0, 4 * P + 1):
                for tip in range(0, hR + W + 1):
                    cases += 1
                    rec = tip // P + 1                     # largest epoch W1' allows
                    rel = max([e for e in range(0, rec + 1) if tip >= (e + 1) * P + M - 1], default=-1)
                    eR = (hR + W) // P + 2
                    bad += not (eR > rec and eR > rel)
                    bad1 += not (eR - 1 > rec and eR - 1 > rel)
    print(f"    {cases:,} cases: violations with + 2: {bad}; with + 1 instead: {bad1}")
    check("H5 e_R exceeds every pre-restore record and release epoch under W1' and NV(W); + 1 would not", bad == 0 and bad1 > 0)


# ------------------------------------------------------------------------------------------------ SHAKE256 model
def SH(d, msg, k):
    d = d.encode()
    return hashlib.shake_256(bytes([len(d)]) + d + msg).digest(k)


def le(x, k):
    return x.to_bytes(k, "little")


def leaf40(v, s):
    return SH("SE2D/leaf", bytes([v, len(s)]) + s, 40)


def branch40(x, y):
    return SH("SE2D/branch", min(x, y) + max(x, y), 40)


P_OF, M_OF = [6, 12, 36, 144], [3, 6, 20, 50, 100]
PCODES = [pc for pc in range(64) if (pc >> 3) <= 4 and M_OF[pc >> 3] <= P_OF[pc & 3] - 3]
ROOT = SH("check7b/test-root", b"", 40)                  # a fixed test root, no secret


def der(dom, label):
    return SH(dom, b"\x01" + bytes(16) + ROOT + label, 40)


def lam(pc):
    return 4 if (pc >> 2) & 1 else 1


class Addr:
    def __init__(self, label, e0, pc, B, bound):
        self.e0, self.pc, self.B = e0, pc, B
        self.sigma = B[:16]
        lab = label + (le(e0, 3) + bytes([pc, 1]) if bound else b"")
        t = der("QW1/e2addr", lab)
        self.N = 1023 if lam(pc) == 1 else 4 * 255
        g = [None] * (self.N + 1)
        g[self.N] = SH("SE2/gtop", t + self.sigma, 40)
        for q in range(self.N, 0, -1):
            g[q - 1] = SH("SE2/g", g[q] + self.sigma + q.to_bytes(4, "big"), 40)
        self.g = g
        self.prog = prog(g[0], e0, pc, B)


def prog(G, e0, pc, B, v=0xC6, F=None):
    s = (F or b"") + G + le(e0, 3) + bytes([pc])
    return branch40(leaf40(v, s), B)


def scan(labels, chain, births, bound):
    table = {}
    for lab, B in labels:
        for e0, pc in births:
            table.setdefault(Addr(lab, e0, pc, B, bound).prog, []).append((lab, e0, pc))
    out = {}
    for X in chain:
        hits = table.get(X, [])
        if len(hits) == 1:
            out.setdefault(hits[0][0], set()).add(hits[0][1:])
    return out


def h6():
    print("H6  recovery with real SHAKE256 at full chain length (1,023 steps, single chain, D40)")
    lab1 = le(0, 4) + b"\x00" + le(7, 4)
    lab2 = le(0, 4) + b"\x00" + le(8, 4)
    B1 = leaf40(0xC8, der("QW1/fbpub", lab1 + le(0, 4))[:32] + SH("check7b/rfb", lab1, 40))
    B2 = leaf40(0xC8, der("QW1/fbpub", lab2 + le(0, 4))[:32] + SH("check7b/rfb", lab2, 40))
    pc = PCODES[0]
    same_lam = [p for p in PCODES if p != pc and lam(p) == 1]
    births = [(e0, p) for e0 in range(86, 106) for p in PCODES]
    res = {}
    for bound in (False, True):
        A = Addr(lab1, 100, pc, B1, bound)
        # the owner spent a coin of A in epoch 101 before the loss: g_2 released, so g_2, g_1, g_0 = G are public
        pub = [A.g[2], A.g[1], A.g[0]]
        att = {}
        att["A' (G, e_0 90)"] = prog(A.g[0], 90, pc, B1)
        for p in same_lam[:3]:
            att[f"G, e_0 100, pcode {p}"] = prog(A.g[0], 100, p, B1)
        att["G, e_0 100, two-chain shape (F := G)"] = prog(A.g[0], 100, pc, B1, F=A.g[0])
        att["shifted anchor g_1, e_0 101"] = prog(pub[1], 101, pc, B1)
        att["shifted anchor g_2, e_0 102"] = prog(pub[0], 102, pc, B1)
        att["G under label 2's subtree"] = prog(A.g[0], 100, pc, B2)
        att["G, leaf version 0xC4"] = prog(A.g[0], 100, pc, B1, v=0xC4)
        got = scan([(lab1, B1), (lab2, B2)], set(att.values()), births, bound)
        hit = sorted(k for k, X in att.items() if any(X == Addr(lab1, e0, p, B1, bound).prog
                                                     for (e0, p) in got.get(lab1, set())))
        got2 = scan([(lab1, B1), (lab2, B2)], set(att.values()) | {A.prog}, births, bound)
        res[bound] = (got, got2, hit)
        if not bound:
            print("    (bindings printed as {label idx: [(e_0, pcode)]})")
        print(f"    {'birth-bound' if bound else 'label-only '}: {len(att)} attacker programs, {len(births)} births x 2 "
              f"labels scanned; bound {dict((int.from_bytes(k[5:9], 'little'), sorted(v)) for k, v in got.items())}; recognised: {hit}; "
              f"with A funded too: {dict((int.from_bytes(k[5:9], 'little'), sorted(v)) for k, v in got2.items())}")
    # the round-10 scenario under birth binding: the restored wallet binds nothing while only A' is on chain, so it
    # releases nothing; the attacker's best g_3 for A from public data (A' is its own program) is unavailable
    A = Addr(lab1, 100, pc, B1, True)
    own90 = Addr(lab1, 90, pc, B1, True)
    print(f"    round-10 replay, birth-bound: restored scan with only A' on chain binds {res[True][0] or 'nothing'}; "
          f"the owner's own birth-90 chain ends in A's anchor: {own90.g[0] == A.g[0]}; "
          f"its g_12 iterated to position 3 equals A's g_3: {own90.g[3] == A.g[3]}")
    lo, bb = res[False], res[True]
    check("H6 label-only derivation recognises the e_0 and pcode variants built from public G (the round-10 attack class)",
          len(lo[2]) >= 2)
    check("H6 under RC0 no program built from public fields or released chain values is recognised, and the genuine A is "
          "bound to its issued birth only", bb[0] == {} and bb[1] == {lab1: {(100, pc)}} and own90.g[3] != A.g[3])


def h7():
    print("H7  round-10 counterexamples, exact")
    N = 16
    # F-L policy: keep the first of two candidates whose c_0 has first bit 0, else the second; query 0
    hit = Fr(0)
    for c1 in range(N):
        for c2 in range(N):
            kept = c1 if c1 < N // 2 else c2
            hit += Fr(1 if kept == 0 else 0, N * N)
    # max form toy: one wallet, 16 inputs, root space 8, input revealed with probability 1/16
    guess = Fr(1, 16) + Fr(15, 16) * Fr(1, 16)
    adapt = Fr(1, 16) + Fr(15, 16) * Fr(1, 8)
    # v2 counterexample: N_W = 2^32, disclosure 2^-321, two calls
    real = lg(p2(32) * p2(-321))
    w_old = lg((p2(-160) + 2 * 2 * (2 * p2(-320)).sqrt()) ** 2)     # Pr_ideal = 2^-320 inside, withdrawn eps = 2^-319
    w_new = lg((p2(-160) + 2 * 2 * (p2(32) * p2(-320) + p2(-320)).sqrt()) ** 2)
    print(f"    F-L policy hit {hit} (3/(2N) = {Fr(3, 2 * N)}); max-form toy: guess {guess}, adaptive {adapt} vs 1/8, sum "
          f"{guess + Fr(1, 8)}; v2: real 2^{real:.2f}, withdrawn form 2^{w_old:.2f}, restated 2^{w_new:.2f}")
    check("H7 3/(2N), 23/128 > 1/8 <= sum form, and real 2^-289 between the withdrawn and the restated v2",
          hit == Fr(3, 2 * N) and adapt == Fr(23, 128) and guess + Fr(1, 8) >= adapt and w_old < real < w_new)


if __name__ == "__main__":
    h1()
    h2()
    h3()
    h4()
    h5()
    h6()
    h7()
    print(f"\n{sum(RES)} of {len(RES)} checks pass")
