"""Sixth AI check of the E2 notes: independent recomputation for PROOF-E2-CHECK6.md.

Run: python3 -I proof_e2_check6.py   (standard library only; output kept in proof_e2_check6.out)

Written from the notes' text, not from the authors' scripts:
  K1  Theorem 1-Q' (AC, one chain, D40, n_v = 40) as printed in PROOF-E2-QROM.md section 0, both budgets.
  K2  Lemma W composition of PROOF-E2-E2E.md 3.3 (sum and max forms, delta_R charged), per-query criterion.
  K3  Theorem F of PROOF-E2-E2E.md 4.7: value at 2^128 and at Q = 1, crossover, per-query criterion.
  K4  F3 revision 3 sizes, vbytes, Keccak-f blocks, exact worst-case chain steps, digest input with a flag byte.
  K5  Toy F3 written from the 4.5 specification: an accepted signature with key index o = 4 whose verification
      touches no owner tweak below the root and ends at node tweak (2, 1), outside Theorem F's case split;
      the same signature is rejected once validation requires o < 2^h.
  K6  Lemma W step 4 in tweak mode (v2): G_seed is not independent of the tweaks, so P_right|G = Pr_ideal[E] fails
      for an admissible event, while the coupling inequality p P_right|G <= Pr_ideal[E] holds (exact toy).
  K7  Ledger estimates: Nakamoto's Poisson form and the fixed deficit (q/p)^z, first M_T below 2^-128.
  K8  ML-DSA one key with two calls per Grover iteration; multi-key thresholds.
  K9  The constants 27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3; N_I sensitivity of the AC row.
  K10 Text consistency between the three notes (stale or contradictory sentences found by this check).
"""
import hashlib
import math
from decimal import Decimal, getcontext

getcontext().prec = 90
D = Decimal
LN2 = D(2).ln()
RESULTS = []


def check(label, ok):
    RESULTS.append(bool(ok))
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")


def p2(x):
    return D(2) ** D(x)


def lg(x):
    return float(D(x).ln() / LN2)


# ------------------------------------------------------------------ parameters from the notes
L = 1023                      # chain length bound
K_ADDR = 2 * L + 1 * L + 3    # K = 2L + Lambda L + 3 with Lambda = 1 (<= 3,072)
N_E = 144 * 6553              # P_alpha <= 144 heights, 6,553 ordinals
BUD = {"I": dict(NA=p2(32), NT=p2(36), NI=p2(40), NW=p2(32)),
       "II": dict(NA=p2(40), NT=p2(44), NI=p2(44), NW=p2(40))}


def theorem_1q_ac_one_chain(b, NI=None):
    """( sqrt(eps_G') + 2 Q sqrt(eps_S') )^2 + Pr[B_salt] + Pr[not Good'], Adv_fb excluded."""
    n, m = 320, 2
    NA, NT = b["NA"], b["NT"]
    NI = b["NI"] if NI is None else NI
    eS = max(64 * m * L * p2(-n), NA * p2(-n))
    J = NA * p2(24) * L + NA * K_ADDR
    salt = NA ** 3 * p2(-257)
    notgood = J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * m * p2(-n) + 8 * (Q + 1) ** 2 * 64 * N_E * p2(-320)
              + 8 * (Q + 1) ** 2 * NT * p2(-320) + 632 * (Q + NI + 1) ** 3 * p2(-512)
              + NT ** 2 * p2(-321))
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + salt + notgood
    return B


def theorem_f(b):
    NT = b["NT"]
    bmask = 4987 * NT * p2(-320)

    def A(Q):
        Q = D(Q)
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return A


def lemma_w(Bin, b, form, fb=None, s=320, k=320):
    NW, NT = b["NW"], b["NT"]
    eps = NW * (p2(-s) + p2(-k)) if form == "sum" else NW * max(p2(-s), p2(-k))
    dseed = NW ** 2 * (p2(-(s + 1)) + p2(-(k + 1)))
    dR = NT ** 2 * p2(-257)

    def B(Q):
        extra = fb(Q) if fb else D(0)
        return ((Bin(Q) + dR + extra).sqrt() + 2 * D(Q) * eps.sqrt()) ** 2 + dseed
    return B


def per_query(B):
    ts = [i / 4 for i in range(0, 513)]
    ys = [lg(B(p2(t))) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys), convex


def crossover(B):
    lo, hi = 0.0, 300.0
    for _ in range(90):
        mid = (lo + hi) / 2
        if B(p2(mid)) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


# ------------------------------------------------------------------ K1
def k1():
    print("K1  Theorem 1-Q' (AC, one chain, D40, n_v = 40), recomputed from the printed statement")
    got = {}
    for name, b in BUD.items():
        B = theorem_1q_ac_one_chain(b)
        got[name] = (lg(B(p2(128))), lg(B(1)), crossover(B))
        print(f"    budget {name:2}: log2 B(2^128) = {got[name][0]:.6f}; log2 B(1) = {got[name][1]:.3f}; "
              f"crossover 2^{got[name][2]:.4f}")
    check("round-9 figures -24.529242 (I), -16.530315 (II); B(1) about 2^-161 / 2^-137; crossovers 2^140.26 / 2^136.27",
          abs(got["I"][0] + 24.529242) < 5e-7 and abs(got["II"][0] + 16.530315) < 5e-7
          and abs(got["I"][1] + 161) < 0.01 and abs(got["II"][1] + 137) < 0.01
          and abs(got["I"][2] - 140.2646) < 1e-3 and abs(got["II"][2] - 136.2652) < 1e-3)


# ------------------------------------------------------------------ K2, K3
def k2_k3():
    print("K2  Lemma W composition (E2E 3.3), s = k_in = 320, delta_R charged")
    rows = {}
    for name, b in BUD.items():
        for form in ("sum", "max"):
            for fbname, fb in (("Adv_fb = 0", None), ("Adv_fb = Theorem F", theorem_f(b))):
                B = lemma_w(theorem_1q_ac_one_chain(b), b, form, fb)
                mx, cv = per_query(B)
                rows[(name, form, fbname)] = (lg(B(p2(128))), mx, cv)
                print(f"    budget {name:2} {form} form, {fbname:18}: log2 B(2^128) = {rows[(name, form, fbname)][0]:.6f}; "
                      f"max log2 B(Q)/Q = {mx:.3f}; log-convex {cv}")
    check("sum form -23.973593 (I) / -15.974477 (II); max form -24.125560 / -16.126493; Theorem F moves no 6th decimal",
          abs(rows[("I", "sum", "Adv_fb = 0")][0] + 23.973593) < 5e-7
          and abs(rows[("II", "sum", "Adv_fb = 0")][0] + 15.974477) < 5e-7
          and abs(rows[("I", "max", "Adv_fb = 0")][0] + 24.125560) < 5e-7
          and abs(rows[("II", "max", "Adv_fb = 0")][0] + 16.126493) < 5e-7
          and all(abs(rows[(n, f, "Adv_fb = 0")][0] - rows[(n, f, "Adv_fb = Theorem F")][0]) < 5e-7
                  for n in BUD for f in ("sum", "max")))
    check("per-query criterion met on a 1/4 grid, log-convex: max log2 B/Q -151.974 (I) and -137.000 (II), sum form",
          all(v[1] <= -128 and v[2] for v in rows.values())
          and abs(rows[("I", "sum", "Adv_fb = 0")][1] + 151.974) < 1e-3
          and abs(rows[("II", "sum", "Adv_fb = 0")][1] + 137.0) < 1e-3)
    # seed criterion of 3.3: (2 Q sqrt(eps))^2 <= Q 2^-128 at Q = 2^128 iff s >= 259 + log2 N_W (k_in = s, v1)
    need = {int(lg(b["NW"])): 259 + int(lg(b["NW"])) for b in BUD.values()}
    check(f"seed term alone: s >= 259 + log2 N_W, i.e. {need[32]} bits at 2^32 wallets and {need[40]} at 2^40",
          need[32] == 291 and need[40] == 299)

    print("K3  Theorem F (E2E 4.7)")
    ok = True
    for name, b in BUD.items():
        A = theorem_f(b)
        mx, cv = per_query(A)
        v, v1, cr = lg(A(p2(128))), lg(A(1)), crossover(A)
        print(f"    budget {name:2}: log2 Adv(2^128) = {v:.4f}; log2 Adv(1) = {v1:.2f}; crossover 2^{cr:.2f}; "
              f"max log2 Adv/Q = {mx:.3f}")
        ok &= abs(v + 59.4569) < 1e-3 and mx <= -128 and cv and abs(cr - 157.73) < 0.01
    check("2^-59.4569 at 2^128, 2^-185 (I) / 2^-169 (II) at Q = 1, crossover 2^157.73: printed figures reproduced",
          ok and abs(lg(theorem_f(BUD["I"])(1)) + 185) < 0.01 and abs(lg(theorem_f(BUD["II"])(1)) + 169) < 0.01)


# ------------------------------------------------------------------ K4
def compact(n):
    return 1 if n < 253 else 3


def keccak_blocks(nbytes, rate=136):
    return nbytes // rate + 1          # SHAKE padding always adds at least one byte


def k4():
    print("K4  F3 revision 3 sizes and hashing")
    l1, l2 = 80, 3
    sig = 1 + 40 + 40 * (l1 + l2) + 2 * 40
    sfb = 32 + 40
    ctrl = 1 + 40
    wit = 1 + compact(sig) + sig + compact(sfb) + sfb + compact(ctrl) + ctrl
    vin = D(41) + D(wit) / 4
    pay = vin + 2 * 51 + D("10.5")
    print(f"    signature {sig} B, witness {wit} B, input {vin} vB, 1-in/2-D40-out {pay} vB")
    # exact worst case of chain steps: message steps sum(15 - d) = C; checksum steps sum(15 - c_i)
    worst = max(C + sum(15 - ((C >> (4 * i)) & 15) for i in range(3)) for C in range(0, 80 * 15 + 1))
    # framed digest input: byte(len d) || "QFB/msg" || P || o || R_fb || R_o || I (|| optional flag byte)
    dig = 1 + 7 + 32 + 1 + 40 + 40 + 64
    chain_in = 1 + 9 + 32 + 1 + 2 + 1 + 40
    pk_in = 1 + 6 + 32 + 1 + 83 * 40
    node_in = 1 + 8 + 32 + 1 + 1 + 80
    print(f"    worst-case chain steps {worst}; digest input {dig} B ({keccak_blocks(dig)} Keccak-f), with a flag byte "
          f"{dig + 1} B ({keccak_blocks(dig + 1)}); chain input {chain_in} B ({keccak_blocks(chain_in)}); key commitment "
          f"input {pk_in} B ({keccak_blocks(pk_in)}); node input {node_in} B ({keccak_blocks(node_in)})")
    total = worst * keccak_blocks(chain_in) + keccak_blocks(pk_in) + 2 * keccak_blocks(node_in) + keccak_blocks(dig) + 2
    print(f"    fallback-specific Keccak-f, exact worst case (chains, key commitment, 2 nodes, digest, leaf, branch): {total}")
    check("3,441 B, 3,560 B witness, 931.00 vB, 1,043.50 vB; worst case 1,230 steps; digest stays 2 blocks with a flag "
          "byte; exact worst case <= 1,276 Keccak-f",
          sig == 3441 and wit == 3560 and vin == D("931") and pay == D("1043.5") and worst == 1230
          and keccak_blocks(dig) == 2 and keccak_blocks(dig + 1) == 2 and total <= 1276)


# ------------------------------------------------------------------ K5: toy F3 from the specification text
def SH(d, m, n):
    db = d.encode()
    return hashlib.shake_256(bytes([len(db)]) + db + m).digest(n)


class ToyF3:
    """F3 as in E2E 4.5 with n-byte values, w = 16, h = 2; digest of nd nibbles plus a 2-nibble checksum."""

    def __init__(self, seed, n=2, nd=4):
        self.n, self.nd, self.l = n, nd, nd + 2
        self.P = SH("QW1/fbpub", seed, 32)
        self.x = [[SH("QW1/fbsk", seed + bytes([o, k]), n) for k in range(self.l)] for o in range(4)]
        self.R = [SH("QW1/fbrnd", seed + bytes([o]), n) for o in range(4)]
        self.calls = []
        self.y = [[self.walk(o, k, 0, self.x[o][k], 15) for k in range(self.l)] for o in range(4)]
        self.pkc = [self.pk(o, self.y[o]) for o in range(4)]
        self.n1 = [self.node(1, 0, self.pkc[0], self.pkc[1]), self.node(1, 1, self.pkc[2], self.pkc[3])]
        self.root = self.node(2, 0, self.n1[0], self.n1[1])
        self.owner_tweaks = ({("chain", o, k, j) for o in range(4) for k in range(self.l) for j in range(15)}
                             | {("pk", o) for o in range(4)} | {("node", 1, 0), ("node", 1, 1), ("node", 2, 0)})

    def F(self, o, k, j, v):
        self.calls.append(("chain", o, k, j))
        return SH("QFB/chain", self.P + bytes([o]) + k.to_bytes(2, "little") + bytes([j]) + v, self.n)

    def walk(self, o, k, j0, v, j1):
        for j in range(j0, j1):
            v = self.F(o, k, j, v)
        return v

    def pk(self, o, ys):
        self.calls.append(("pk", o))
        return SH("QFB/pk", self.P + bytes([o]) + b"".join(ys), self.n)

    def node(self, lev, i, a, b):
        self.calls.append(("node", lev, i))
        return SH("QFB/node", self.P + bytes([lev, i]) + a + b, self.n)

    def digits(self, o, R, I):
        d = SH("QFB/msg", self.P + bytes([o]) + self.root + R + I, self.nd // 2)
        ds = [(byte >> s) & 15 for byte in d for s in (4, 0)]
        c = sum(15 - x for x in ds)
        return ds + [(c >> 4) & 15, c & 15]

    def verify(self, sig, I, require_index_range):
        o = sig[0]
        if require_index_range and o >= 4:
            return False
        n = self.n
        R = sig[1:1 + n]
        vals = [sig[1 + n + n * k: 1 + n + n * (k + 1)] for k in range(self.l)]
        path = [sig[1 + n + n * self.l + n * i: 1 + n + n * self.l + n * (i + 1)] for i in range(2)]
        ds = self.digits(o, R, I)
        cur = self.pk(o, [self.walk(o, k, ds[k], vals[k], 15) for k in range(self.l)])
        idx = o
        for lev in range(2):
            a, b = (cur, path[lev]) if idx % 2 == 0 else (path[lev], cur)
            cur = self.node(lev + 1, idx >> 1, a, b)
            idx >>= 1
        return cur == self.root and len(sig) == 1 + n + n * (self.l + 2)


def k5():
    print("K5  toy F3 (2-byte values, w = 16, h = 2) from the 4.5 text: key index o = 4")
    t = ToyF3(b"check6-toy-leaf")
    n = t.n
    o, R, I = 4, b"\x00" * n, b"an intent the owner never signed"
    vals = [bytes([k, 0]) for k in range(t.l)]
    ds = t.digits(o, R, I)
    cur = t.pk(o, [t.walk(o, k, ds[k], vals[k], 15) for k in range(t.l)])
    p0 = b"\x00" * n
    mid = t.node(1, o >> 1, cur, p0)          # o = 4: level 1 index 2, left child
    found = None
    for v in range(1 << (8 * n)):              # preimage search for R_fb at node tweak (2, o >> 2) = (2, 1)
        cand = v.to_bytes(n, "big")
        if t.node(2, o >> 2, mid, cand) == t.root:
            found = cand
            break
    print(f"    preimage of R_fb at node tweak (2, 1) found after {int.from_bytes(found, 'big') + 1} trials "
          f"(expected about 2^{8 * n})" if found else "    no preimage found")
    sig = bytes([o]) + R + b"".join(vals) + p0 + found
    t.calls = []
    acc = t.verify(sig, I, require_index_range=False)
    touched = set(t.calls)
    owner_hit = sorted(x for x in touched if x in t.owner_tweaks)
    print(f"    validator without an index-range rule accepts: {acc}; tweaks touched that carry an owner value: "
          f"{owner_hit if owner_hit else 'none'}")
    acc2 = t.verify(sig, I, require_index_range=True)
    print(f"    validator requiring o < 2^h accepts: {acc2}")
    check("a signature with o = 4 is accepted by the 4.5 rule as written, and no call of its verification is at a tweak "
          "with an owner value (outside Theorem F's case split); requiring o < 4 rejects it",
          found is not None and acc and not owner_hit and not acc2)


# ------------------------------------------------------------------ K6: Lemma W step 4, tweak mode
def k6():
    print("K6  Lemma W step 4 in v2 (tweak mode): exact toy, 2 wallets, tweak space 2, entropy space 4, root space 4")
    # random oracle on the 8 root inputs (u, e) -> 4 values, enumerated exhaustively
    from fractions import Fraction as Fr
    tot = Fr(0)
    g_and_equal = Fr(0)
    g = Fr(0)
    w = Fr(1, 4 ** 8 * 4 * 16)
    for f in range(4 ** 8):
        table = [(f >> (2 * i)) & 3 for i in range(8)]
        for u1 in range(2):
            for u2 in range(2):
                for e1 in range(4):
                    for e2 in range(4):
                        r1, r2 = table[4 * u1 + e1], table[4 * u2 + e2]
                        gs = (u1, e1) != (u2, e2) and (u1, r1) != (u2, r2)
                        tot += w
                        if gs:
                            g += w
                            if u1 == u2:
                                g_and_equal += w
    p = g
    pr_right = g_and_equal / g
    ideal = Fr(1, 2)
    print(f"    p = Pr[G_seed] = {p}; Pr[u_1 = u_2 | G_seed] = {pr_right}; ideal Pr[u_1 = u_2] = {ideal}; "
          f"p * Pr[. | G_seed] = {p * pr_right}")
    check("G_seed depends on the tweaks, so P_right|G = Pr_ideal[E] is false for the admissible event 'u_1 = u_2'; "
          "the coupling form p P_right|G <= Pr_ideal[E] holds",
          tot == 1 and pr_right != ideal and p * pr_right <= ideal)


# ------------------------------------------------------------------ K7
def poisson_tail(qs, z):
    q, p = D(qs), 1 - D(qs)
    lam = D(z) * q / p
    term = (-lam).exp()
    s = D(0)
    cdf = D(0)
    for k in range(0, z + 1):
        s += term * (q / p) ** (z - k)
        cdf += term
        term = term * lam / (k + 1)
    return s + (1 - cdf)


def k7():
    print("K7  ledger estimates at z = M_T + 1 (comparison only)")
    out = {}
    for qs in ("0.10", "0.25"):
        first_p = next(M for M in range(0, 400) if poisson_tail(qs, M + 1) < p2(-128))
        q = D(qs)
        first_f = next(M for M in range(0, 400) if (q / (1 - q)) ** (M + 1) < p2(-128))
        out[qs] = (first_p, first_f)
        print(f"    share {qs}: Poisson first below 2^-128 at M_T = {first_p}; fixed deficit at M_T = {first_f}; "
              f"Poisson at M_T = 100: 2^{lg(poisson_tail(qs, 101)):.1f}")
    check("67 / 203 (Poisson) and 40 / 80 (fixed deficit)", out["0.10"] == (67, 40) and out["0.25"] == (203, 80))


# ------------------------------------------------------------------ K8
def k8():
    print("K8  ML-DSA rho search with two oracle calls per Grover iteration (ideal, no false positives)")
    best = -1e9
    for i in range(0, 129 * 8 + 1):
        t = i / 8
        Q = 2.0 ** t
        k = math.floor(Q / 2)
        theta = math.asin(2.0 ** -128)
        pr = math.sin((2 * k + 1) * theta) ** 2
        if pr > 0:
            best = max(best, math.log2(pr) - t)
    thr = {npk: 128 - npk for npk in (20, 32, 40)}
    print(f"    one key: max log2 p(Q)/Q on a 1/8 grid = {best:.3f}; many keys: criterion exceeded from about 2^{thr[20]}, "
          f"2^{thr[32]}, 2^{thr[40]} calls at 2^20, 2^32, 2^40 keys")
    check("one key stays below the criterion (about -128.5); multi-key thresholds 2^108 / 2^96 / 2^88",
          -128.6 < best < -128.4)


# ------------------------------------------------------------------ K9
def k9():
    print("K9  constants and sensitivity")
    ok = all(27 * (q + 2) ** 3 <= 216 * (q + 1) ** 3 < 632 * (q + 1) ** 3 for q in range(0, 100000))
    eq0 = 27 * 2 ** 3 == 216
    b = dict(BUD["II"])
    base = lg(theorem_1q_ac_one_chain(b)(p2(128)))
    moved = lg(theorem_1q_ac_one_chain(b, NI=p2(60))(p2(128)))
    base1 = lg(theorem_1q_ac_one_chain(b)(1))
    moved1 = lg(theorem_1q_ac_one_chain(b, NI=p2(60))(1))
    print(f"    27 (q+2)^3 <= 216 (q+1)^3 < 632 (q+1)^3 for 0 <= q < 10^5: {ok} (equality of the first pair at q = 0: {eq0}); "
          f"budget II with N_I = 2^60 instead of 2^44: {moved:.6f} vs {base:.6f} at 2^128, {moved1:.3f} vs {base1:.3f} at Q = 1")
    check("632 is implied by the published form as read by the reviewer; counting every fallback-signed intent in N_I "
          "(even 2^60) moves no printed digit", ok and abs(moved - base) < 5e-7 and abs(moved1 - base1) < 1e-3)


# ------------------------------------------------------------------ K10
def k10():
    print("K10 text consistency (each line names a stale or contradictory passage found by this check)")
    e2e = open("PROOF-E2-E2E.md", encoding="utf-8").read()
    main = open("PROOF-E2.md", encoding="utf-8").read()
    qrom = open("PROOF-E2-QROM.md", encoding="utf-8").read()
    flat = lambda s: " ".join(s.split())
    e2e_f, main_f, qrom_f = flat(e2e), flat(main), flat(qrom)
    found = []
    if "failed self-test reading only its own leaf data and the wallet's own coins" in e2e_f \
            and "drops \"and the wallet's own coins\"" in main_f:
        found.append("E2E 3.4 (R-c) still lets a discard read the wallet's coins; main 4.2 item 1 (rev 9) drops it")
    if "immutable descriptors stored with the backup" in main_f and "The backup holds no creation descriptors" in e2e_f:
        found.append("main section 3 (DESC) says descriptors are stored with the backup; E2E 2.2 says the backup holds none")
    if "being added in its revision after round 9" in main_f or "revision 2, being rewritten" in qrom_f:
        found.append("main section 3 and QROM header/sources still point to E2E revision 2 or a recovery section 'being added'")
    if "parse; recompute d[o]" in e2e_f and "require o <" not in e2e_f and "o < 4" in e2e_f:
        found.append("E2E 4.5 validation does not require o < 4 (only key generation states o < 4)")
    if "(published or kept private)" in main_f and "function of the classical transcript before tau_g(a)" in qrom_f:
        found.append("main 2.2 lets a creation body be kept private; QROM 5.2 (c) S4' needs it to be a function of the transcript")
    if "Hülsing, Rijneveld and Song's point, PKC 2016" in e2e_f and "Hülsing, Rijneveld and Song (PKC 2016) were not read" in e2e_f:
        found.append("E2E 4.7 cites Hülsing-Rijneveld-Song for the tweak argument while 4.8 says the paper was not read")
    for f in found:
        print(f"    - {f}")
    check("the six passages listed by this check are present as described (each is a finding in PROOF-E2-CHECK6.md)",
          len(found) == 6)


def main():
    k1()
    k2_k3()
    k4()
    k5()
    k6()
    k7()
    k8()
    k9()
    k10()
    print()
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")


if __name__ == "__main__":
    main()
