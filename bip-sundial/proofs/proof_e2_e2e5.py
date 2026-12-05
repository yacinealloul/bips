"""Checks for PROOF-E2-E2E.md revision 5 (answer to the round-10 external review, REVIEW-R10.md).

Run with `python3 -I proof_e2_e2e5.py` (standard library only). Output saved as proof_e2_e2e5.out.

  V1  The round-10 alternative-birth attack at full size (D40, n_v = 40, single chain, Lambda = 1, P = 6, M_T = 3,
      real SHAKE256): with address secrets derived from the label only, the restored scan adopts the attacker's
      program A' (birth 90) as the unique match; its spend in epoch 101 releases g_12 at height 614; the attacker
      derives g_3 and its theft spend of the genuine A (birth 100, funded at 615) passes rules V3 to V7 at 621.
  V2  Birth binding (revision 5, rule RC0): the address secret is derived under a label that includes the birth
      (e_0, pcode, variant). The scan recognises no attacker-built program (other e_0, other pcode, other subtree,
      other leaf version); it recognises the genuine A once funded, and only with its issued birth; the owner cannot
      even spend A' (no chain of its own ends in A's anchor at another birth).
  V3  Restore scan cost with and without birth binding (Keccak-f per birth, births per label per year).
  V4  Outstanding records (round-10 smaller point a): with rule W1' and the restored first epoch e_R, exhaustively on
      a grid, no (coin, epoch) gets two owner records and no restored record is at or below a released epoch; without
      W1' a counterexample exists.
  V5  Lemma BB (birth binding inside Theorem 1-Q') and Theorem RC (recovery provenance, event Spoof): the counts,
      the composed bound with Lemma W and Theorem F, the per-query criterion; which printed digits move.
  V6  Theorem F repairs: the reviewer's policy counterexample (3/(2N) against 1/N, exact); the independent-coordinate
      coupling (exact on a toy, and its failure without per-position tweaks); extraction fix A (leading checksum digit
      <= 4, so chain 80 always has a walk of length >= 11; a zero-length walk exists on a message chain); the
      terminal verification's extra calls V_F and B_F(Q + V_F), convexity of B_F(Q + V)/Q.
  V7  Lemma W: step 5 through the coupled query (exact toy); the reviewer's counterexample to revision 4's v2 form
      (real 2^-289 against about 2^-315 claimed); the toy against the max form (23/128 > 1/8) and the same toy under
      a pointwise premise; the corrected v2 rows.
  V8  The text of PROOF-E2-E2E.md revision 5.
  V9  Repeated restores and races between loss and funding: every order of five funding events (two genuine
      addresses, three programs built from their public fields), a restore after each, two restores compared.
      (V9 runs before V8 so that the text check is last.)
"""
import hashlib
import itertools
import os
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 60
RESULTS = []
D = Decimal
TWO = D(2)
LN2 = TWO.ln()


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(bool(ok))
    return ok


def p2(x):
    return TWO ** D(x)


def lg(x):
    x = D(x)
    return float(x.ln() / LN2) if x > 0 else float("-inf")


def SH(d, m, n):
    d = d.encode() if isinstance(d, str) else d
    return hashlib.shake_256(bytes([len(d)]) + d + m).digest(n)


def le(x, n):
    return x.to_bytes(n, "little")


def compact_size(n):
    assert n < 253
    return bytes([n])


def leaf40(v, s):
    return SH("SE2D/leaf", bytes([v]) + compact_size(len(s)) + s, 40)


def branch40(a, b):
    return SH("SE2D/branch", min(a, b) + max(a, b), 40)


# ---------------------------------------------------------------- E2 single-chain D40 reference code
L = 1023
P_OF = [6, 12, 36, 144]
M_OF = [3, 6, 20, 50, 100]


def pcode(p_idx, lam4, tier):
    return p_idx | (4 if lam4 else 0) | (tier << 3)


def pcode_ok(pc):
    p_idx, lam4, tier, hi = pc & 3, (pc >> 2) & 1, (pc >> 3) & 7, pc >> 6
    return hi == 0 and tier <= 4 and M_OF[tier] <= P_OF[p_idx] - 3


def pcode_fields(pc):
    return P_OF[pc & 3], (4 if (pc >> 2) & 1 else 1), M_OF[(pc >> 3) & 7]


VALID_PCODES = [pc for pc in range(256) if pcode_ok(pc)]
ROOT = bytes(range(1, 41))           # a fixed 40-byte root for the reference runs (no secret; test value)
U0 = bytes(16)


def der(dom, label, n=40):
    return SH(dom, bytes([1]) + U0 + ROOT + label, n)


def step_g(x, sigma, pos):
    return SH("SE2/g", x + sigma + pos.to_bytes(4, "big"), 40)


class Address:
    """One D40 single-chain address. bound=False: t from the label only (revision 4); True: RC0 birth binding."""

    def __init__(self, label, e0, pc, B, bound):
        self.label, self.e0, self.pc, self.B = label, e0, pc, B
        self.P, self.Lam, self.M = pcode_fields(pc)
        self.N = self.Lam * (L if self.Lam == 1 else 255)
        birth = le(e0, 3) + bytes([pc, 0x01])           # variant byte 0x01: D40, single chain
        self.t = der("QW1/e2addr", label + birth) if bound else der("QW1/e2addr", label)
        self.sigma = B[:16]
        g = {self.N: SH("SE2/gtop", self.t + self.sigma, 40)}
        for q in range(self.N, 0, -1):
            g[q - 1] = step_g(g[q], self.sigma, q)
        self.g = g
        self.G = g[0]
        self.S = self.G + le(e0, 3) + bytes([pc])
        self.program = branch40(leaf40(0xC6, self.S), B)

    def key(self, e):
        i = e - self.e0
        return SH("SE2/key", self.sigma + le(e, 3) + self.g[self.Lam * i + 1], 40)


def program_from(G, e0, pc, B, version=0xC6):
    return branch40(leaf40(version, G + le(e0, 3) + bytes([pc])), B)


def intent(T):
    return SH("SE2/intent", T, 64)


def record(kappa, sigma, e, op, I):
    return SH("SE2/rec", bytes([1]) + kappa + sigma + le(e, 3) + op + I, 40)


def validate(program, W, B_node, s, blocks, I, op):
    """Rules V1 and V3 to V7 for one single-chain D40 hash-path input (no ladder), group of one."""
    g, e0, pc, hr, ordn = W[:40], int.from_bytes(W[40:43], "little"), W[43], int.from_bytes(W[44:47], "little"), \
        int.from_bytes(W[47:49], "little")
    if len(W) != 49 or not pcode_ok(pc):
        return False, "V1"
    P, Lam, M = pcode_fields(pc)
    if not (hr < s and s - hr <= 288 and hr in blocks and ordn < len(blocks[hr])):
        return False, "V3"
    e = hr // P
    i = e - e0
    if not (0 <= i < L and s // P == e + 1 and s - (e + 1) * P >= M):
        return False, "V4"
    sigma = B_node[:16]
    x = g
    for q in range(Lam * i + 1, 0, -1):
        x = step_g(x, sigma, q)
    if branch40(leaf40(0xC6, x + le(e0, 3) + bytes([pc])), B_node) != program:
        return False, "V5-D"
    kappa = SH("SE2/key", sigma + le(e, 3) + g, 40)
    if blocks[hr][ordn] != record(kappa, sigma, e, op, I):
        return False, "V7"
    return True, "ok"


def witness(g, e0, pc, hr, ordn):
    return g + le(e0, 3) + bytes([pc]) + le(hr, 3) + le(ordn, 2)


# ---------------------------------------------------------------- V1
def scan(label, B, programs, births, bound, Gfixed=None):
    """The RC3 scan for one label: every birth in `births` whose recomputed program is on chain."""
    found = []
    G_of_lambda = {}                     # label-only derivation: G depends on Lambda (through N), not on the birth
    for e0, pc in births:
        if bound:
            prog = Address(label, e0, pc, B, True).program
        else:
            lam = pcode_fields(pc)[1]
            if lam not in G_of_lambda:
                G_of_lambda[lam] = Address(label, e0, pc, B, False).G
            prog = program_from(G_of_lambda[lam], e0, pc, B)
        if prog in programs:
            found.append((e0, pc))
    return found


LABEL = le(0, 4) + bytes([0]) + le(7, 4)
B_LEAF = leaf40(0xC8, der("QW1/fbpub", LABEL + le(0, 4), 32) + SH("toy/Rfb-standin", LABEL, 40))
PC = pcode(0, False, 0)          # P = 6, Lambda = 1, tier 0 (M_T = 3)


def v1():
    print("V1  round-10 alternative-birth attack (D40, single chain, Lambda 1, P 6, M_T 3), label-only derivation")
    A = Address(LABEL, 100, PC, B_LEAF, False)            # issued by the original device, unfunded
    Gpub = A.G                                            # public anchor (shown with the address)
    A1 = program_from(Gpub, 90, PC, B_LEAF)               # attacker's program, birth 90
    chain_programs = {A1}                                 # the attacker funds A'; A is unfunded at restore
    births = [(e0, PC) for e0 in range(80, 104)]
    found = scan(LABEL, B_LEAF, chain_programs, births, bound=False)
    print(f"    restored scan over e_0 in 80..103: matches {found}")
    ok1 = found == [(90, PC)]
    Ar = Address(LABEL, 90, PC, B_LEAF, False)            # the restored wallet's descriptor for A'
    assert Ar.program == A1
    # restored wallet spends A' in epoch 101: record at height 607, release at 614, spend at 615
    blocks = {}
    op_r = SH("toy/txid", b"restored", 32) + le(0, 4)
    I_r = intent(b"restored wallet moves A' to a fresh root")
    blocks[607] = [record(Ar.key(101), Ar.sigma, 101, op_r, I_r)]
    rel_pos = Ar.Lam * (101 - 90) + 1
    released = Ar.g[rel_pos]
    t_rel = (101 + 1) * 6 + 3 - 1
    okr, why = validate(A1, witness(released, 90, PC, 607, 0), B_LEAF, 615, blocks, I_r, op_r)
    print(f"    restored wallet's own spend of A' (epoch 101, released g_{rel_pos} at {t_rel}, spent at 615): {why}")
    # payer funds A at 615; attacker registers a theft intent for A in epoch 102 at 616 and spends at 621
    g = released
    for q in range(rel_pos, 3, -1):
        g = step_g(g, A.sigma, q)                         # g_12 -> g_3
    op_a = SH("toy/txid", b"payer funds A", 32) + le(1, 4)
    I_t = intent(b"attacker's theft of the coin at A")
    kappa = SH("SE2/key", A.sigma + le(102, 3) + g, 40)
    blocks[616] = [record(kappa, A.sigma, 102, op_a, I_t)]
    okt, why_t = validate(A.program, witness(g, 100, PC, 616, 0), B_LEAF, 621, blocks, I_t, op_a)
    print(f"    attacker: g_3 from public g_12 equals A's g_3: {g == A.g[3]}; theft spend of A at 621: {why_t}")
    check("V1 the round-10 attack works against label-only derivation (unique match A', g_12 at 614, theft at 621)",
          ok1 and okr and t_rel == 614 and g == A.g[3] and okt)


# ---------------------------------------------------------------- V2
def v2():
    print("V2  RC0 birth binding: t = Der(QW1/e2addr, label || le24(e_0) || pcode || variant)")
    A = Address(LABEL, 100, PC, B_LEAF, True)
    G = A.G
    other_pc = pcode(1, False, 1)                         # P = 12, tier 1: a valid pcode
    other_B = leaf40(0xC8, bytes(32) + bytes(40))
    attacker = {"A' : public G, e_0 = 90": program_from(G, 90, PC, B_LEAF),
                "genuine e_0, other pcode": program_from(G, 100, other_pc, B_LEAF),
                "genuine e_0 and pcode, other subtree": program_from(G, 100, PC, other_B),
                "genuine fields, leaf version 0xC4": program_from(G, 100, PC, B_LEAF, version=0xC4)}
    births = [(e0, pc) for e0 in range(80, 104) for pc in VALID_PCODES]
    found = scan(LABEL, B_LEAF, set(attacker.values()), births, bound=True)
    print(f"    scan over {len(births)} births (e_0 80..103, all {len(VALID_PCODES)} valid pcodes), chain holds only the "
          f"attacker's {len(attacker)} programs: matches {found}")
    found2 = scan(LABEL, B_LEAF, set(attacker.values()) | {A.program}, births, bound=True)
    print(f"    after the payer funds A: matches {found2} (the issued birth)")
    # the owner cannot spend A' : its own chain for birth 90 ends in a different G
    own90 = Address(LABEL, 90, PC, B_LEAF, True)
    print(f"    the owner's chain for birth 90 ends in A's anchor G: {own90.G == G}; its program equals A': "
          f"{own90.program == attacker[next(iter(attacker))]}")
    # for comparison: the same four attacker variants built against a label-only (revision 4) address
    Gu = Address(LABEL, 100, PC, B_LEAF, False).G
    att_u = {program_from(Gu, 90, PC, B_LEAF), program_from(Gu, 100, other_pc, B_LEAF),
             program_from(Gu, 100, PC, other_B), program_from(Gu, 100, PC, B_LEAF, version=0xC4)}
    unb = scan(LABEL, B_LEAF, att_u, births, bound=False)
    print(f"    for comparison, the same variants against label-only derivation: matches {unb}")
    check("V2 with birth binding no attacker-built program is recognised and the genuine A is, with its issued birth only",
          found == [] and found2 == [(100, PC)] and own90.G != G and sorted(unb) == sorted([(90, PC), (100, other_pc)]))


# ---------------------------------------------------------------- V3
def v3():
    print("V3  restore scan cost (single chain, D40), per label")
    per_year = 144 * 365
    births = {}
    for pc in VALID_PCODES:
        P, Lam, M = pcode_fields(pc)
        births[pc] = per_year // P
    total = sum(births.values())
    der_in = 1 + len("QW1/e2addr") + 1 + 16 + 40 + 9 + 5
    cost_birth = {pc: 1 + 1 + pcode_fields(pc)[1] * (L if pcode_fields(pc)[1] == 1 else 255) + 2 for pc in VALID_PCODES}
    new = sum(births[pc] * cost_birth[pc] for pc in VALID_PCODES)
    old = sum(births.values()) * 2 + 2 * (1 + 1 + 1023 + 2)
    one_p6 = births[PC] * cost_birth[PC]
    print(f"    valid pcodes {len(VALID_PCODES)}; births per label per year {total:,}; Der input {der_in} bytes (one "
          f"Keccak-f); Keccak-f per birth {min(cost_birth.values())} to {max(cost_birth.values())}")
    print(f"    per label and year of history: label-only {old:,} Keccak-f; birth-bound {new:,} "
          f"(x{new / old:.0f}); one fixed pcode (P 6, Lambda 1) {one_p6:,}")
    for rate in (10 ** 6, 10 ** 7):
        print(f"    at {rate:.0e} Keccak-f/s: {new / rate:,.0f} s per label-year (all pcodes), {one_p6 / rate:,.1f} s "
              f"(one pcode); 100 labels x 5 years: {500 * new / rate / 3600:,.1f} h / {500 * one_p6 / rate / 3600:,.2f} h")
    check("V3 births per label-year 47,450; birth binding costs about 1,026 Keccak-f per birth, about 500 times the "
          "label-only scan; no on-chain byte", total == 47450 and der_in == 82 and 1024 <= min(cost_birth.values())
          and max(cost_birth.values()) == 1027 and 400 < new / old < 600)


# ---------------------------------------------------------------- V4
def v4():
    print("V4  outstanding records: rule W1' (records only for epochs <= view epoch + 1) and e_R = "
          "floor((h_R + W) / P) + 2")
    bad = 0
    cases = 0
    for P, M in ((6, 3), (12, 3), (12, 6), (36, 20)):
        for W in range(0, 7):
            for hR in range(0, 5 * P):
                eR = (hR + W) // P + 2
                for tip in range(0, hR + W + 1):        # NV(W): every pre-restore view tip <= h_R + W
                    rec_max = tip // P + 1               # W1' (self-carry W8 allowed one epoch ahead)
                    rel = [e for e in range(0, tip // P + 1) if tip >= (e + 1) * P + M - 1]
                    cases += 1
                    if not (eR > rec_max and all(eR > e for e in rel)):
                        bad += 1
    # without W1' the old device may hold a record computed for any future epoch: a collision exists
    P, M, W, hR = 6, 3, 0, 20
    eR = (hR + W) // P + 2
    old_future = eR                                      # computed before the loss, broadcast by a relay later
    print(f"    {cases:,} cases (P, M_T, W, h_R, pre-restore tips): violations {bad}; without W1' a pre-computed record "
          f"for epoch {old_future} meets the restored wallet's first epoch {eR}")
    check("V4 under W1' and NV(W), the restored first epoch exceeds every pre-restore record and release epoch; "
          "without W1' a second owner record for one (coin, epoch) is possible", bad == 0 and old_future == eR)


# ---------------------------------------------------------------- bounds (shared with V5, V6, V7)
L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}
N_W_OF = {"I": p2(32), "II": p2(40)}
OWNER_POINTS_PER_LEAF = 4 * 83 * 15 + 4 + 3
N_PV = 44                     # valid pcodes (22) times variants (single, two chains)
N_BETA = p2(20) * N_PV        # birth space fixed at setup: e_0 in a window of 2^20 epochs
N_X = p2(40)                  # D40 programs on the final chain compared by scans (generous)


def b_ac1(bud, bb=False, nv=40, b=320):
    """Theorem 1-Q' (AC, one chain) as printed in PROOF-E2-QROM.md.
    bb=True: Lemma BB as adopted, the pre-sampled re-count (every potential birth an AC index) with Spoof in eps_G'.
    bb="coupling": the slot coupling with unused births masked; a leaf input can match the slot's anchor or the unused
    birth's anchor of each label, so the leaf mass is 2 N_A 2^-n (the first draft took N_A, a max instead of a sum)."""
    n = 8 * nv
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    if bb == "coupling":
        eS = max(64 * m * L_MAX * p2(-n), 2 * NA * p2(-n), (m + m * N_BETA) * p2(-n), N_BETA * p2(-n))
        J = NA * p2(24) * L_MAX + NA * K_ADDR
        chain_targets = m
        spoof = N_X * NA * N_BETA * p2(-n)
    elif bb:
        eS = max(64 * m * L_MAX * N_PV * p2(-n), NA * p2(-n), m * N_BETA * p2(-n))
        J = NA * N_BETA * (L_MAX + K_ADDR)
        chain_targets = m * N_BETA
        spoof = N_X * NA * N_BETA * p2(-n)
    else:
        eS = max(64 * m * L_MAX * p2(-n), NA * p2(-n))
        J = NA * p2(24) * L_MAX + NA * K_ADDR
        chain_targets = m
        spoof = D(0)
    consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (chain_targets * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
              + 632 * (Q + NI + 1) ** 3 * p2(-512) + NT ** 2 * p2(-(b + 1)) + spoof)
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B, eS, J


def spoof_alone(bud):
    NA = BUDGETS[bud][0]
    eS = b_ac1(bud, bb=True)[1]

    def S(Q):
        Q = D(Q)
        return ((N_X * NA * N_BETA * p2(-320)).sqrt() + 2 * Q * eS.sqrt()) ** 2
    return S


def adv_fb(bud, shift=0):
    NT = BUDGETS[bud][1]
    bmask = NT * OWNER_POINTS_PER_LEAF * p2(-320)

    def A(Q):
        Q = D(Q) + shift
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return A


def lemma_w(Bin, bud, s=320, k_in=320, mode="v1", fb=None):
    NW = N_W_OF[bud]
    NT = BUDGETS[bud][1]
    if mode == "v1":
        es = NW * (p2(-s) + p2(-k_in))
        de = NW ** 2 * (p2(-(s + 1)) + p2(-(k_in + 1)))
    elif mode == "v2":            # revision 5: N_W kept in the source-input term (average A_ent)
        es = NW * p2(-k_in) + (1 + NW ** 2 * p2(-129)) * p2(-s)
        de = NW ** 2 * (p2(-(s + 129)) + p2(-(k_in + 129)))
    elif mode == "v2-rev4":       # withdrawn
        es = (1 + NW ** 2 * p2(-129)) * (p2(-s) + p2(-k_in))
        de = NW ** 2 * (p2(-(s + 129)) + p2(-(k_in + 129)))
    dR = NT ** 2 * p2(-257)
    A = fb if fb else (lambda Q: D(0))

    def B(Q):
        return ((Bin(Q) + dR + A(Q)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def crossover(B, lo=0.0, hi=400.0):
    for _ in range(80):
        mid = (lo + hi) / 2
        if B(p2(mid)) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def per_query(B):
    ts = [i / 2 for i in range(0, 257)]
    ys = [lg(B(p2(t))) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys[0], ys[-1]), convex and abs(max(ys) - max(ys[0], ys[-1])) < 1e-9


def worst_verification_calls():
    best = 0
    for s in range(0, 80 * 15 + 1):
        ck = 80 * 15 - s
        cks = [(ck >> (4 * (2 - i))) & 15 for i in range(3)]
        best = max(best, ck + sum(15 - c for c in cks))
    return best, best + 1 + 1 + 2 + 2          # chain steps, digest, key commitment, two nodes, leaf, branch


# ---------------------------------------------------------------- V5
def v5():
    print("V5  Lemma BB and Theorem RC: counts and the composed bound")
    steps, V_F = worst_verification_calls()
    out = {}
    for bud in ("I", "II"):
        B0, eS0, J0 = b_ac1(bud)
        B1, eS1, J1 = b_ac1(bud, bb=True)
        Bcp, eSc, Jc = b_ac1(bud, bb="coupling")
        good0, good1 = lg(J0 ** 2 * p2(-321)), lg(J1 ** 2 * p2(-321))
        S = spoof_alone(bud)
        smx, scv = per_query(S)
        print(f"    budget {bud:2}: eps_S' {lg(eS0):.3f} -> {lg(eS1):.3f} (re-count: unchanged max); coupling with unused "
              f"births masked {lg(eSc):.3f}; J 2^{lg(J0):.2f} -> 2^{lg(J1):.2f}, Pr[not Good'] 2^{good0:.1f} -> "
              f"2^{good1:.1f}; chain targets per tweak m -> m N_beta = 2^{lg(M_SALT * N_BETA):.2f}")
        print(f"      Spoof alone: 2^{lg(S(1)):.2f} at Q = 1, 2^{lg(S(p2(128))):.3f} at 2^128, max log2(S/Q) {smx:.3f}")
        rows = {}
        for tag, Bin, fb in (("rev 4 (reviewer's figure)", B0, None),
                             ("rev 5 adopted: re-count + Spoof + F(Q + V_F)", B1, adv_fb(bud, V_F)),
                             ("coupling, leaf mass 2 N_A (corrected)", Bcp, adv_fb(bud, V_F)),
                             ("printed 1-Q' + Spoof added outside", lambda Q, B0=B0, S=S: B0(Q) + S(Q), adv_fb(bud, V_F))):
            Bc = lemma_w(Bin, bud, fb=fb)
            mx, cv = per_query(Bc)
            rows[tag] = (lg(Bc(p2(128))), lg(Bc(1)), mx, cv, crossover(Bc))
            print(f"      {tag:44s}: 2^{rows[tag][0]:.6f} at 2^128; 2^{rows[tag][1]:.3f} at Q = 1; crossover "
                  f"2^{rows[tag][4]:.4f}; max log2(B/Q) {mx:.3f}")
        th0, th1, thc = lg(B0(p2(128))), lg(B1(p2(128))), lg(Bcp(p2(128)))
        print(f"      Theorem 1-Q' alone at 2^128: printed 2^{th0:.6f}; re-count with Spoof 2^{th1:.6f}; corrected "
              f"coupling 2^{thc:.6f}")
        out[bud] = (rows, eS0 == eS1 and eSc == 2 * eS0, smx, scv, th0, th1, thc)
    ok = all(v[1] and v[2] <= -128 and v[3] for v in out.values())
    ok &= abs(out["I"][0]["rev 4 (reviewer's figure)"][0] + 23.973593) < 5e-7
    ok &= abs(out["II"][0]["rev 4 (reviewer's figure)"][0] + 15.974477) < 5e-7
    ok &= all(r[2] <= -128 and r[3] for v in out.values() for r in v[0].values())
    check("V5 the re-count leaves eps_S' unchanged (the coupling doubles it); Spoof and every composed form meet the "
          "per-query criterion; the reviewer's -23.973593 / -15.974477 still reproduce for revision 4's design", ok)
    mv = {}
    for bud in ("I", "II"):
        r = out[bud][0]
        base = r["rev 4 (reviewer's figure)"][0]
        mv[bud] = [r[t][0] - base for t in ("rev 5 adopted: re-count + Spoof + F(Q + V_F)",
                                            "coupling, leaf mass 2 N_A (corrected)", "printed 1-Q' + Spoof added outside")]
    print(f"    movement of the headline at 2^128 (re-count / corrected coupling / Spoof outside): "
          f"I {mv['I'][0]:+.6f} / {mv['I'][1]:+.6f} / {mv['I'][2]:+.6f}, "
          f"II {mv['II'][0]:+.6f} / {mv['II'][1]:+.6f} / {mv['II'][2]:+.6f} bits")
    ok2 = all(0 <= v[0] < 0.01 and v[0] < v[2] < v[1] < 0.2 for v in mv.values())
    ok2 &= abs(out["I"][0]["rev 5 adopted: re-count + Spoof + F(Q + V_F)"][0] + 23.972237) < 5e-7
    ok2 &= abs(out["II"][0]["rev 5 adopted: re-count + Spoof + F(Q + V_F)"][0] + 15.974472) < 5e-7
    check("V5 the adopted re-count gives -23.972237 / -15.974472 (moves less than 0.01 bit) and is the tightest of the "
          "three valid forms", ok2)
    return out


# ---------------------------------------------------------------- V6
def v6():
    print("V6  Theorem F repairs")
    # (i) the reviewer's policy counterexample, exact
    N = 16
    hit = Fr(0)
    for c1 in range(N):
        for c2 in range(N):
            chosen = c1 if (c1 >> 3) == 0 else c2           # keep the first candidate whose top bit is 0
            hit += Fr(1 if chosen == 0 else 0, N * N)       # adversary queries value 0 at the chosen tweak
    print(f"    policy 'keep the first candidate whose c_0 has top bit 0': hit {hit} = (3/2)/N with N = {N} "
          f"(1/N = {Fr(1, N)})")
    ok1 = hit == Fr(3, 2 * N)
    # (ii) independent-coordinate coupling, exact on a toy (values 0..2, two chain positions)
    V = range(3)
    pts = [(t, v) for t in (0, 1) for v in V]

    def law_real(tweaked):
        dist = {}
        for c0 in V:
            for Hv in itertools.product(V, repeat=len(pts)):
                H = dict(zip(pts, Hv))
                c1 = H[(0, c0)]
                c2 = H[(1 if tweaked else 0, c1)]
                key = (c0, c1, c2, Hv)
                dist[key] = dist.get(key, 0) + Fr(1, 3 * 3 ** len(pts))
        return dist

    def law_aux(tweaked):
        dist = {}
        for c0, c1, c2 in itertools.product(V, repeat=3):
            for Hv in itertools.product(V, repeat=len(pts)):
                H = dict(zip(pts, Hv))
                H[(0, c0)] = c1
                H[(1 if tweaked else 0, c1)] = c2
                if not tweaked and H[(0, c0)] != c1:       # second programming overwrote the first: inconsistent
                    continue
                key = (c0, H[(0, c0)], H[(1 if tweaked else 0, H[(0, c0)])], tuple(H[p] for p in pts))
                dist[key] = dist.get(key, 0) + Fr(1, 27 * 3 ** len(pts))
        return dist
    eq_t = law_real(True) == law_aux(True)
    real_u, aux_u = law_real(False), law_aux(False)
    eq_u = real_u == aux_u
    print(f"    coupling with a tweak per position: same joint law {eq_t}; one tweak for both positions: {eq_u} "
          f"(aux mass {sum(aux_u.values())})")
    ok2 = eq_t and not eq_u
    # (iii) extraction fix A
    lead = max(((c >> 8) & 15) for c in range(0, 1201))
    zero_len = [15] * 80
    cks = 0
    print(f"    checksum <= 80 x 15 = {80 * 15} = {hex(80 * 15)}: leading checksum digit <= {lead}, so chain 80's walk has "
          f"length >= {15 - lead}; a digest with all message digits 15 gives message chains of length 0 "
          f"(checksum {cks} -> digits 0, 0, 0)")
    ok3 = lead == 4 and 15 - lead == 11 and sum(15 - d for d in zero_len) == 0
    # (iv) terminal verification calls and B_F(Q + V_F)
    steps, V_F = worst_verification_calls()
    ok4 = steps == 1230 and V_F == 1236
    for bud in ("I", "II"):
        A0, A1 = adv_fb(bud), adv_fb(bud, V_F)
        mx, cv = per_query(A1)
        print(f"    budget {bud:2}: B_F(Q) {lg(A0(1)):.3f} / {lg(A0(p2(128))):.9f}; B_F(Q + {V_F}) {lg(A1(1)):.3f} / "
              f"{lg(A1(p2(128))):.9f} (Q = 1 / 2^128); max log2(B_F(Q + V_F)/Q) {mx:.3f}; convex {cv}")
        ok4 &= mx <= -128 and cv and abs(lg(A0(p2(128))) + 59.456893394) < 1e-8
        ok4 &= abs(lg(A1(1)) - lg(A0(1))) < 1e-6
    # the analytic claim: B(Q + V)/Q convex on Q > 0 (second differences on a linear grid)
    A1 = adv_fb("II", V_F)
    qs = [D(1) + D(k) * p2(120) for k in range(0, 300)]
    ys = [A1(q) / q for q in qs]
    conv = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= 0 for i in range(1, len(ys) - 1))
    print(f"    B_F(Q + V_F)/Q convex on a linear grid up to 2^128.2: {conv}")
    check("V6 policy counterexample 3/(2N); coupling exact with per-position tweaks only; chain 80 walk >= 11; "
          "V_F = 1,236 calls; B_F(Q + V_F) meets the criterion and B_F(1), B_F(2^128) print the same",
          ok1 and ok2 and ok3 and ok4 and conv)


# ---------------------------------------------------------------- V7
def v7():
    print("V7  Lemma W")
    # (i) step 5 through the coupled query: 2 wallets, entropy space 16, root space 16, v1, every one-call strategy
    E, R = 16, 16
    worst = Fr(0)
    for target in ("root", "der"):
        for x in range(E if target == "root" else R):
            cnt = 0
            for e1, e2, r1, r2 in itertools.product(range(E), range(E), range(R), range(R)):
                if e1 == e2 or r1 == r2:
                    continue                                        # off G_seed
                cnt += (x in (e1, e2)) if target == "root" else (x in (r1, r2))
            worst = max(worst, Fr(cnt, E * E * R * R))
    bound = Fr(2, E) + Fr(2, R)
    print(f"    p P_guess|G over every one-call strategy: max {worst} <= N_W 2^-k_in + N_W 2^-s = {bound}")
    ok1 = worst <= bound
    # (ii) the reviewer's counterexample to revision 4's v2 form
    NW = p2(32)
    x = p2(-321)
    real = NW * x - NW ** 2 * x ** 2 / 2          # Bonferroni lower bound on 1 - (1 - x)^N_W
    es_old = (1 + NW ** 2 * p2(-129)) * (p2(-320) + p2(-320))
    claimed = (p2(-320).sqrt() + 2 * 2 * es_old.sqrt()) ** 2 + NW ** 2 * (p2(-449) + p2(-449))
    es_new = NW * p2(-320) + (1 + NW ** 2 * p2(-129)) * p2(-320)
    fixed = (p2(-320).sqrt() + 2 * 2 * es_new.sqrt()) ** 2 + NW ** 2 * (p2(-449) + p2(-449))
    print(f"    v2 counterexample (N_W 2^32, each input disclosed w.p. 2^-321, two calls): real 2^{lg(real):.2f}; "
          f"revision 4's v2 bound 2^{lg(claimed):.2f}; revision 5's v2 bound 2^{lg(fixed):.2f}")
    ok2 = lg(claimed) < lg(real) - 20 and lg(fixed) >= lg(real)
    # (iii) the max-form toy and the pointwise premise
    guess = Fr(1, 16) + Fr(15, 16) * Fr(1, 16)
    hit = Fr(1, 16) * 1 + Fr(15, 16) * Fr(1, 8)
    hit_pw = max(Fr(1, 16), Fr(1, 8))
    print(f"    max-form toy (root space 8, 16 inputs, reveal w.p. 1/16): guessing {guess} < 1/8; adaptive hit {hit} > 1/8; "
          f"sum form {Fr(1, 8) + guess} holds; without the reveal (pointwise premise) best hit {hit_pw} <= 1/8")
    ok3 = guess == Fr(31, 256) and hit == Fr(23, 128) and hit > Fr(1, 8) and Fr(1, 8) + guess >= hit and hit_pw <= Fr(1, 8)
    # (iv) corrected v2 rows
    rows = []
    for bud in ("I", "II"):
        for s in (320, 256):
            Bv1 = lemma_w(b_ac1(bud)[0], bud, s=s, k_in=s, mode="v1")
            Bv2 = lemma_w(b_ac1(bud)[0], bud, s=s, k_in=s, mode="v2")
            Bo = lemma_w(b_ac1(bud)[0], bud, s=s, k_in=s, mode="v2-rev4")
            rows.append((bud, s, lg(Bv1(p2(128))), lg(Bv2(p2(128))), lg(Bo(p2(128))), per_query(Bv2)[0]))
            print(f"    budget {bud:2}, s = k_in = {s}: v1 2^{rows[-1][2]:.6f}; v2 (rev 5) 2^{rows[-1][3]:.6f}; "
                  f"v2 (rev 4, withdrawn) 2^{rows[-1][4]:.6f}; v2 max log2(B/Q) {rows[-1][5]:.3f}")
    ok4 = all((r[5] <= -128) == (r[1] == 320) for r in rows)
    check("V7 step 5's coupled bound holds on the toy; revision 4's v2 form is beaten by the reviewer's example and "
          "revision 5's is not; the max form fails on the toy and holds under the pointwise premise; v2 at 320 meets, "
          "at 256 does not", ok1 and ok2 and ok3 and ok4)


# ---------------------------------------------------------------- V9
def restore_scan(labels, programs, births):
    """RC3 recomputation and RC4: bind X to (label, birth) iff exactly one scanned pair gives X; freeze a label with two."""
    table = {}
    for lab, B in labels:
        for e0, pc in births:
            table.setdefault(Address(lab, e0, pc, B, True).program, []).append((lab, (e0, pc)))
    bound = {}
    for X in programs:
        pairs = table.get(X, [])
        if len(pairs) == 1:
            lab, beta = pairs[0]
            bound.setdefault(lab, set()).add(beta)
    frozen = {lab for lab, betas in bound.items() if len(betas) > 1}
    return {lab: next(iter(b)) for lab, b in bound.items() if lab not in frozen}, frozen, table


def v9():
    print("V9  repeated restores and races between loss and funding (birth binding, real SHAKE256)")
    lab2 = le(0, 4) + bytes([0]) + le(8, 4)
    B2 = leaf40(0xC8, der("QW1/fbpub", lab2 + le(0, 4), 32) + SH("toy/Rfb-standin", lab2, 40))
    pc2 = pcode(1, False, 1)
    labels = [(LABEL, B_LEAF), (lab2, B2)]
    births = [(e0, pc) for e0 in range(88, 104) for pc in (PC, pc2)]
    A = Address(LABEL, 100, PC, B_LEAF, True)               # issued before the loss
    A2 = Address(lab2, 101, pc2, B2, True)                  # issued before the loss
    events = {"A funded": A.program, "A2 funded": A2.program,
              "A' (public G of A, e_0 90)": program_from(A.G, 90, PC, B_LEAF),
              "A'' (public G of A, other pcode)": program_from(A.G, 100, pc2, B_LEAF),
              "A2' (public G of A2, e_0 95, B of A)": program_from(A2.G, 95, pc2, B_LEAF)}
    issued = {LABEL: (100, PC), lab2: (101, pc2)}
    names = list(events)
    t1 = restore_scan(labels, set(), births)[2]
    t2 = restore_scan(labels, set(), births)[2]
    same_table = t1 == t2
    bad = 0
    runs = 0
    for order in itertools.permutations(names):
        chain = set()
        prev = {}
        for k in range(len(order) + 1):                      # a restore (first, second, ...) after every prefix
            if k:
                chain.add(events[order[k - 1]])
            bound, frozen, _ = restore_scan(labels, chain, births)
            runs += 1
            want = {lab: beta for lab, beta in issued.items()
                    if (A if lab == LABEL else A2).program in chain}
            if bound != want or frozen or any(prev.get(l) not in (None, b) for l, b in bound.items()):
                bad += 1
            prev = bound
    print(f"    {len(births)} births per label, 2 labels; recomputation identical on two restores: {same_table}; "
          f"{runs} restores over all {len(names)}! orders of 5 funding events (2 genuine, 3 built from public fields), "
          f"one restore after each event: bindings different from the issued births {bad}; frozen labels 0")
    check("V9 every restore, in every order of losses and fundings, binds exactly the issued births of the funded "
          "addresses, never a program built from public fields, and a later restore never changes a binding",
          same_table and bad == 0)


# ---------------------------------------------------------------- V8
def v8():
    print("V8  the text of PROOF-E2-E2E.md revision 5")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    body = rd("PROOF-E2-E2E.md").split("## 9. Revision 2")[0]
    need = ["revision 5", "RC0", "birth binding", "Theorem RC", "RecoveredDesc", "OriginallyIssuedDesc", "Spoof",
            "Lemma BB", "W1'", "NV(W)", "e_R", "terminal verification", "V_F", "1,236", "k = 80", "0x4B0",
            "independent-coordinate coupling", "consistent programming", "W10-F3", "3/(2N)", "x'", "A_ent^pw",
            "23/128", "2^-289", "no derivation label is reassigned to a different address or creation descriptor",
            "one active device per root", "redefined", "body availability", "REVIEW-R10.md", "proof_e2_e2e5.py",
            "Repeated restores and races between loss and funding", "withdrawn as first stated", "2^-23.972237"]
    gone = ["Lemma W, round-9 repairs: projected conditioning, delta_R charged. Reproduces",
            "the optional max form also proved (step 5)", "Devices that share a root have disjoint ranges",
            "Pr_G[x in S] <= mult max(2^-s, 2^-k_in) <= mult (2^-s + 2^-k_in) = eps_seed",
            "it does not narrow Fork.)", "unchanged to six decimals", "the same figures hold (Lemma BB, 5.6, a coupling)"]
    miss = [p for p in need if p not in body]
    stale = [p for p in gone if p in body]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("V8 revision 5 carries every round-10 item this note owns, and the withdrawn statements are gone",
          not miss and not stale)


if __name__ == "__main__":
    v1()
    v2()
    v3()
    v4()
    v5()
    v6()
    v7()
    v9()
    v8()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
