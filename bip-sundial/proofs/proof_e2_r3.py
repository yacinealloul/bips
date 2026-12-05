"""proof_e2_r3.py: checks for revision 3 of PROOF-E2.md (the items of the round-6 review, REVIEW-R6.md).

Run: python3 -I proof_e2_r3.py   (output saved as proof_e2_r3.out)

Standard library only. Sections:
  1. Witness formats (review item 1). A BIP-360-style node hashes the literal second-to-last witness element as
     the leaf script. The revision-2 witness [W, control] fails that root check; the revision-3 witness
     [A, S, control] passes it, and the E2 leaf semantics then check the chain values against the anchors in S.
     The dedicated 40-byte witness-program variant reconstructs S and checks a 40-byte root.
  2. Byte layouts and costs (review item 1 and the review's cost table), recomputed.
  3. Tree width (review item 9): crossover of the tree term and the generic multi-target search cost.
  4. Classical bound of Theorem 1, revision 3 (review items 4, 5, 6, 13), under stated population budgets.
  5. Theorem 2 (review item 3): the late-release counterexample as a negative test, and the corrected
     hypothesis t_rel + C <= (e + 2) P - 1 checked over every allowed (P, tier, C, release tip).
  6. Group common prefix (review item 7): CP(max M) does not exclude a fork against an earlier lower-tier
     release at a member address.

Sections 5 and 6 are arithmetic restatements of the rules (V4, W2, L2); they show the counterexamples are
real under the stated rules, they are not independent evidence for the proofs.
"""
import hashlib
from math import log2

fails = []


def need(label, ok):
    print(("  ok    " if ok else "  FAIL  ") + label)
    if not ok:
        fails.append(label)


def lg(x):
    return log2(x) if x > 0 else float("-inf")


# ------------------------------------------------------------------ hashes
def tagged(tag, msg):
    t = hashlib.sha256(tag).digest()
    return hashlib.sha256(t + t + msg).digest()


def sh(dom, msg, n):
    h = hashlib.shake_256()
    h.update(bytes([len(dom)]) + dom + msg)
    return h.digest(n)


def compact(n):
    assert n < 253
    return bytes([n])


def tapleaf(v, s):
    return tagged(b"TapLeaf", bytes([v]) + compact(len(s)) + s)


def tapbranch(a, b):
    return tagged(b"TapBranch", min(a, b) + max(a, b))


def leaf40(v, s):
    return sh(b"SE2D/leaf", bytes([v]) + compact(len(s)) + s, 40)


def branch40(a, b):
    return sh(b"SE2D/branch", min(a, b) + max(a, b), 40)


def le(x, n):
    return x.to_bytes(n, "little")


NV = 40
L_TOY = 8
LEAF_V = 0xC6


def step(tag, x, salt, pos):
    return sh(tag, x + salt + pos.to_bytes(4, "big"), NV)


class Addr:
    def __init__(self, name, node_bytes):
        sec = sh(b"SE2/addr", name, NV)
        self.B = sh(b"toy-pq-subtree", name, node_bytes)       # stands for the post-quantum sibling subtree
        self.salt = self.B[:16]
        self.f = [sh(b"SE2/ftop", sec + self.salt, NV)]
        for i in range(L_TOY):
            self.f.append(step(b"SE2/f", self.f[i], self.salt, i))
        self.g = [None] * (L_TOY + 1)
        self.g[L_TOY] = sh(b"SE2/gtop", sec + self.salt, NV)
        for q in range(L_TOY, 0, -1):
            self.g[q - 1] = step(b"SE2/g", self.g[q], self.salt, q)
        self.e0, self.pcode = 5, 0x08
        self.S = self.f[L_TOY] + self.g[0] + le(self.e0, 3) + bytes([self.pcode])


def walk(salt, i, f, g):
    """Chain walk of V5 at Lambda = 1, level 0: f forward from i to L, g backward from i + 1 to 0."""
    y = f
    for k in range(i, L_TOY):
        y = step(b"SE2/f", y, salt, k)
    x = g
    for pos in range(i + 1, 0, -1):
        x = step(b"SE2/g", x, salt, pos)
    return y, x


def bip360_root_check(program, script, control):
    """What a BIP-360 node does before any leaf-version rule: hash the literal script, check the root."""
    v = control[0] & 0xFE
    node = control[1:33]
    return tapbranch(tapleaf(v, script), node) == program


def e2_leaf_semantics(script, auth, control):
    """Revision-3 E2 leaf semantics: compare the chain walk with the anchors F, G inside the literal script."""
    F, G = script[:NV], script[NV:2 * NV]
    f, g = auth[:NV], auth[NV:2 * NV]
    h_r = int.from_bytes(auth[2 * NV:2 * NV + 3], "little")
    salt = control[1:17]
    e0 = int.from_bytes(script[2 * NV:2 * NV + 3], "little")
    i = h_r // 6 - e0                                        # toy P = 6
    Fp, Gp = walk(salt, i, f, g)
    return Fp == F and Gp == G


print("1. Witness formats against a BIP-360-style root check (n_v = 40, two chains, toy L = 8)")
a = Addr(b"r3-alpha", 32)
program = tapbranch(tapleaf(LEAF_V, a.S), a.B)
i = 2
h_r = (a.e0 + i) * 6 + 1
auth = a.f[i] + a.g[i + 1] + le(h_r, 3) + le(0, 2)
control = bytes([LEAF_V | 1]) + a.B
W_r2 = a.f[i] + a.g[i + 1] + le(a.e0, 3) + bytes([a.pcode]) + le(h_r, 3) + le(0, 2)
need("revision-2 witness [W, control]: a BIP-360 node hashes W as the script; root check FAILS, so the spend "
     "would be invalid (not 'accepted by old nodes')", not bip360_root_check(program, W_r2, control))
need("revision-3 witness [A, S, control]: the root check over the literal S passes",
     bip360_root_check(program, a.S, control))
need("revision-3 leaf semantics: the chain walk from (f_i, g_{i+1}) reaches the anchors F, G inside S",
     e2_leaf_semantics(a.S, auth, control))
S_bad = bytes([a.S[0] ^ 1]) + a.S[1:]
need("an S with a changed anchor fails the root check", not bip360_root_check(program, S_bad, control))
auth_bad = a.f[i + 1] + a.g[i + 1] + auth[2 * NV:]
need("a wrong chain value fails the leaf semantics (root check alone would pass)",
     bip360_root_check(program, a.S, control) and not e2_leaf_semantics(a.S, auth_bad, control))
b = Addr(b"r3-beta", 40)
prog40 = branch40(leaf40(LEAF_V, b.S), b.B)
W40 = b.f[i] + b.g[i + 1] + le(b.e0, 3) + bytes([b.pcode]) + le(h_r, 3) + le(0, 2)
Fp, Gp = walk(b.salt, i, W40[:NV], W40[NV:2 * NV])
S_rec = Fp + Gp + W40[2 * NV:2 * NV + 4]
need("dedicated 40-byte program: the reconstructed S' gives the 40-byte root (leaf and branch both 40 bytes)",
     branch40(leaf40(LEAF_V, S_rec), b.B) == prog40 and len(prog40) == 40)

print("\n2. Byte layouts and costs (vB = weight / 4; per input 41 vB non-witness + witness / 4)")


def wit(*elems):
    return 1 + sum(1 + e for e in elems)


def vin(w):
    return 41 + w / 4


OVERHEAD = 10.5
OUT32, OUT40 = 8 + 1 + 34, 8 + 1 + 42
CARRIER = 10.5 + 352 + 43 + 1.5                   # vault_fix_costs.py: WOTS+ sponsor input, one output, annex framing
REG = {b: 40 / 4 + CARRIER / b for b in (1, 20, 100, 2000)}
P2TR_IN = vin(wit(64))
P2TR_PAY = OVERHEAD + P2TR_IN + 2 * OUT32
need(f"P2TR key path: input {P2TR_IN:.2f} vB, 1-in/2-out {P2TR_PAY:.2f} vB", P2TR_IN == 57.5 and P2TR_PAY == 154)
print(f"    carrier transaction {CARRIER:.1f} vB (from vault_fix_costs.py); registration allowance per record = "
      f"10 vB (40-byte commitment at witness weight) + carrier / batch: "
      + ", ".join(f"batch {k}: {v:.2f}" for k, v in REG.items()))
reg = REG[100]


def layouts(nv):
    A2, S2, A1, S1 = 2 * nv + 5, 2 * nv + 4, nv + 5, nv + 4
    return {
        "Ordinary P2MR, two chains": (wit(A2, S2, 33), OUT32),
        "Ordinary P2MR, single chain": (wit(A1, S1, 33), OUT32),
        "Dedicated reconstruction, 32-byte root, two chains": (wit(2 * nv + 9, 33), OUT32),
        "Dedicated reconstruction, 32-byte root, single chain": (wit(nv + 9, 33), OUT32),
        "Dedicated reconstruction, 40-byte tree, two chains": (wit(2 * nv + 9, 41), OUT40),
        "Dedicated reconstruction, 40-byte tree, single chain": (wit(nv + 9, 41), OUT40),
    }


rows = {}
for nv in (32, 40):
    print(f"  n_v = {nv}:  A = {2 * nv + 5} B (f, g, le24 h_r, le16 ord), S = {2 * nv + 4} B (F, G, le24 e_0, pcode), "
          f"W = {2 * nv + 9} B; single chain A = {nv + 5}, S = {nv + 4}, W = {nv + 9}; ladder +6 B = +1.5 vB")
    print(f"    {'construction':55s} {'witness':>7s} {'input':>7s} {'+reg':>7s} {'1in2out':>8s} {'vs 154':>7s} "
          f"{'rounded':>8s}")
    for name, (w, out) in layouts(nv).items():
        inp = vin(w)
        spend_tx = OVERHEAD + inp + 2 * out
        tot = spend_tx + reg
        rnd = -(-int(spend_tx * 4) // 4) + reg       # whole-vB rounding of the spend transaction, plus the allowance
        rows[(nv, name)] = (inp, inp + reg, tot)
        print(f"    {name:55s} {w:7d} {inp:7.2f} {inp + reg:7.2f} {tot:8.2f} {100 * (tot / 154 - 1):+6.1f}% "
              f"{rnd:8.2f}")
review = {"Ordinary P2MR, two chains": (92.50, 106.57, 203.07),
          "Ordinary P2MR, single chain": (72.50, 86.57, 183.07),
          "Dedicated reconstruction, 32-byte root, two chains": (72.25, 86.32, 182.82),
          "Dedicated reconstruction, 32-byte root, single chain": (62.25, 76.32, 172.82),
          "Dedicated reconstruction, 40-byte tree, two chains": (74.25, 88.32, 200.82),
          "Dedicated reconstruction, 40-byte tree, single chain": (64.25, 78.32, 190.82)}
need("every row of the review's cost table (n_v = 40) reproduced to 0.01 vB",
     all(all(abs(x - y) < 0.006 for x, y in zip(rows[(40, k)], v)) for k, v in review.items()))
d2 = rows[(40, "Ordinary P2MR, two chains")][0] - rows[(32, "Ordinary P2MR, two chains")][0]
d1 = rows[(40, "Ordinary P2MR, single chain")][0] - rows[(32, "Ordinary P2MR, single chain")][0]
need(f"n_v 32 -> 40 inside ordinary P2MR: +{d2:.1f} vB two chains, +{d1:.1f} vB single chain", d2 == 8 and d1 == 4)
r2_claim = 72.25
need(f"revision 2's 72.25 vB (n_v = 40, two chains) is the dedicated 32-byte-root row, not a BIP-360 spend "
     f"(which costs {rows[(40, 'Ordinary P2MR, two chains')][0]:.2f})",
     rows[(40, "Dedicated reconstruction, 32-byte root, two chains")][0] == r2_claim)

print("\n2b. Worst-case validation work per block (4,000,000 weight units of hash-path inputs; S_max = 1,024 chain "
      "steps + about 4 other hashes per input)")
for nv in (32, 40):
    for name, (w, out) in layouts(nv).items():
        if "two chains" not in name:
            continue
        n_in = 4_000_000 // (4 * 41 + w)
        calls = n_in * (1024 + 4)
        unit = "SHA-256 compressions" if nv == 32 else "Keccak-f permutations"
        print(f"    n_v = {nv}, {name:52s}: {n_in:6,} inputs, {calls / 1e6:5.1f} M {unit}")
print("\n3. Tree width: crossover Q* of 8 (Q+1)^2 N_T 2^-b (log2 Q* = (b - log2 N_T - 3) / 2) and the generic "
      "multi-target search, about sqrt(2^b / N_T) queries")
for nt in (32, 36, 44):
    cells = []
    for bits in (256, 296, 320, 384):
        cells.append(f"b = {bits}: bound 2^{(bits - nt - 3) / 2:6.1f}, search 2^{(bits - nt) / 2:6.1f}")
    print(f"    N_T = 2^{nt}:  " + " | ".join(cells))
need("N_T = 2^32: 256 bits 2^110.5, 296 bits 2^130.5, 320 bits 2^142.5, 384 bits 2^174.5 (review's figures)",
     [(bb - 32 - 3) / 2 for bb in (256, 296, 320, 384)] == [110.5, 130.5, 142.5, 174.5])
need("smallest width with bound crossover >= 128 at N_T = 2^32: b >= 291 bits (37 bytes); at N_T = 2^44: "
     "b >= 303 bits (38 bytes); 40 bytes holds up to N_T = 2^61",
     (291 - 32 - 3) / 2 >= 128 > (290 - 32 - 3) / 2 and (303 - 44 - 3) / 2 >= 128 > (302 - 44 - 3) / 2
     and (320 - 61 - 3) / 2 >= 128 > (320 - 62 - 3) / 2)
need("SegWit witness programs are 2 to 40 bytes: a 48-byte program (revision 2's suggestion) cannot be encoded",
     not (2 <= 48 <= 40) and (2 <= 40 <= 40))

print("\n4. Classical bound of Theorem 1, revision 3 (log2 of each term)")
print("    eps_cl = m (q_s + 2 q_F + q_k + 64 q_c) 2^-n + 64 q_c N_e 2^-320 + q_T N_T' 2^-b + N_T'^2 2^-(b+1)")
print("             + (q_I + N_I)^2 2^-513 + N_A^3 2^-257 + (N_A K)^2 2^-(n+1),  m = 2, K = 2L + Lambda L + 3 <= 3072")
NE = 144 * (262_144 // 40)
K = max(2 * 1023 + 1023 + 3, 2 * 255 + 4 * 255 + 3)   # 1 + (L+1) + (Lambda L + 1) + L
BUDGETS = {"budget I  (N_A = 2^32, N_T' = 2^36, N_I = 2^40)": (32, 36, 40),
           "budget II (N_A = 2^40, N_T' = 2^44, N_I = 2^44)": (40, 44, 44)}
need(f"N_e = 144 x 6,553 = {NE:,} (2^{lg(NE):.2f}); K = {K}", NE == 943_632 and K == 3072)
need("revision 2's population (N_A = 2^40 addresses, N_T = 2^32 tree nodes) is inconsistent: each address has at "
     "least 3 tree nodes (leaf, B, root), so N_T >= 2^41.58", lg(3 * 2 ** 40) > 32)
for bname, (na, nt, ni) in BUDGETS.items():
    print(f"  {bname}")
    for nv, bits in ((32, 256), (40, 256), (40, 320)):
        n = 8 * nv
        for qlog in (64, 128):
            q = 2.0 ** qlog
            hide = 2 * (1 + 2 + 1 + 64) * q * 2.0 ** -n
            rec = 64 * q * NE * 2.0 ** -320
            tree = q * 2.0 ** nt * 2.0 ** -bits + 2.0 ** (2 * nt) * 2.0 ** -(bits + 1)
            intent = (q + 2.0 ** ni) ** 2 * 2.0 ** -513
            salt = 2.0 ** (3 * na - 257)
            coll = (2.0 ** na * K) ** 2 * 2.0 ** -(n + 1)
            tot = hide + rec + tree + intent + salt + coll
            own = hide + rec + intent + salt + coll
            print(f"    n = {n}, tree {bits}, q = 2^{qlog}: hiding {lg(hide):6.1f} records {lg(rec):6.1f} "
                  f"tree {lg(tree):6.1f} intents {lg(intent):6.1f} salt {lg(salt):6.1f} owner-coll {lg(coll):6.1f} "
                  f"| E2 own {lg(own):6.1f} total {lg(tot):6.1f}")
need("owner-owner intent term N_I^2 2^-513 at N_I = 2^44: 2^-425 (nonzero, negligible)", 2 * 44 - 513 == -425)
need("owner tree term N_T'^2 2^-257 at N_T' = 2^36: 2^-185; at 2^44: 2^-169 (review: about 2^-193 at its count)",
     2 * 36 - 257 == -185 and 2 * 44 - 257 == -169)
need("salt residual N_A^3 2^-257: 2^-161 at N_A = 2^32, 2^-137 at N_A = 2^40 (review: about 2^-137)",
     3 * 32 - 257 == -161 and 3 * 40 - 257 == -137)
need("at N_A = 2^40 the salt residual 2^-137 exceeds revision 2's 'E2 total at Q = 2^64' of 2^-163.1",
     3 * 40 - 257 > -163.1)

print("\n5. Theorem 2: release deadline (P, tier M, inclusion bound C, release tip t_rel)")
print("    spend valid at heights [(e+1)P + M, (e+2)P - 1] (V4); W2 allows t_rel in [(e+1)P + M - 1, (e+2)P - 2];")
print("    L2: a transaction broadcast at tip t that stays valid on (t, t + C] is in the chain by t + C;")
print("    adversary: omits the spend from every block unless L2 forces it.")
TIERS = (3, 6, 20, 50, 100)


def confirms(P, M, C, t, e=10):
    lo, hi = (e + 1) * P + M, (e + 2) * P - 1
    if all(lo <= h <= hi for h in range(t + 1, t + C + 1)):
        return True                     # L2 applies: included by t + C, inside the window
    return False                        # L2 does not apply: the adversary omits it until it expires


e = 10
P, M, C = 6, 3, 3
t_late = (e + 2) * P - 2
r2_hyp = C <= P - M and (e + 1) * P + M - 1 <= t_late <= (e + 2) * P - 2
need(f"COUNTEREXAMPLE (review item 3): P = 6, M = 3, C = 3, release at t = 6e + 10 = {t_late}: revision 2's "
     f"hypotheses hold (C <= P - M, W2 tip) and the spend expires", r2_hyp and not confirms(P, M, C, t_late))
need("same parameters, earliest release t = (e+1)P + M - 1 = 6e + 8: confirms",
     confirms(P, M, C, (e + 1) * P + M - 1))
cases = mism = bad_r2 = 0
for P in (6, 12, 36, 144):
    for M in TIERS:
        if M > P - 3:
            continue
        for C in range(1, P + 1):
            for t in range((e + 1) * P + M - 1, (e + 2) * P - 1):
                pred = t + C <= (e + 2) * P - 1
                ok = confirms(P, M, C, t)
                cases += 1
                mism += ok != pred
                if C <= P - M and not ok:
                    bad_r2 += 1
need(f"{cases:,} cases: confirms under the adversary iff t_rel + C <= (e+2)P - 1; {mism} mismatches", mism == 0)
need(f"revision 2's Theorem 2 (C <= P - M, any W2 tip) fails in {bad_r2:,} of those cases", bad_r2 > 0)
need("at the earliest release the deadline is exactly C <= P - M",
     all(((e + 1) * P + M - 1 + C <= (e + 2) * P - 1) == (C <= P - M)
         for P in (6, 12, 36, 144) for M in TIERS for C in range(1, P + 1)))

print("\n6. Groups: CP(max M) and an earlier lower-tier release at a member address (review item 7)")
P, Ma, Mmax = 12, 3, 6
e1 = 10
tip = (e1 + 1) * P + Ma - 1                 # an earlier single release at alpha (tier 3), earliest W2 tip
depth = Ma + 1                              # a fork removing M_alpha + 1 blocks reaches epoch e1
fork_h = tip - depth + 1
is_fork = fork_h <= (e1 + 1) * P - 1        # Fork(rho) for the alpha release
cp_max_ok = fork_h > tip - Mmax             # CP(Mmax) only requires agreement at heights <= tip - Mmax
need(f"P = 12, member tier 3, group max tier 6: a fork at height {fork_h} (depth {depth}) is Fork for the earlier "
     f"tier-3 release and is allowed by CP(6)", is_fork and cp_max_ok)

print("\nALL CHECKS PASS" if not fails else f"\n{len(fails)} CHECKS FAIL")
