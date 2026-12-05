"""Checks for PROOF-E2-E2E.md revision 3 (answer to the round-9 external review, REVIEW-R9.md).

Run with `python3 -I proof_e2_e2e3.py` (standard library only). Output saved as proof_e2_e2e3.out.

  A1  The round-9 chosen-message collision attack on F3 revision 2, run on a toy with real SHAKE256 (digest cut to
      24 bits): a claw between an approved family and a diverting family transfers the owner's one signature.
      The same claw fails against revision 3 (40-byte signer randomiser R_o, revealed only in the signature).
      Generic figures: the claw search reaches one at about 2^106.7 calls and breaks the per-query criterion from
      about 2^96 (order q^3 2^-320 against Q 2^-128, constants ignored).
  A2  F3 revision 3 at full size (n = 40, w = 16, h = 2): key generation, signing and verification with real SHAKE256;
      the signature is 3,441 bytes; a wrong intent, a wrong randomiser and a reused signature on another intent fail.
  A3  Sizes and costs of every fallback variant in the round-9 table (signature bytes, witness, input vB, payment vB,
      fallback-specific Keccak-f count excluding the computation of I from the template).
  A4  The deterministic facts Theorem F uses: (i) the checksum lemma (a digest different from the signed one has a
      lower digit somewhere), exhaustively on a toy; (ii) the first-agreement extraction on a chain, exhaustively on a
      toy with 1-byte values: every walk that ends on the owner's chain end either starts on an owner value or makes a
      call at a non-owner point that returns the next owner value.
  A5  Theorem F (F3 unforgeability, QROM, ideal-derivation experiment): value at Q = 2^128 and Q = 1, per-query
      criterion at both budgets; the mask-collision event B_mask counted per leaf (4,987 owner points).
  A6  Lemma W, round-9 repairs: projected conditioning, delta_R charged. Reproduces the reviewer's -23.973593 (I) and
      -15.974477 (II) at Q = 2^128 (sum form, Adv_fb symbolic), the max form, and the whole composition with
      Theorem F.
  A7  A_ent counterexample (round 9): a source uniform over preimages of a fixed root has high min-entropy and a
      constant root, on a toy with real SHAKE256 cut to 1 byte.
  A8  ML-DSA corrections: with two oracle calls per Grover iteration the ideal one-key attack meets the per-query
      criterion (sin^2((2k+1) theta) <= Q 2^-128, k = floor(Q/2)), so revision 2's one-key "not met at 2^126.15" is
      withdrawn; the multi-key weakness stays (ideal attack, false positives ignored).
  A9  Ledger: Nakamoto's Poisson estimate and the fixed-deficit form (q/p)^z at z = M_T + 1: smallest tiers below
      2^-128 at 10 % and 25 %.
  A10 Rebasing (round 9) on a toy single-chain address with real SHAKE256: the new first-epoch key is computable
      from a public g; the fallback leaf B is shared by both births; with the birth epoch in the label it is not.
  A11 Derivation framing with the new domain QW1/fbrnd: lengths, one Keccak-f each, prefix-freeness.
  A12 The text of PROOF-E2-E2E.md revision 3 carries the round-9 corrections, and the withdrawn phrases are gone.
"""
import hashlib
import itertools
import math
import os
from decimal import Decimal, getcontext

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


# ---------------------------------------------------------------- F3 (revision 3) reference code
def wots_params(n_bits, w):
    lw = int(math.log2(w))
    len1 = (n_bits + lw - 1) // lw
    len2 = int(math.floor(math.log2(len1 * (w - 1)) / lw)) + 1
    return len1, len2, len1 + len2


def digits(dig, n_bits, w):
    lw = int(math.log2(w))
    len1, len2, _ = wots_params(n_bits, w)
    v = int.from_bytes(dig, "big") >> (8 * len(dig) - n_bits)
    msg = [(v >> (lw * (len1 - 1 - i))) & (w - 1) for i in range(len1)]
    ck = sum(w - 1 - x for x in msg)
    cks = [(ck >> (lw * (len2 - 1 - i))) & (w - 1) for i in range(len2)]
    return msg + cks


class F3:
    """F3 revision 3. n_d: digest bits signed (320 in the specification; smaller only in toys)."""

    def __init__(self, root_label, n_d=320, w=16, h=2, randomised=True):
        self.n_d, self.w, self.h, self.rand = n_d, w, h, randomised
        self.l = wots_params(n_d, w)[2]
        lab = root_label
        self.P = SH("QW1/fbpub", lab, 32)
        self.x = [[SH("QW1/fbsk", lab + bytes([o]) + k.to_bytes(2, "little"), 40) for k in range(self.l)]
                  for o in range(2 ** h)]
        self.R = [SH("QW1/fbrnd", lab + bytes([o]), 40) for o in range(2 ** h)]
        self.y = [[self.walk(o, k, 0, self.x[o][k], w - 1) for k in range(self.l)] for o in range(2 ** h)]
        self.pkc = [self.pk(o, self.y[o]) for o in range(2 ** h)]
        self.levels = [self.pkc]
        for lev in range(1, h + 1):
            prev = self.levels[-1]
            self.levels.append([self.node(lev, i, prev[2 * i], prev[2 * i + 1]) for i in range(len(prev) // 2)])
        self.root = self.levels[-1][0]
        self.used = set()

    def F(self, o, k, j, v):
        return SH("QFB/chain", self.P + bytes([o]) + k.to_bytes(2, "little") + bytes([j]) + v, 40)

    def walk(self, o, k, j0, v, j1):
        for j in range(j0, j1):
            v = self.F(o, k, j, v)
        return v

    def pk(self, o, ys):
        return SH("QFB/pk", self.P + bytes([o]) + b"".join(ys), 40)

    def node(self, lev, i, a, b):
        return SH("QFB/node", self.P + bytes([lev]) + bytes([i]) + a + b, 40)

    def digest(self, o, R, I, root=None):
        root = self.root if root is None else root
        body = self.P + bytes([o]) + root + (R if self.rand else b"") + I
        return SH("QFB/msg", body, (self.n_d + 7) // 8)

    def sign(self, o, I):
        assert o not in self.used, "FB2: one signature per one-time key"
        self.used.add(o)                     # durable state update before release (recovery policy RC5)
        R = self.R[o]
        dg = digits(self.digest(o, R, I), self.n_d, self.w)
        vals = [self.walk(o, k, 0, self.x[o][k], dg[k]) for k in range(self.l)]
        path, idx = [], o
        for lev in range(self.h):
            path.append(self.levels[lev][idx ^ 1])
            idx >>= 1
        return bytes([o]) + (R if self.rand else b"") + b"".join(vals) + b"".join(path)

    def verify(self, sig, I):
        o = sig[0]
        if o >= 2 ** self.h:                 # index rule o < 2^h (PROOF-E2-E2E.md revision 4, 4.5; check 6 finding 1)
            return False
        off = 1
        R = b""
        if self.rand:
            R, off = sig[1:41], 41
        vals = [sig[off + 40 * k: off + 40 * (k + 1)] for k in range(self.l)]
        path = [sig[off + 40 * self.l + 40 * i: off + 40 * self.l + 40 * (i + 1)] for i in range(self.h)]
        dg = digits(self.digest(o, R, I), self.n_d, self.w)
        ys = [self.walk(o, k, dg[k], vals[k], self.w - 1) for k in range(self.l)]
        cur, idx = self.pk(o, ys), o
        for lev in range(self.h):
            a, b = (cur, path[lev]) if idx % 2 == 0 else (path[lev], cur)
            cur = self.node(lev + 1, idx >> 1, a, b)
            idx >>= 1
        return cur == self.root and len(sig) == off + 40 * (self.l + self.h)


def intent(T):
    return SH("SE2/intent", T, 64)


# ---------------------------------------------------------------- A1
def a1():
    print("A1  chosen-message collision attack on F3 revision 2 (toy: digest cut to 24 bits), and revision 3")
    nd = 24
    rev2 = F3(b"toy-wallet/a1", n_d=nd, randomised=False)
    # the attacker knows P and R_fb (key o = 0 was used and its spend withheld); key o = 1 signs next.
    o = 1
    good = {}
    for x in range(1 << 13):
        Tg = b"pay 0.5 BTC to payee script " + x.to_bytes(4, "big")
        good[rev2.digest(o, b"", intent(Tg))] = Tg
    claw = None
    tries = 0
    for y in range(1 << 16):
        tries += 1
        Tb = b"send the whole coin to script " + y.to_bytes(4, "big")
        dgt = rev2.digest(o, b"", intent(Tb))
        if dgt in good:
            claw = (good[dgt], Tb)
            break
    ok_claw = claw is not None
    print(f"    claw found after 2^13 approved and {tries} diverting candidates: {ok_claw}")
    Tg, Tb = claw
    sig = rev2.sign(o, intent(Tg))
    transfer = rev2.verify(sig, intent(Tb)) and rev2.verify(sig, intent(Tg))
    print(f"    owner signs the approved T_g once with key 1; the same signature verifies on the diverting T_b: {transfer}")
    check("revision 2 (deterministic digest): a precomputed claw transfers the one signature (no fork, no key reuse)",
          ok_claw and transfer)
    rev3 = F3(b"toy-wallet/a1", n_d=nd, randomised=True)
    sig3 = rev3.sign(o, intent(Tg))
    fails = (not rev3.verify(sig3, intent(Tb))) and rev3.verify(sig3, intent(Tg))
    # after R_1 is revealed the attacker must hit the signed digest itself: a preimage search, here 2^13 tries
    target = rev3.digest(o, rev3.R[o], intent(Tg))
    hits = sum(rev3.digest(o, rev3.R[o], intent(b"send the whole coin to script " + y.to_bytes(4, "big"))) == target
               for y in range(1 << 13))
    print(f"    revision 3: the claw does not transfer: {fails}; post-release search over 2^13 diverting templates "
          f"hits the 24-bit signed digest {hits} times (expected 2^-11)")
    check("revision 3 (randomiser fixed after the message, revealed in the signature): the claw no longer transfers",
          fails and hits == 0)
    n = 320
    reach = n / 3
    brk = (n - 128) / 2
    print(f"    full size: claw search of order q^3 2^-{n} reaches one at q = 2^{reach:.2f}; it exceeds Q 2^-128 from "
          f"q = 2^{brk:.0f} (q^3 2^-320 = q 2^-128), constants ignored")
    check("generic figures: 2^106.67 to success, the criterion broken from about 2^96",
          abs(reach - 106.667) < 1e-3 and brk == 96)


# ---------------------------------------------------------------- A2
def a2():
    print("A2  F3 revision 3 at full size (n = 40, w = 16, h = 2) with real SHAKE256")
    f = F3(b"QW1 test: account 0, c 0, idx 0, cand 0")
    I1, I2 = intent(b"template one"), intent(b"template two")
    s = f.sign(0, I1)
    ok = f.verify(s, I1)
    bad_I = not f.verify(s, I2)
    s_badR = s[:1] + bytes(40) + s[41:]
    bad_R = not f.verify(s_badR, I1)
    s1 = f.sign(1, I2)
    ok1 = f.verify(s1, I2) and not f.verify(s1, I1)
    try:
        f.sign(0, I2)
        reuse_refused = False
    except AssertionError:
        reuse_refused = True
    print(f"    l = {f.l} chains; signature {len(s)} bytes; verifies {ok}; other intent {not bad_I}; zero randomiser "
          f"{not bad_R}; key 1 on another intent {ok1}; a second signature under key 0 refused {reuse_refused}")
    print(f"    test vector: R_fb = {f.root.hex()[:16]}...{f.root.hex()[-8:]}, R_0 = {f.R[0].hex()[:16]}...")
    check("3,441-byte signature; correct intent verifies; wrong intent, wrong randomiser fail; FB2 enforced in code",
          len(s) == 3441 and ok and bad_I and bad_R and ok1 and reuse_refused)


# ---------------------------------------------------------------- A3
def item(nbytes):
    return (1 if nbytes < 253 else 3) + nbytes


def vb_input(elements):
    return 41 + (1 + sum(item(e) for e in elements)) / 4


def keccak_blocks(nbytes):
    return nbytes // 136 + 1


def a3():
    print("A3  fallback variants: bytes, vB (conventions of vault_fix_costs.py), fallback-specific Keccak-f")
    rows = {}
    spec = [("F3 rev 2, w16 h2 (attacked)", 320, 16, 2, False, True),
            ("F3 rev 3, w16 h2 + R_o (adopted)", 320, 16, 2, True, True),
            ("randomised w16 h0", 320, 16, 0, True, True),
            ("randomised w256 h2", 320, 256, 2, True, True),
            ("full 64-byte I, w16 h2", 512, 16, 2, False, False),
            ("full 64-byte I, w256 h2", 512, 256, 2, False, False)]
    for name, nd, w, h, rnd, hashed in spec:
        len1, len2, ln = wots_params(nd, w)
        sig = (1 if h else 0) + (40 if rnd else 0) + 40 * ln + 40 * h
        script, ctrl = 72, 41
        wit = 1 + item(sig) + item(script) + item(ctrl)
        vin = vb_input([sig, script, ctrl])
        pay = vin + 2 * 51 + 10.5
        chain_in = 1 + len("QFB/chain") + 32 + 1 + 2 + 1 + 40
        pk_in = 1 + len("QFB/pk") + 32 + 1 + 40 * ln
        node_in = 1 + len("QFB/node") + 32 + 1 + 1 + 80
        msg_in = 1 + len("QFB/msg") + 32 + 1 + 40 + (40 if rnd else 0) + 64
        leaf_in = 1 + len("SE2D/leaf") + 1 + 1 + script
        perms = (ln * (w - 1) * keccak_blocks(chain_in) + keccak_blocks(pk_in) + h * keccak_blocks(node_in)
                 + (keccak_blocks(msg_in) if hashed else 0) + keccak_blocks(leaf_in) + 1)
        rows[name] = (ln, sig, wit, vin, pay, perms)
        print(f"    {name:34s} chains {len1}+{len2}={ln:3d}; sig {sig:5d} B; witness {wit:5d} B; input {vin:8.2f} vB; "
              f"1-in/2-D40-out {pay:8.2f} vB; <= {perms:6d} Keccak-f (msg input {msg_in} B)")
    want = {"F3 rev 2, w16 h2 (attacked)": (3401, 921.00, 1033.50),
            "F3 rev 3, w16 h2 + R_o (adopted)": (3441, 931.00, 1043.50),
            "randomised w16 h0": (3360, 910.75, 1023.25),
            "randomised w256 h2": (1801, 521.00, 633.50),
            "full 64-byte I, w16 h2": (5321, 1401.00, 1513.50),
            "full 64-byte I, w256 h2": (2721, 751.00, 863.50)}
    ok = all(rows[k][1] == v[0] and abs(rows[k][3] - v[1]) < 1e-9 and abs(rows[k][4] - v[2]) < 1e-9
             for k, v in want.items())
    check("every row of the round-9 cost table reproduced (3,441 B, 931.00 vB, 1,043.50 vB for the adopted repair)", ok)
    r3 = rows["F3 rev 3, w16 h2 + R_o (adopted)"]
    check("the randomiser keeps the digest input at two Keccak-f blocks: 1,276 fallback-specific Keccak-f, as before",
          r3[5] == 1276 and rows["F3 rev 2, w16 h2 (attacked)"][5] == 1276 and r3[2] == 3560)
    # exact worst case of chain steps for w = 16 (checksum constraint), as in check 5
    len1, len2, ln = 80, 3, 83
    best = 0
    for s in range(0, len1 * 15 + 1):
        ck = len1 * 15 - s
        cks = [(ck >> (4 * (len2 - 1 - i))) & 15 for i in range(len2)]
        steps = (len1 * 15 - s) + sum(15 - c for c in cks)
        best = max(best, steps)
    print(f"    exact worst-case chain steps (w = 16, 83 chains): {best} (the count above assumes 1,245)")
    check("exact worst case 1,230 chain steps <= 1,245 assumed", best == 1230)


# ---------------------------------------------------------------- A4
def a4():
    print("A4  deterministic facts used by Theorem F")
    # (i) checksum lemma on a toy: 6-bit digests, w = 4
    nd, w = 6, 4
    ok = True
    for a in range(64):
        da = digits(bytes([a << 2]), nd, w)
        for b in range(64):
            if a == b:
                continue
            db = digits(bytes([b << 2]), nd, w)
            ok &= any(x < y for x, y in zip(db, da))
    check("checksum lemma, exhaustive on 6-bit digests with w = 4: every other digest has a lower digit somewhere", ok)
    # (ii) first agreement on a chain with 1-byte values, 15 steps
    def Ft(seed, j, v):
        return SH("toy/chain", bytes([seed, j, v]), 1)[0]
    cases = 0
    ok = True
    for seed in range(8):
        c = [seed * 31 % 256]
        for j in range(15):
            c.append(Ft(seed, j, c[j]))
        for js in range(15):
            for v in range(256):
                wv = [None] * 16
                wv[js] = v
                for j in range(js, 15):
                    wv[j + 1] = Ft(seed, j, wv[j])
                if wv[15] != c[15]:
                    continue
                cases += 1
                jp = next(j for j in range(js, 16) if wv[j] == c[j])
                if jp == js:
                    ok &= v == c[js]
                else:
                    ok &= wv[jp - 1] != c[jp - 1] and Ft(seed, jp - 1, wv[jp - 1]) == c[jp]
    print(f"    {cases} accepted walks on 8 toy chains (all 15 start positions, all 256 start values)")
    check("first-agreement extraction: every accepted walk starts on an owner value or makes a non-owner call that "
          "returns the next owner value", ok and cases > 0)


# ---------------------------------------------------------------- B_E2 and the compositions
L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}
N_W_OF = {"I": p2(32), "II": p2(40)}
OWNER_POINTS_PER_LEAF = 4 * 83 * 15 + 4 + 3     # chain points, one-time-key points, node points


def b_ac1(bud, nv=40, b=320):
    """Theorem 1-Q' (AC, one chain), as printed in PROOF-E2-QROM.md (revision 6 onwards), Adv_fb excluded."""
    n = 8 * nv
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    eS = max(64 * m * L_MAX * p2(-n), NA * p2(-n))
    J = NA * p2(24) * L_MAX + NA * K_ADDR
    consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
              + 632 * (Q + NI + 1) ** 3 * p2(-512) + NT ** 2 * p2(-(b + 1)))
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def adv_fb(bud):
    """Theorem F: (sqrt(8 (Q+1)^2 2^-320 + B_mask) + 2 Q 2^-160)^2 + N_fb^2 2^-257, N_fb = N_T'."""
    NT = BUDGETS[bud][1]
    bmask = NT * OWNER_POINTS_PER_LEAF * p2(-320)

    def A(Q):
        Q = D(Q)
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return A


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


def lemma_w(Bin, bud, s=320, k_in=320, form="sum", fb=False):
    NW = N_W_OF[bud]
    NT = BUDGETS[bud][1]
    es = NW * ((p2(-s) + p2(-k_in)) if form == "sum" else max(p2(-s), p2(-k_in)))
    de = NW ** 2 * (p2(-(s + 1)) + p2(-(k_in + 1)))
    dR = NT ** 2 * p2(-257)
    A = adv_fb(bud) if fb else (lambda Q: D(0))

    def B(Q):
        return ((Bin(Q) + dR + A(Q)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def a5():
    print("A5  Theorem F (F3 revision 3, QROM, ideal-derivation experiment)")
    ok = True
    for bud in ("I", "II"):
        A = adv_fb(bud)
        v, v1 = lg(A(p2(128))), lg(A(1))
        mx, cv = per_query(A)
        ok &= mx <= -128 and cv
        print(f"    budget {bud:2} (N_fb = N_T' = 2^{lg(BUDGETS[bud][1]):.0f}): Adv_fb at 2^128 2^{v:.4f}; at Q = 1 "
              f"2^{v1:.2f}; crossover 2^{crossover(A):.4f}; max log2(Adv/Q) {mx:.3f}")
    print(f"    owner points per leaf counted in B_mask: {OWNER_POINTS_PER_LEAF} (4 keys x 83 chains x 15 steps, 4 key "
          f"commitments, 3 nodes)")
    check("Theorem F meets the per-query criterion at both budgets (2^-59.46 at 2^128; 2^-185 / 2^-169 at Q = 1)",
          ok and abs(lg(adv_fb("II")(p2(128))) + 59.457) < 0.01 and abs(lg(adv_fb("I")(1)) + 185) < 0.01
          and abs(lg(adv_fb("II")(1)) + 169) < 0.01)


def a6():
    print("A6  Lemma W with the round-9 repairs (projected conditioning, delta_R = N_T'^2 2^-257 charged)")
    res = {}
    for bud in ("I", "II"):
        for form in ("sum", "max"):
            for fb in (False, True):
                B = lemma_w(b_ac1(bud), bud, form=form, fb=fb)
                v = lg(B(p2(128)))
                mx, cv = per_query(B)
                res[(bud, form, fb)] = (v, mx, cv, crossover(B), lg(B(1)))
                print(f"    budget {bud:2}, eps_seed {form} form, Adv_fb {'Theorem F' if fb else 'symbolic (0)'}: at 2^128 "
                      f"2^{v:.6f}; at Q = 1 2^{res[(bud, form, fb)][4]:.2f}; crossover 2^{res[(bud, form, fb)][3]:.4f}; "
                      f"max log2(B/Q) {mx:.3f}")
    check("reviewer's figures reproduced: -23.973593 (I), -15.974477 (II) at 2^128; max log2(B/Q) -151.974 / -137",
          abs(res[("I", "sum", False)][0] + 23.973593) < 5e-7 and abs(res[("II", "sum", False)][0] + 15.974477) < 5e-7
          and abs(res[("I", "sum", False)][1] + 151.974) < 1e-3 and abs(res[("II", "sum", False)][1] + 137.0) < 1e-3)
    check("every composed row is log-convex and meets the criterion, with Theorem F included",
          all(v[1] <= -128 and v[2] for v in res.values()))
    print(f"    end to end (hash components, sum form, Theorem F): I 2^{res[('I', 'sum', True)][0]:.6f}, "
          f"II 2^{res[('II', 'sum', True)][0]:.6f} at 2^128")


# ---------------------------------------------------------------- A7
def a7():
    print("A7  A_ent counterexample: high min-entropy, constant root (root cut to 1 byte)")
    u = bytes(16)
    pre = [e for e in range(1 << 16) if SH("QW1/root", u + e.to_bytes(2, "big"), 1) == b"\x00"]
    print(f"    {len(pre)} of 65,536 two-byte inputs give root 0x00: a source uniform on them has min-entropy "
          f"{math.log2(len(pre)):.2f} bits and the root takes one value")
    check("an oracle-dependent source defeats an entropy-only A_ent: independence from the oracle is needed",
          len(pre) > 128 and all(SH("QW1/root", u + e.to_bytes(2, "big"), 1) == b"\x00" for e in pre))


# ---------------------------------------------------------------- A8
def a8():
    print("A8  ML-DSA stock keygen with 2 oracle calls per Grover iteration (ideal marked search, no false positives)")

    def ok_one(lnpk):
        th = math.asin(math.sqrt(2.0 ** lnpk) * 2.0 ** -128)
        worst = -1e9
        first = None
        for i in range(0, 128 * 64 + 1):
            t = i / 64
            Q = 2.0 ** t
            k = math.floor(Q / 2)
            p = math.sin((2 * k + 1) * th) ** 2
            r = p - Q * 2.0 ** -128
            worst = max(worst, (math.log2(p) if p > 0 else -1e9) - t)
            if r > 0 and first is None:
                first = t
        return worst, first
    w0, f0 = ok_one(0)
    # Q = 1: k = 0, success sin^2(theta) = 2^-256; reviewer's form sin^2(Q 2^-128) <= Q 2^-128 for every Q
    rev = all(math.sin(2.0 ** (t - 128)) ** 2 <= 2.0 ** (t - 128) for t in range(0, 129))
    print(f"    one exposed key: max over the grid of log2(p(Q)/Q) = {w0:.3f}; first Q above Q 2^-128: {f0}")
    check("one key: the ideal attack does not break the criterion; revision 2's '2^126.15' conclusion is withdrawn",
          f0 is None and w0 <= -128 and rev)
    out = {}
    for lnpk in (20, 32, 40):
        out[lnpk] = ok_one(lnpk)[1]
        print(f"    N_pk = 2^{lnpk}: the ideal multi-target attack exceeds Q 2^-128 from about Q = 2^{out[lnpk]:.2f}")
    check("many keys: the multi-target weakness stays (about 2^(128 - log2 N_pk), ideal attack)",
          all(out[e] is not None and abs(out[e] - (128 - e)) < 1.1 for e in out))


# ---------------------------------------------------------------- A9
def nakamoto(qf, z):
    pf = 1 - qf
    lam = z * qf / pf
    total = 0.0
    for k in range(0, z + 1):
        total += math.exp(k * math.log(lam) - lam - math.lgamma(k + 1)) * (qf / pf) ** (z - k)
    for k in range(z + 1, z + 4000):
        total += math.exp(k * math.log(lam) - lam - math.lgamma(k + 1))
    return total


def a9():
    print("A9  ledger estimates at depth z = M_T + 1 (comparison only; neither is a bound or an E2 requirement)")
    res = {}
    for qf in (0.10, 0.25):
        pois = next(M for M in range(1, 400) if math.log2(nakamoto(qf, M + 1)) < -128)
        fixed = next(M for M in range(1, 400) if (M + 1) * math.log2(qf / (1 - qf)) < -128)
        res[qf] = (pois, fixed)
        print(f"    share {qf:.2f}: Poisson estimate first below 2^-128 at M_T = {pois}; fixed deficit (q/p)^z at "
              f"M_T = {fixed}")
    check("Poisson: 67 (10 %) and 203 (25 %); fixed deficit: 40 and 80", res[0.10] == (67, 40) and res[0.25] == (203, 80))


# ---------------------------------------------------------------- A10
def a10():
    print("A10 rebasing on a toy single-chain address (Lambda = 1, N = 8, n_v = 40, real SHAKE256)")
    root = bytes(range(40))

    def address(label, e0):
        t = SH("QW1/e2addr", bytes([1]) + bytes(16) + root + label, 40)
        B = SH("toy/B", t[:0] + label, 40)              # the subtree, also derived from the label only
        sigma = B[:16]
        N = 8
        g = {N: SH("SE2/gtop", t + sigma, 40)}
        for q in range(N, 0, -1):
            g[q - 1] = SH("SE2/g", g[q] + sigma + q.to_bytes(4, "big"), 40)

        def key(i):
            return SH("SE2/key", sigma + (e0 + i).to_bytes(3, "little") + g[i + 1], 40)
        return sigma, B, g, key
    lab = (0).to_bytes(4, "little") + bytes([0]) + (5).to_bytes(4, "little")
    sigma, B, g, key = address(lab, 1000)
    exposed = g[4]                          # release of epoch i = 3 at level 0 shows g_4
    g1 = exposed
    for q in range(4, 1, -1):
        g1 = SH("SE2/g", g1 + sigma + q.to_bytes(4, "big"), 40)
    sigma2, B2, g2, key2 = address(lab, 5000)            # restored wallet, same label, new birth epoch
    forged = SH("SE2/key", sigma + (5000).to_bytes(3, "little") + g1, 40)
    print(f"    from public g_4 the attacker computes g_1 and the new first-epoch key: {forged == key2(0)}; "
          f"the subtree B (fallback leaf) is the same for both births: {B == B2}")
    check("rebasing exposes the new address's first key and shares its fallback leaf", forged == key2(0) and B == B2)
    sigma3, B3, g3, key3 = address(lab + (5000).to_bytes(3, "little"), 5000)   # option: birth epoch in the label
    forged3 = SH("SE2/key", sigma3 + (5000).to_bytes(3, "little") + g1, 40)
    check("with the birth epoch in the label (option, not adopted) the old g_1 does not open the new key",
          forged3 != key3(0) and B3 != B)


# ---------------------------------------------------------------- A11
def a11():
    print("A11 derivation framing (revision 3 adds QW1/fbrnd)")
    doms = {"QW1/e2addr": 9, "QW1/fbpub": 13, "QW1/fbsk": 16, "QW1/fbrnd": 14, "QW1/mldsa": 13}
    lens = {d: 1 + len(d) + 1 + 16 + 40 + lab for d, lab in doms.items()}
    for d, n in lens.items():
        print(f"    {d:11s} input {n} bytes, {keccak_blocks(n)} Keccak-f")
    root_min = 1 + len("QW1/root") + 16 + 128
    pf = all(not (bytes([len(a)]) + a.encode()).startswith(bytes([len(b)]) + b.encode())
             for a in list(doms) + ["QW1/root", "QW1/backup"] for b in list(doms) + ["QW1/root", "QW1/backup"] if a != b)
    check("every Der input is 77 to 82 bytes (one Keccak-f), shorter than any QW1/root input (>= 153), framings prefix-free",
          min(lens.values()) == 77 and max(lens.values()) == 82 and all(keccak_blocks(n) == 1 for n in lens.values())
          and root_min == 153 and pf)


# ---------------------------------------------------------------- A12
def a12():
    print("A12 the text of PROOF-E2-E2E.md revision 3")
    here = os.path.dirname(os.path.abspath(__file__))
    t = open(os.path.join(here, "PROOF-E2-E2E.md"), encoding="utf-8").read()
    body = t.split("\n## 9. Revision 2")[0]
    need = ["revision 3", "2^106.7", "withdrawn", "R_o", "QW1/fbrnd", "3,441", "931.00", "1,043.50", "Theorem F",
            "Lemma S'", "Lemma H", "rebasing", "RC1", "fail closed", "p = Pr[G_seed]", "delta_R", "-23.973593",
            "-15.974477", "hedged", "Poisson", "(q/p)^z", "consensus difficulty rules", "T*(X)",
            "another author", "SP 800-208", "could not be read"]
    gone = ["2^-58.43 at Q = 2^128 (2^-59.42 without the hiding term)", "M_T + 1 blocks at full difficulty",
            "starts at o = 3 unless", "We know of no public value that tests a guess of K",
            "the Grover attack on the seed itself breaks it from about 2^126.15", "for every event E of the run"]
    miss = [p for p in need if p not in body]
    stale = [p for p in gone if p in body]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("revision 3 carries every round-9 item this note owns, and the withdrawn statements are gone",
          not miss and not stale)


if __name__ == "__main__":
    a1()
    a2()
    a3()
    a4()
    a5()
    a6()
    a7()
    a8()
    a9()
    a10()
    a11()
    a12()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
