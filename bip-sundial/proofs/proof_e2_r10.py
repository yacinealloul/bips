"""Checks for the sixth-check revision: PROOF-E2.md revision 10, PROOF-E2-QROM.md revision 8, PROOF-E2-E2E.md revision 4.

Written from the notes' text (PROOF-E2-E2E.md 4.5 and 3.2, PROOF-E2.md 2.2), not from the earlier scripts.
Run with python3 -I (standard library only). Output: proof_e2_r10.out.

  F1  F3 revision 3 at full size (real SHAKE256, 40-byte values, w = 16, h = 2) with the revision-4 validation rule
      "exact length and o < 2^h": valid signatures verify; every key index 4..255 is rejected before any hashing;
      without the rule an o = 4 signature makes the validator use node tweaks (1, 2) and (2, 1), where no owner value
      exists.
  F2  The same construction on a toy (2-byte values, 16-bit digest): a signature with o = 4 built by a 2^16-scale
      preimage search at node tweak (2, 1) is accepted without the index rule and rejected with it.
  F3  Theorem F's printed figures recomputed from the formula of PROOF-E2-E2E.md 4.7 (they do not move).
  W1  Lemma W step 4 in tweak mode, exact: G_seed depends on the tweaks (revision 3's equality fails for "u_1 = u_2"),
      and the coupling D' = D_run on G_seed, fresh otherwise, gives (u, D') exactly the ideal law, hence
      Pr[E and G_seed] <= Pr_ideal[E] for every event E of (u, D) (checked pointwise on all 64 outcomes).
  T1  The three notes' bodies carry the revision-10 / 8 / 4 changes, and the passages check 6 listed are gone.
"""
import hashlib
import math
import os
from fractions import Fraction

RESULTS = []


def check(label, ok):
    RESULTS.append(bool(ok))
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")


def SH(d, m, n):
    d = d.encode()
    return hashlib.shake_256(bytes([len(d)]) + d + m).digest(n)


def base_w_digits(digest, n_bits, w=16):
    """n_bits / 4 base-16 digits of the digest, then a checksum of sum(w - 1 - digit) in base 16 (RFC 8391 style)."""
    lg = int(math.log2(w))
    l1 = n_bits // lg
    v = int.from_bytes(digest, "big") >> (8 * len(digest) - n_bits)
    msg = [(v >> (lg * (l1 - 1 - i))) & (w - 1) for i in range(l1)]
    cmax = l1 * (w - 1)
    l2 = 1
    while w ** l2 <= cmax:
        l2 += 1
    c = sum(w - 1 - x for x in msg)
    ck = [(c >> (lg * (l2 - 1 - i))) & (w - 1) for i in range(l2)]
    return msg + ck


class Leaf:
    """F3 revision 3 as specified in PROOF-E2-E2E.md 4.5; n: value width in bytes; nd: digest bits."""

    def __init__(self, label, n=40, nd=320, w=16, h=2):
        self.n, self.nd, self.w, self.h = n, nd, w, h
        self.l = len(base_w_digits(bytes((nd + 7) // 8), nd, w))
        self.P = SH("QW1/fbpub", label, 32)
        self.x = [[SH("QW1/fbsk", label + bytes([o]) + k.to_bytes(2, "little"), n) for k in range(self.l)]
                  for o in range(2 ** h)]
        self.R = [SH("QW1/fbrnd", label + bytes([o]), n) for o in range(2 ** h)]
        self.calls = 0
        self.tweaks = []
        pk = [self.pkc(o, [self.walk(o, k, 0, self.x[o][k], w - 1) for k in range(self.l)]) for o in range(2 ** h)]
        self.levels = [pk]
        for lev in range(1, h + 1):
            prev = self.levels[-1]
            self.levels.append([self.node(lev, i, prev[2 * i], prev[2 * i + 1]) for i in range(len(prev) // 2)])
        self.root = self.levels[-1][0]
        self.owner_node_tweaks = {(lev, i) for lev in range(1, h + 1) for i in range(len(self.levels[lev]))}
        self.used = set()

    def H(self, d, m):
        self.calls += 1
        return SH(d, m, self.n)

    def walk(self, o, k, j0, v, j1):
        for j in range(j0, j1):
            v = self.H("QFB/chain", self.P + bytes([o]) + k.to_bytes(2, "little") + bytes([j]) + v)
        return v

    def pkc(self, o, ys):
        return self.H("QFB/pk", self.P + bytes([o]) + b"".join(ys))

    def node(self, lev, i, a, b):
        self.tweaks.append((lev, i))
        return self.H("QFB/node", self.P + bytes([lev, i]) + a + b)

    def digest(self, o, R, I):
        return SH("QFB/msg", self.P + bytes([o]) + self.root + R + I, (self.nd + 7) // 8)

    def sig_len(self):
        return 1 + self.n + self.n * (self.l + self.h)

    def sign(self, o, I):
        assert o < 2 ** self.h and o not in self.used
        self.used.add(o)
        dg = base_w_digits(self.digest(o, self.R[o], I), self.nd, self.w)
        vals = [self.walk(o, k, 0, self.x[o][k], dg[k]) for k in range(self.l)]
        path, idx = [], o
        for lev in range(self.h):
            path.append(self.levels[lev][idx ^ 1])
            idx >>= 1
        return bytes([o]) + self.R[o] + b"".join(vals) + b"".join(path)

    def verify(self, sig, I, index_rule=True):
        n = self.n
        if len(sig) != self.sig_len():
            return False
        o = sig[0]
        if index_rule and o >= 2 ** self.h:
            return False
        R = sig[1:1 + n]
        off = 1 + n
        vals = [sig[off + n * k: off + n * (k + 1)] for k in range(self.l)]
        path = [sig[off + n * (self.l + i): off + n * (self.l + i + 1)] for i in range(self.h)]
        dg = base_w_digits(self.digest(o, R, I), self.nd, self.w)
        cur = self.pkc(o, [self.walk(o, k, dg[k], vals[k], self.w - 1) for k in range(self.l)])
        idx = o
        for lev in range(self.h):
            a, b = (cur, path[lev]) if idx % 2 == 0 else (path[lev], cur)
            cur = self.node(lev + 1, idx >> 1, a, b)
            idx >>= 1
        return cur == self.root


def intent(T):
    return SH("SE2/intent", T, 64)


def f1():
    print("F1  F3 at full size with the revision-4 index rule")
    L = Leaf(b"r10/full/" + bytes(9) + bytes(4))
    I0, I1 = intent(b"template 0"), intent(b"template 1")
    s0 = L.sign(0, I0)
    s3 = L.sign(3, I1)
    ok_valid = L.verify(s0, I0) and L.verify(s3, I1) and not L.verify(s0, I1)
    print(f"    signature {len(s0)} bytes; keys 0 and 3 verify on their intents, key 0 fails on another intent: {ok_valid}")
    rejected_free = True
    for o in range(4, 256):
        before = L.calls
        if L.verify(bytes([o]) + s0[1:], I0):
            rejected_free = False
        if L.calls != before:
            rejected_free = False
    L.tweaks = []
    L.verify(bytes([4]) + s0[1:], I0, index_rule=False)
    touched = set(L.tweaks)
    outside = touched - L.owner_node_tweaks
    print(f"    o = 4..255 rejected before any hash call: {rejected_free}; without the rule, o = 4 uses node tweaks "
          f"{sorted(touched)}, of which {sorted(outside)} carry no owner value (owner nodes {sorted(L.owner_node_tweaks)})")
    check("3,441-byte signatures verify; every o >= 4 is rejected with no hashing; without the rule o = 4 reaches node "
          "tweaks (1, 2) and (2, 1), outside every owner tweak",
          ok_valid and len(s0) == 3441 and rejected_free and outside == {(1, 2), (2, 1)})


def f2():
    print("F2  toy F3 (2-byte values, 16-bit digest): a forged o = 4 signature")
    L = Leaf(b"r10/toy", n=2, nd=16)
    I = intent(b"diverting template")
    o, R = 4, b"\x00\x00"
    vals = [bytes([k, 1]) for k in range(L.l)]
    dg = base_w_digits(L.digest(o, R, I), L.nd, L.w)
    pk = L.pkc(o, [L.walk(o, k, dg[k], vals[k], L.w - 1) for k in range(L.l)])
    found, trials = None, 0
    for p0 in range(1 << 16):
        n1 = L.node(1, 2, pk, p0.to_bytes(2, "big"))
        for p1 in range(16):
            trials += 1
            p1b = (p0 * 16 + p1).to_bytes(3, "big")[-2:]
            if L.node(2, 1, n1, p1b) == L.root:
                found = (p0.to_bytes(2, "big"), p1b)
                break
        if found:
            break
    ok_found = found is not None
    acc_old = acc_new = None
    if ok_found:
        sig = bytes([o]) + R + b"".join(vals) + found[0] + found[1]
        acc_old = L.verify(sig, I, index_rule=False)
        acc_new = L.verify(sig, I, index_rule=True)
    print(f"    preimage of R_fb at node tweak (2, 1) after {trials} trials (expected about 2^16): {ok_found}; "
          f"accepted without the index rule: {acc_old}; with it: {acc_new}")
    check("a toy o = 4 signature costs one preimage at a non-owner node tweak; the rule as written in revision 3 "
          "accepts it, the revision-4 rule rejects it", ok_found and acc_old is True and acc_new is False)


def f3():
    print("F3  Theorem F (PROOF-E2-E2E.md 4.7), figures")
    out = {}
    for name, Nfb in (("I", 2.0 ** 36), ("II", 2.0 ** 44)):
        def adv(Q):
            inner = 8 * (Q + 1) ** 2 * 2.0 ** -320 + 4987 * Nfb * 2.0 ** -320
            return (math.sqrt(inner) + 2 * Q * 2.0 ** -160) ** 2 + Nfb ** 2 * 2.0 ** -257
        a128, a1 = math.log2(adv(2.0 ** 128)), math.log2(adv(1.0))
        mx = max(math.log2(adv(2.0 ** (x / 8))) - x / 8 for x in range(0, 1025))
        out[name] = (a128, a1, mx)
        print(f"    budget {name}: log2 Adv(2^128) = {a128:.4f}; log2 Adv(1) = {a1:.2f}; max log2 Adv/Q = {mx:.3f}")
    ok = all(abs(out[k][0] + 59.4569) < 5e-5 for k in out) and abs(out["I"][1] + 185) < 0.01 \
        and abs(out["II"][1] + 169) < 0.01 and out["I"][2] < -128 and out["II"][2] < -128
    check("2^-59.4569 at 2^128, 2^-185 (I) / 2^-169 (II) at Q = 1, criterion met: unchanged by revision 4", ok)


def w1():
    print("W1  Lemma W step 4, tweak mode, exact toy: 2 wallets, tweaks {0,1}, entropy 4, roots 4, one label, values 4")
    joint = {}          # (u1, u2, D1', D2', g) -> probability, with D' the coupled table
    run = {}            # (u1, u2, D1, D2, g) -> probability, with D the derivation table of the run
    for u1 in range(2):
        for u2 in range(2):
            for e1 in range(4):
                for e2 in range(4):
                    pe = Fraction(1, 64)
                    same_in = (u1, e1) == (u2, e2)
                    roots = [(r1, r1, Fraction(1, 4)) for r1 in range(4)] if same_in else \
                        [(r1, r2, Fraction(1, 16)) for r1 in range(4) for r2 in range(4)]
                    for r1, r2, pr in roots:
                        g = (not same_in) and (u1, r1) != (u2, r2)
                        same_der = (u1, r1) == (u2, r2)
                        ders = [(d, d, Fraction(1, 4)) for d in range(4)] if same_der else \
                            [(d1, d2, Fraction(1, 16)) for d1 in range(4) for d2 in range(4)]
                        for d1, d2, pd in ders:
                            pr_all = pe * pr * pd
                            run[(u1, u2, d1, d2, g)] = run.get((u1, u2, d1, d2, g), 0) + pr_all
                            if g:
                                joint[(u1, u2, d1, d2)] = joint.get((u1, u2, d1, d2), 0) + pr_all
                            else:
                                for f1_ in range(4):
                                    for f2_ in range(4):
                                        k = (u1, u2, f1_, f2_)
                                        joint[k] = joint.get(k, 0) + pr_all * Fraction(1, 16)
    p = sum(v for k, v in run.items() if k[4])
    e_and_g = sum(v for k, v in run.items() if k[4] and k[0] == k[1])
    cond = e_and_g / p
    ideal_point = Fraction(1, 4) * Fraction(1, 16)
    exact_ideal = all(joint.get((a, b, c, d), 0) == ideal_point for a in range(2) for b in range(2)
                      for c in range(4) for d in range(4))
    pointwise = all(sum(v for k, v in run.items() if k[4] and k[:4] == x) <= ideal_point
                    for x in [(a, b, c, d) for a in range(2) for b in range(2) for c in range(4) for d in range(4)])
    print(f"    p = Pr[G_seed] = {p}; Pr[u_1 = u_2 | G_seed] = {cond} (ideal 1/2); p Pr[. | G_seed] = {e_and_g}; "
          f"coupled (u, D') has exactly the ideal law: {exact_ideal}; Pr[(u, D) = x and G_seed] <= Pr_ideal[x] for all "
          f"64 outcomes x: {pointwise}")
    check("revision 3's equality P_right|G = Pr_ideal[E] fails in tweak mode (9/25 against 1/2); revision 4's coupling "
          "inequality holds for every event",
          p == Fraction(25, 32) and cond == Fraction(9, 25) and e_and_g <= Fraction(1, 2) and exact_ideal and pointwise)


def t1():
    print("T1  the notes' bodies (revision records excluded)")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md").split("## 13. Revision 2")[0]
    qrom = rd("PROOF-E2-QROM.md").split("## 13. Revision 2")[0]
    e2e = rd("PROOF-E2-E2E.md").split("## 9. Revision 2")[0]
    need = {
        "main": (main, ["revision 10", "**published**", "no body published before tau_rho", "P_alpha, Lambda and the tier",
                        "the backup holds no descriptors", "its own random bits", "wallet's UTXOs",
                        "must not evaluate the digest domain QFB/msg", "cannot be cloned or rolled back"]),
        "qrom": (qrom, ["revision 8", "**published** before tau_g(a)", "`PROOF-E2-E2E.md` (revision 4)",
                        "its own random bits"]),
        "e2e": (e2e, ["revision 4", "the key index o < 2^h = 4", "Assumption A_dev", "D' = D_run on G_seed",
                      "p P_right|G = Pr_G[E and G_seed]", "H1.", "H2.", "H3.", "o* < 4", "wallet's UTXOs",
                      "a paper we have not read", "published before tau_g", "cannot be cloned or rolled back"]),
    }
    gone = {
        "main": (main, ["immutable descriptors stored with the backup", "being added in its revision after round 9",
                        "(published or kept private)", "revision 2, being rewritten", "its own coins",
                        "hence P, Lambda and the tier", "no body created before tau_rho"]),
        "qrom": (qrom, ["revision 2, being rewritten", "Blocks are classical objects (section 2), so",
                        "its own coins", "no body created before tau_g"]),
        "e2e": (e2e, ["failed self-test reading only its own leaf data and the wallet's own coins",
                      "Hülsing, Rijneveld and Song's point, PKC 2016", "**P_right|G = Pr_ideal[E]**",
                      "counts as ambiguous.", "now has a proof draft of its own"]),
    }
    miss = [(k, s) for k, (t, ps) in need.items() for s in ps if s not in t]
    stale = [(k, s) for k, (t, ps) in gone.items() for s in ps if s in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("every check-6 fix is in the note it concerns, and none of the passages check 6 listed remains",
          not miss and not stale)


if __name__ == "__main__":
    f1()
    f2()
    f3()
    w1()
    t1()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
