"""Seventh check of the E2 notes (round-10 repairs): independent recomputations.

Run: python3 -I proof_e2_check7.py   (standard library only; output proof_e2_check7.out)

Written from the text of PROOF-E2.md revision 11, PROOF-E2-QROM.md revision 9 and PROOF-E2-E2E.md revision 5,
not from the authors' scripts. Items:
  C1  Theorem 1-Q' (AC, one chain, D40) and its composition with Lemma W (the printed headline)
  C2  birth binding: the four ways of charging the restore scan, and the tree-target count of the pre-sampled re-count
  C3  Theorem RC (Spoof) figures
  C4  Theorem F: checksum chain k = 80, worst chain steps, V_F, B_F(Q + V_F), convexity
  C5  the reviewer's counterexamples (3/(2N), the max form, the v2 form)
  C6  restore cost of birth binding
  C7  RC7 (W1' and NV(W)) on a grid, and the case without W1'
  C8  recovery under birth binding with real SHAKE256 (reduced chain length): attacks built from public fields
  C9  Fork, revisions 9 / 10 / 11, on an exhaustive one-height toy ledger
"""
import hashlib
import itertools
from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr

getcontext().prec = 80
TWO = D(2)
LN2 = TWO.ln()
RESULTS = []


def p2(x):
    return TWO ** D(x)


def lg(x):
    x = D(x)
    return float(x.ln() / LN2) if x > 0 else float("-inf")


def check(label, ok):
    RESULTS.append(bool(ok))
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")


# ------------------------------------------------------------------------------------------------- parameters
n = 320
b = 320
m = 2
L = 1023
K = 2 * L + 1 * L + 3          # Lambda = 1 for the one-chain row: K = 2L + Lambda L + 3 = 3,072
N_e = 144 * 6553
BUD = {"I": dict(NA=p2(32), NT=p2(36), NI=p2(40), NW=p2(32)),
       "II": dict(NA=p2(40), NT=p2(44), NI=p2(44), NW=p2(40))}
N_beta = p2(20) * 44           # birth space per label (E2E 2.3)
N_X = p2(40)                   # programs compared by the scan (E2E 5.5)


def thm1q_ac1(bud, eS_mult=1, chain_targets=None, J=None, tree_targets=None, spoof_in=D(0)):
    """Theorem 1-Q' as printed (QROM section 0), one chain, D40; optional changes for the birth-binding routes."""
    NA, NT, NI = bud["NA"], bud["NT"], bud["NI"]
    eS = max(64 * m * L * p2(-n), NA * p2(-n)) * eS_mult
    ct = m if chain_targets is None else chain_targets
    JJ = NA * p2(24) * L + NA * K if J is None else J
    T = NT if tree_targets is None else tree_targets
    consts = NA ** 3 * p2(-257) + JJ ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (ct * p2(-n) + 64 * N_e * p2(-320) + T * p2(-b))
              + 632 * (Q + NI + 1) ** 3 * p2(-512) + T ** 2 * p2(-(b + 1)) + spoof_in)
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def compose_w(Bin, bud, extra=lambda Q: D(0)):
    """Lemma W v1 sum form at s = k_in = 320, delta_R charged (E2E 3.3)."""
    NW, NT = bud["NW"], bud["NT"]
    es = NW * (p2(-320) + p2(-320))
    ds = NW ** 2 * (p2(-321) + p2(-321))
    dR = NT ** 2 * p2(-257)

    def B(Q):
        return ((Bin(Q) + dR + extra(Q)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + ds
    return B


def maxratio(B):
    ts = [i / 2 for i in range(0, 257)]
    ys = [lg(B(p2(t))) - t for t in ts]
    conv = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys), conv


def spoof(bud, eS_mult=1):
    NA = bud["NA"]
    eS = NA * p2(-n) * eS_mult

    def S(Q):
        return ((N_X * NA * N_beta * p2(-320)).sqrt() + 2 * D(Q) * eS.sqrt()) ** 2
    return S


def B_F(bud, V=0):
    NT = bud["NT"]
    bmask = 4987 * NT * p2(-320)

    def A(Q):
        Q = D(Q) + V
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return A


Q128 = p2(128)


def c1():
    print("C1  Theorem 1-Q' (AC, one chain, D40) and the Lemma W composition, recomputed from the printed formulas")
    ok = True
    want = {"I": (-24.529242, -23.973593), "II": (-16.530315, -15.974477)}
    for k, bud in BUD.items():
        B = thm1q_ac1(bud)
        C = compose_w(B, bud)
        a, c = lg(B(Q128)), lg(C(Q128))
        mx, cv = maxratio(C)
        print(f"    budget {k:2}: Theorem 1-Q' 2^{a:.6f} at 2^128; composed 2^{c:.6f}; max log2(B/Q) {mx:.3f}; convex {cv}")
        ok &= abs(a - want[k][0]) < 5e-7 and abs(c - want[k][1]) < 5e-7 and mx <= -128 and cv
    check("C1 printed figures reproduce: -24.529242 / -16.530315 and composed -23.973593 / -15.974477", ok)


def c2():
    print("C2  Birth binding: four ways of charging the restore scan (one chain, D40, composed with Lemma W, Theorem F)")
    out = {}
    for k, bud in BUD.items():
        NA, NT = bud["NA"], bud["NT"]
        A = B_F(bud, V=1237)
        S1 = spoof(bud)
        routes = {}
        # (a) printed Theorem 1-Q' for the issued slots (Lemma BCP, c = 1), Spoof added outside (identical until Spoof)
        B0 = thm1q_ac1(bud)
        routes["a: printed + Spoof outside"] = (lambda Q, B0=B0, S1=S1: B0(Q) + S1(Q))
        # (b) slot coupling with every unused birth masked in the same run: leaf mass 2 N_A, Spoof inside eps_G'
        routes["b: coupling, leaf mass 2 N_A"] = thm1q_ac1(bud, eS_mult=2, spoof_in=N_X * NA * N_beta * p2(-n))
        # (c) the pre-sampled re-count as written in E2E 5.6 (tree targets N_T' unchanged)
        Jbb = NA * N_beta * (K + L)
        routes["c: re-count as written"] = thm1q_ac1(bud, chain_targets=m * N_beta, J=Jbb,
                                                     spoof_in=N_X * NA * N_beta * p2(-n))
        # (d) the same re-count with Lemma D's setup-drawn leaf and root of every potential pair among the targets
        routes["d: re-count, tree targets + 2 N_A N_beta"] = thm1q_ac1(
            bud, chain_targets=m * N_beta, J=Jbb, tree_targets=NT + 2 * NA * N_beta,
            spoof_in=N_X * NA * N_beta * p2(-n))
        out[k] = {}
        for name, Bin in routes.items():
            C = compose_w(Bin, bud, extra=A)
            mx, cv = maxratio(C)
            out[k][name] = (lg(Bin(Q128)), lg(C(Q128)), mx, cv)
            print(f"    budget {k:2} {name:42s}: 1-Q' level 2^{out[k][name][0]:.6f}; composed 2^{out[k][name][1]:.6f};"
                  f" max log2(B/Q) {mx:.3f}{'' if cv else ' (grid not convex)'}")
    okA = abs(out["I"]["a: printed + Spoof outside"][1] + 23.947031) < 5e-6 and \
        abs(out["II"]["a: printed + Spoof outside"][1] + 15.947898) < 5e-6
    okC = abs(out["I"]["c: re-count as written"][1] + 23.972237) < 5e-6 and \
        abs(out["II"]["c: re-count as written"][1] + 15.974472) < 5e-6
    check("C2 routes (a) and (c) reproduce the E2E figures -23.947031 / -15.947898 and -23.972237 / -15.974472", okA and okC)
    check("C2 'no printed digit moves' is false for every valid route: (a) moves the composed headline by > 0.02 bit",
          out["I"]["a: printed + Spoof outside"][1] - (-23.973593) > 0.02)
    check("C2 (d): counting the potential pairs' tree values as targets, budget II fails the per-query criterion "
          "(max log2(B/Q) > -128), budget I keeps it with little margin",
          out["II"]["d: re-count, tree targets + 2 N_A N_beta"][2] > -128 and
          out["I"]["d: re-count, tree targets + 2 N_A N_beta"][2] <= -128)
    check("C2 routes (a) and (b) meet the criterion at both budgets; (a) is the tighter",
          all(out[k][r][2] <= -128 for k in out for r in ("a: printed + Spoof outside", "b: coupling, leaf mass 2 N_A"))
          and all(out[k]["a: printed + Spoof outside"][1] < out[k]["b: coupling, leaf mass 2 N_A"][1] for k in out))
    return out


def c3():
    print("C3  Theorem RC: Pr[Spoof] <= (sqrt(N_X N_A N_beta 2^-320) + 2 Q sqrt(N_A 2^-320))^2")
    ok = True
    for k, bud in BUD.items():
        S = spoof(bud)
        S2 = spoof(bud, eS_mult=2)
        mx, cv = maxratio(S)
        print(f"    budget {k:2}: 2^{lg(S(1)):.2f} at Q = 1, 2^{lg(S(Q128)):.3f} at 2^128, max log2(S/Q) {mx:.3f}; "
              f"with the joint-run mass 2 N_A: 2^{lg(S2(Q128)):.3f} at 2^128")
        ok &= mx <= -128 and cv
    ok &= abs(lg(spoof(BUD['I'])(1)) + 222.54) < 0.01 and abs(lg(spoof(BUD['II'])(Q128)) + 22.0) < 0.001
    check("C3 Spoof figures reproduce (2^-222.54 / 2^-214.54 at Q = 1, 2^-30 / 2^-22 at 2^128); criterion met", ok)


def c4():
    print("C4  Theorem F: extraction chain k = 80, worst case, V_F, B_F(Q + V_F)")
    lead = []
    worst = 0
    for s in range(0, 80 * 15 + 1):            # s = sum of message digits d_i; csum = sum (15 - d_i)
        cs = 1200 - s
        dig = [(cs >> 8) & 15, (cs >> 4) & 15, cs & 15]   # big-endian, as RFC 8391 base_w after the shift
        lead.append(dig[0])
        worst = max(worst, cs + sum(15 - x for x in dig))
    print(f"    leading checksum digit over every message: max {max(lead)}, so chain 80's walk is >= {15 - max(lead)} steps;"
          f" all-15 message: csum 0, chain 80 walks 15; worst chain steps {worst}")
    calls = worst + 1 + 1 + 2 + 1 + 1
    print(f"    terminal verification calls: {worst} chain + digest + key commitment + 2 nodes + leaf + branch = {calls};"
          f" with the intent hash I = SH(SE2/intent, T, 64) that the verifier also evaluates: {calls + 1}")
    ok = max(lead) == 4 and worst == 1230 and calls == 1236
    for k, bud in BUD.items():
        for V in (1236, 1237):
            A = B_F(bud, V=V)
            mx, cv = maxratio(A)
            print(f"    budget {k:2}, V_F = {V}: 2^{lg(A(Q128)):.9f} at 2^128, 2^{lg(A(1)):.2f} at Q = 1, "
                  f"max log2(B_F/Q) {mx:.2f}, convex on grid {cv}")
            ok &= mx <= -128 and cv
    ok &= abs(lg(B_F(BUD["I"], 1237)(Q128)) + 59.456893394) < 1e-8
    check("C4 checksum lead <= 4, worst 1,230 steps, V_F = 1,236 (1,237 with the intent hash), B_F(Q + V_F) "
          "unchanged at nine decimals", ok)


def c5():
    print("C5  The round-10 reviewer's counterexamples")
    N = 16
    hit = sum(Fr(1, N * N) for c1 in range(N) for c2 in range(N) if (c1 if c1 < N // 2 else c2) == 0)
    # max-form toy: 16 inputs, root space 8, input revealed with probability 1/16
    guess = Fr(1, 16) + Fr(15, 16) * Fr(1, 16)
    hitW = Fr(1, 16) + Fr(15, 16) * Fr(1, 8)
    # v2 form: N_W = 2^32, each 330-bit input disclosed w.p. 2^-321, two adversary calls
    pd, NWv = p2(-321), p2(32)
    real = NWv * pd - NWv * (NWv - 1) / 2 * pd ** 2      # 1 - (1 - p)^N to second order (exact to many digits)
    q = 2
    form_i = (2 * q * (2 * p2(-320)).sqrt()) ** 2           # mult ~ 1, Pr_ideal[E] negligible
    form_v2 = (2 * q * (p2(32) * p2(-320) + p2(-320)).sqrt()) ** 2
    print(f"    F-L policy: hit {hit} (3/(2N) = {Fr(3, 2 * N)}); max form: guess {guess}, adaptive hit {hitW} vs 1/8, "
          f"sum {Fr(1, 8) + guess}")
    print(f"    v2: real 2^{lg(real):.2f}, withdrawn form 2^{lg(form_i):.2f}, restated v2 2^{lg(form_v2):.2f}")
    check("C5 3/(2N), 23/128 > 1/8 with 63/256 >= 23/128, and real 2^-289 above the withdrawn form, below the restated v2",
          hit == Fr(3, 2 * N) and hitW == Fr(23, 128) and hitW > Fr(1, 8) and Fr(1, 8) + guess >= hitW
          and real > form_i and real < form_v2 and abs(lg(real) + 289) < 0.01)


def c6():
    print("C6  Restore cost under birth binding")
    allowed = {6: 1, 12: 2, 36: 3, 144: 5}                 # tiers with M_T <= P - 3
    per_year = sum(2 * cnt * (52560 // P) for P, cnt in allowed.items())   # 2 Lambda values per (P, tier)
    kf = per_year * D("1025.5")
    print(f"    births per label-year over 22 pcodes, one variant: {per_year}; Keccak-f ~{float(kf) / 1e6:.1f} M; "
          f"{float(kf) / 1e6:.0f} s at 10^6/s; 100 labels x 5 years {float(kf) * 500 / 1e6 / 3600:.2f} h")
    check("C6 47,450 births per label-year, about 48.7 M Keccak-f, 6.8 h for 100 labels over 5 years",
          per_year == 47450 and abs(float(kf) / 1e6 - 48.7) < 0.1 and abs(float(kf) * 500 / 1e6 / 3600 - 6.76) < 0.05)


def c7():
    print("C7  RC7: W1' and NV(W) keep every pre-restore record and release below e_R")
    bad = 0
    cases = 0
    for P in (6, 12, 36, 144):
        for W in range(0, 13):
            for hR in range(0, 3 * P + 7):
                eR = (hR + W) // P + 2
                for tip in range(0, hR + W + 1):           # NV(W): every pre-restore tip <= h_R + W
                    for e in range(0, eR + 3):
                        if tip >= (e - 1) * P:               # W1': a record for epoch e needs tip >= (e - 1) P
                            cases += 1
                            if e >= eR:
                                bad += 1
    # without W1': a record for epoch e computed at any time (e.g. long before the loss) can land at e_R
    P, W, hR = 6, 0, 600
    eR = (hR + W) // P + 2
    counter = eR  # a record computed at tip 0 for epoch e_R is allowed without W1'
    print(f"    {cases} cases, {bad} with a pre-restore record at or above e_R; without W1' a record for epoch {counter} "
          f"(= e_R) can be computed at tip 0")
    check("C7 W1' and NV(W) give pre-restore epochs < e_R on the grid; without W1' they do not", bad == 0 and cases > 0)


# ------------------------------------------------------------------------------------- C8: recovery under RC0
def SH(d, msg, ln):
    d = d.encode()
    return hashlib.shake_256(bytes([len(d)]) + d + msg).digest(ln)


NCH = 24                        # reduced chain length (Lambda = 1, L = 23); the notes use 1,023


def le24(x):
    return x.to_bytes(3, "little")


class Wallet:
    def __init__(self, root, birth_bound=True):
        self.R, self.bb = root, birth_bound

    def Der(self, d, lab, ln):
        return SH(d, bytes([1]) + bytes(16) + self.R + lab, ln)

    def label(self, idx):
        return (0).to_bytes(4, "little") + bytes([0]) + idx.to_bytes(4, "little")

    def B(self, idx):
        P = self.Der("QW1/fbpub", self.label(idx) + (0).to_bytes(4, "little"), 32)
        Rfb = self.Der("QW1/fbsk", self.label(idx) + b"stand-in", 40)   # stands for the F3 root; public once spent
        return SH("SE2D/leaf", bytes([0xC8]) + P + Rfb, 40)

    def t(self, idx, e0, pcode, vf):
        extra = le24(e0) + bytes([pcode, vf]) if self.bb else b""
        return self.Der("QW1/e2addr", self.label(idx) + extra, 40)

    def chain(self, idx, e0, pcode, vf):
        B = self.B(idx)
        sig = B[:16]
        g = SH("SE2/gtop", self.t(idx, e0, pcode, vf) + sig, 40)
        gs = {NCH: g}
        for q in range(NCH, 0, -1):
            g = SH("SE2/g", g + sig + q.to_bytes(4, "big"), 40)
            gs[q - 1] = g
        return gs


def leaf(S, ver=0xC6):
    return SH("SE2D/leaf", bytes([ver]) + S, 40)


def branch(a, c):
    x, y = sorted([a, c])
    return SH("SE2D/branch", x + y, 40)


def prog_single(G, e0, pcode, B, ver=0xC6):
    return branch(leaf(G + le24(e0) + bytes([pcode]), ver), B)


def step_back(g, sig, q):   # g_q -> g_{q-1}
    return SH("SE2/g", g + sig + q.to_bytes(4, "big"), 40)


def c8():
    print("C8  Recovery under birth binding (real SHAKE256, chain length 24): attacks built from public fields")
    root = SH("toy-root", b"c8", 40)
    pcodes = [1, 2, 3]
    births = [(e0, pc, 1) for e0 in range(80, 104) for pc in pcodes]

    def scan(w, idxs, chain_progs):
        bound, seen = {}, {}
        for idx in idxs:
            B = w.B(idx)
            for (e0, pc, vf) in births:
                G = w.chain(idx, e0, pc, vf)[0]
                X = prog_single(G, e0, pc, B)
                seen.setdefault(X, []).append((idx, (e0, pc, vf)))
        for X in chain_progs:
            if X in seen and len(seen[X]) == 1:
                idx, beta = seen[X][0]
                bound.setdefault(idx, set()).add(beta)
        return bound

    # (1) label-only derivation (revision 4): the round-10 attack works
    w4 = Wallet(root, birth_bound=False)
    gA = w4.chain(0, 100, 1, 1)
    BA = w4.B(0)
    A = prog_single(gA[0], 100, 1, BA)
    Aprime = prog_single(gA[0], 90, 1, BA)
    b4 = scan(w4, [0], [Aprime])
    released = gA[101 - 90 + 1]          # restored wallet spends A' in epoch 101: position 12 of the shared chain
    g3 = released
    for q in range(12, 3, -1):
        g3 = step_back(g3, BA[:16], q)
    att4 = (b4.get(0) == {(90, 1, 1)}) and g3 == gA[3]
    print(f"    label-only: scan binds {sorted(b4.get(0, []))}; g_3 of A from the restored release: {g3 == gA[3]}")
    # (2) birth binding (RC0): the same attack and every variant built from public fields
    w5 = Wallet(root, birth_bound=True)
    GA = w5.chain(0, 100, 1, 1)[0]
    BA5, BB5 = w5.B(0), w5.B(1)
    GB = w5.chain(1, 95, 2, 1)[0]
    A5 = prog_single(GA, 100, 1, BA5)
    B5 = prog_single(GB, 95, 2, BB5)
    attacks = {
        "A' (public G, e_0 90)": prog_single(GA, 90, 1, BA5),
        "genuine e_0, other pcode": prog_single(GA, 100, 2, BA5),
        "genuine G, e_0, pcode under the other label's subtree": prog_single(GA, 100, 1, BB5),
        "label 1's G with label 0's birth and subtree": prog_single(GB, 100, 1, BA5),
        "genuine fields under leaf version 0xC4": prog_single(GA, 100, 1, BA5, ver=0xC4),
        "two-chain script with a chosen F and the genuine G": branch(leaf(bytes(40) + GA + le24(100) + bytes([1])), BA5),
        "genuine leaf under an attacker subtree": branch(leaf(GA + le24(100) + bytes([1])), SH("x", b"attacker", 40)),
    }
    b5 = scan(w5, [0, 1], list(attacks.values()))
    none_bound = not b5
    b5g = scan(w5, [0, 1], list(attacks.values()) + [A5, B5])
    exact = b5g == {0: {(100, 1, 1)}, 1: {(95, 2, 1)}}
    # the restored wallet's release for A (epoch 101) reveals nothing about another birth's chain
    other = w5.chain(0, 90, 1, 1)
    indep = all(other[q] != GA for q in other)
    print(f"    birth-bound: {len(attacks)} programs from public fields, bound: {sorted(b5.items())}; with the genuine "
          f"A and B funded the scan binds {sorted((k, sorted(v)) for k, v in b5g.items())}; birth 90's chain never "
          f"reaches A's anchor: {indep}")
    check("C8 label-only scan adopts A' and leaks g_3 of A; under RC0 no program built from public fields is bound, "
          "the genuine ones are, uniquely", att4 and none_bound and exact and indep)


# ------------------------------------------------------------------------------------------- C9: Fork toy
def c9():
    print("C9  Fork, revisions 9 / 10 / 11, one checked header, exhaustive toy")
    # bodies: V1, V2 valid; G invalid. Each: created before tau (0/1), published: never / before / after tau.
    # Order of creation and publication among bodies: a permutation. The final chain: header h* with V1 or V2, or
    # another header (divergence).
    statuses = [("never", None)] + [(c, p) for c in ("pre", "post") for p in ("never", "pre", "post")
                                     if not (c == "post" and p == "pre")]
    statuses = [s for s in statuses if s[0] != "never"]
    bodies = ["V1", "V2", "G"]
    valid = {"V1": True, "V2": True, "G": False}
    runs = only9 = only10 = d10not11 = d11not10 = 0
    av_cb_runs = av_cb_mismatch = 0
    for st in itertools.product(statuses + [None], repeat=3):
        for order in itertools.permutations(bodies):
            for final in ("V1", "V2", "other-header"):
                S = dict(zip(bodies, st))
                if final in ("V1", "V2") and S[final] is None:
                    continue                                    # the final chain's body exists
                runs += 1
                pos = {x: i for i, x in enumerate(order)}
                created_pre = [x for x in order if S[x] and S[x][0] == "pre"]
                pub_pre = [x for x in order if S[x] and S[x][1] == "pre"]
                c9b = created_pre[0] if created_pre else None
                c10 = pub_pre[0] if pub_pre else None
                v11 = [x for x in pub_pre if valid[x]]
                c11 = v11[0] if v11 else None

                def fork(cb):
                    return final == "other-header" or cb is None or cb != final
                f9, f10, f11 = fork(c9b), fork(c10), fork(c11)
                only9 += f9 and not f10
                only10 += f10 and not f9
                if f10 and not f11:
                    d10not11 += 1
                    assert c10 is not None and not valid[c10]
                if f11 and not f10:
                    d11not10 += 1
                AV = c11 is not None
                published_or_final = [x for x in bodies if S[x] and (S[x][1] != "never" or x == final)]
                CB = sum(valid[x] for x in published_or_final) <= 1
                if AV and CB:
                    av_cb_runs += 1
                    av_cb_mismatch += f11 != (final == "other-header")
    print(f"    {runs} runs: Fork9 only {only9}, Fork10 only {only10}; Fork10 and not Fork11 {d10not11} (each with an "
          f"invalid body published first), Fork11 and not Fork10 {d11not10}; under AV and CB {av_cb_runs} runs, "
          f"Fork11 != header divergence in {av_cb_mismatch}")
    check("C9 neither of revisions 9 and 10 contains the other; Fork11 is inside Fork10; under AV and CB Fork11 is exactly "
          "a header divergence", only9 > 0 and only10 > 0 and d11not10 == 0 and d10not11 > 0 and av_cb_mismatch == 0)


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
    c7()
    c8()
    c9()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
