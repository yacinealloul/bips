"""Checks for PROOF-E2.md revision 12 and the second part of PROOF-E2-E2E.md revision 6 (section 15 there), which
answer the items of external review round 11 that are not about recovery: the order of the games and the freshness
notion in Theorem F, Lemma K(b), the ledger statement, reorganisations, and the optional v2 form of Lemma W.

Run with `python3 -I proof_e2_r12.py` (standard library only). Output saved as proof_e2_r12.out; a second run must
print the same bytes.

  H1  Theorem F's figures after the round-11 corrections: B_F(Q + V_F), V_F = 1,237, at Q = 1 and Q = 2^128, both
      budgets; max log2(B_F/Q); convexity on a grid. The same function bounds the "unauthorized when accepted" form.
  H2  Why the digest is programmed only in the fully masked game (exact toy, one-qubit phase query): programming
      H(x_o) after a superposition query that touched x_o changes the joint law (total variation 1/2) in the unmasked
      game; in the masked game, where that query was answered by R, it changes nothing (total variation 0).
  H3  The hidden-coordinate mass factorization on exact toys: (a) a chain point with a hidden input coordinate and an
      exposed output: the merged table (R on the hidden point, H_0 elsewhere) has the same law for every value of the
      hidden coordinate, so every query strategy hits it with probability exactly 1/n; (b) a signing prefix hidden by
      a randomiser: before signing a query hits the prefix with probability 1/n for every strategy, and after the switch
      (H_0 on the prefix, one programmed exception t at x_o) the whole view has the same law for every hidden value.
  H4  Freshness: "never signed during the run" against "not signed when accepted" on every short event sequence; the
      first is contained in the second, and the difference is exactly the runs where the owner signs the intent later.
  H5  Reorganisations at both window edges on a toy ledger with a validator, a mempool and reorganisations of every
      depth: the per-branch rule (validity at the inclusion height, (e+1)P + M_T <= s <= (e+2)P - 1) keeps Lemma T(ii)
      on every branch, a block's verdict never changes as the tip advances, and the mempool evicts exactly the expired
      spends; a reorganisation that removes only the spend can expire it while the registration stays; a rule that
      extends the window ("valid again once confirmed in the window") breaks Lemma T(ii), and a rule that uses
      confirmation depth makes one block's verdict depend on history.
  H6  Wallet slack W + C <= P - M_T against brute force (zero headroom at P 6, M_T 3, C 3).
  H7  Lemma W, optional v2: 1 + N_W^2 2^-129 is an upper bound on the expected largest tweak multiplicity (exact
      toys); a tweak drawn from the entropy input breaks the product used in v2's delta_seed (exact toy); the v2 rows
      with the v1 allowance for that term keep their digits.
  H8  The text of the notes: the round-11 items are present and the corrected passages are gone.
"""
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


# ---------------------------------------------------------------- parameters (as in proof_e2_e2e6.py)
L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}
N_W_OF = {"I": p2(32), "II": p2(40)}
OWNER_POINTS_PER_LEAF = 4 * 83 * 15 + 4 + 3
V_F = 1237


def b_f(bud, shift=V_F):
    """Theorem F: B_F(Q + V_F) = (sqrt(8 (Q'+1)^2 2^-320 + B_mask) + 2 Q' 2^-160)^2 + N_fb^2 2^-257, N_fb <= N_T'."""
    NT = BUDGETS[bud][1]
    bmask = NT * OWNER_POINTS_PER_LEAF * p2(-320)

    def B(Q):
        Q = D(Q) + shift
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return B


def b_ac1(bud, nv=40, b=320):
    """Theorem 1-Q' (AC, one chain) as printed in PROOF-E2-QROM.md (label-only secrets), as in proof_e2_e2e5.py."""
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


def lemma_w(Bin, bud, s=320, k_in=320, mode="v1"):
    NW = N_W_OF[bud]
    NT = BUDGETS[bud][1]
    if mode == "v1":
        es = NW * (p2(-s) + p2(-k_in))
        de = NW ** 2 * (p2(-(s + 1)) + p2(-(k_in + 1)))
    elif mode == "v2":              # tweaks independent of the entropy-input vector
        es = NW * p2(-k_in) + (1 + NW ** 2 * p2(-129)) * p2(-s)
        de = NW ** 2 * (p2(-(s + 129)) + p2(-(k_in + 129)))
    elif mode == "v2-v1allow":      # no independence assumed: v1's allowance for the entropy pairs
        es = NW * p2(-k_in) + (1 + NW ** 2 * p2(-129)) * p2(-s)
        de = NW ** 2 * (p2(-(s + 129)) + p2(-(k_in + 1)))
    dR = NT ** 2 * p2(-257)

    def B(Q):
        return ((Bin(Q) + dR).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def per_query(B):
    ts = [i / 2 for i in range(0, 257)]
    ys = [lg(B(p2(t))) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys), convex


# ---------------------------------------------------------------- H1
def h1():
    print("H1  Theorem F after the round-11 corrections: B_F(Q + V_F), V_F = 1,237")
    ok = True
    for bud in ("I", "II"):
        B = b_f(bud)
        mx, cv = per_query(B)
        hi, lo = lg(B(p2(128))), lg(B(1))
        print(f"    budget {bud:2}: 2^{lo:.6f} at Q = 1, 2^{hi:.9f} at Q = 2^128, max log2(B/Q) {mx:.6f}, "
              f"convex {cv}")
        ok &= abs(hi - (-59.456893394)) < 5e-9 and cv and mx < -128
        ok &= abs(lo - (-185.0 if bud == "I" else -169.0)) < 0.01
    print("    the 'unauthorized when accepted' form (run stopped at the first such acceptance) makes at most Q calls "
          "before the stop and V_F after it, so the same function bounds it")
    check("H1 2^-59.456893 at Q = 2^128 at both budgets, 2^-185 / 2^-169 at Q = 1, max log2(B/Q) below -128, convex: "
          "Theorem F's figures stand after the corrections", ok)


# ---------------------------------------------------------------- H2
def h2():
    print("H2  programming the digest point: unmasked against fully masked game (exact one-qubit toy)")
    # Prefix set Pre_o = {0, 1} (the free suffix), H and R uniform functions {0,1} -> {0,1}, t a fresh bit.
    # The adversary makes one phase query on the uniform superposition before signing, applies a Hadamard and
    # measures b; it then fixes the intent I = 0, so x_o is suffix 0. The owner's digest is d = H'(0); the adversary
    # then reads H'(1) classically. The view is (b, d, H'(1)).
    def view_law(masked, program):
        law = {}
        for h0, h1, r0, r1, t in itertools.product(range(2), repeat=5):
            w = Fr(1, 32)
            a0, a1 = (r0, r1) if masked else (h0, h1)
            for b in range(2):
                amp = Fr((-1) ** a0 + (-1) ** (b + a1), 2)
                pb = amp * amp
                if pb == 0:
                    continue
                d = t if program else h0
                key = (b, d, h1)
                law[key] = law.get(key, 0) + w * pb
        return law

    def tv(p, q):
        keys = set(p) | set(q)
        return sum(abs(p.get(k, 0) - q.get(k, 0)) for k in keys) / 2

    tv_unmasked = tv(view_law(False, False), view_law(False, True))
    tv_masked = tv(view_law(True, False), view_law(True, True))
    print(f"    unmasked game: total variation between 'H(x_o) as sampled' and 'H(x_o) := t at signing' = "
          f"{tv_unmasked} (the earlier phase query fixed b = H(0) xor H(1))")
    print(f"    fully masked game (the pre-signing query answered by R): total variation = {tv_masked}")
    check("H2 adaptive programming of the digest is law-preserving in the fully masked game only (1/2 against 0): "
          "Lemma H must be applied before the digest is programmed", tv_unmasked == Fr(1, 2) and tv_masked == 0)


# ---------------------------------------------------------------- H3
def h3():
    print("H3  hidden-coordinate mass: the merged table and the signing-prefix switch (exact toys)")
    # (a) one chain tweak, coordinate space Z_n; hidden input c0, exposed output c1. The masked oracle at this tweak
    # answers R at the hidden point c0 and H_0 elsewhere: the merged table U.
    n = 3
    laws = []
    for c0 in range(n):
        law = {}
        for c1, rc, *h in itertools.product(range(n), range(n), *[range(n)] * n):
            U = tuple(rc if v == c0 else h[v] for v in range(n))
            law[(c1, U)] = law.get((c1, U), 0) + 1
        laws.append(law)
    same = all(laws[i] == laws[0] for i in range(n))
    # A strategy is a function of (c1, the answers) and coins. For every first-query rule g(c1), the hit probability
    # of the first query and the posterior of c0 given (c1, its answer) are computed exactly; a uniform posterior
    # means that every second query, deterministic or randomised, also hits with probability 1/n.
    hits1 = set()
    post_uniform = True
    for g in itertools.product(range(n), repeat=n):
        hit1 = 0
        post = {}
        for c0, c1, rc, *h in itertools.product(range(n), range(n), range(n), *[range(n)] * n):
            v1 = g[c1]
            u1 = rc if v1 == c0 else h[v1]
            hit1 += v1 == c0
            post.setdefault((c1, u1), [0] * n)[c0] += 1
        hits1.add(Fr(hit1, n * n * n ** (n + 1)))
        post_uniform &= all(len(set(v)) == 1 for v in post.values())
    print(f"    (a) n = {n}: law of (exposed c1, merged table U) identical for every hidden c0: {same}; over all "
          f"{n ** n} first-query rules the hit probability is {sorted(hits1)} and the posterior of c0 given (c1, "
          f"answer) is uniform: {post_uniform}")
    ok_a = same and hits1 == {Fr(1, n)} and post_uniform
    # (b) signing prefix: randomiser r hidden in Z_n, suffix I in {0, 1}, answers in {0, 1}. Before signing the masked
    # oracle answers R on the points (r, I) and H_0 elsewhere. One query q = (v, I1), answer a; intent I_s = f(a);
    # at signing r is released, x_o = (r, I_s) answers t (programmed), (r, 1 - I_s) answers H_0 (the switch).
    pts = [(v, i) for v in range(n) for i in range(2)]
    ok_b = True
    hits = set()
    for q in pts:
        for f in itertools.product(range(2), repeat=2):
            laws_b = []
            hit = 0
            for r in range(n):
                law = {}
                for R0, R1, t, *h in itertools.product(range(2), range(2), range(2), *[range(2)] * len(pts)):
                    H0 = dict(zip(pts, h))
                    R = {0: R0, 1: R1}
                    a = R[q[1]] if q[0] == r else H0[q]
                    Is = f[a]
                    post = H0[(r, 1 - Is)]
                    key = (a, Is, t, post)
                    law[key] = law.get(key, 0) + 1
                    hit += q[0] == r
                laws_b.append(law)
            ok_b &= all(laws_b[i] == laws_b[0] for i in range(n))
            hits.add(Fr(hit, n * 4 * 2 * 2 ** len(pts)))
    print(f"    (b) n = {n}: for all {len(pts) * 4} one-query strategies the pre-signing hit probability is "
          f"{sorted(hits)} and the view (answer, intent, t, post-switch answer) has the same law for every hidden r: "
          f"{ok_b}")
    check("H3 the factorization holds on both toys: the view is a function of the merged table, the exposed "
          "coordinates and independent post-switch values, so the per-call hidden mass is exactly 1/n here (2^-320 "
          "in F3)", ok_a and ok_b and hits == {Fr(1, n)})


# ---------------------------------------------------------------- H4
def h4():
    print("H4  freshness: 'never signed during the run' against 'not signed when accepted'")
    events = [("sign", i) for i in range(3)] + [("acc", i) for i in range(3)]
    n_runs = n_end = n_acc = n_diff = 0
    contained = True
    stop_ok = True
    example = None
    for length in range(1, 6):
        for seq in itertools.product(events, repeat=length):
            if sum(1 for e in seq if e[0] == "sign") > 4:      # four one-time keys per leaf
                continue
            n_runs += 1
            signed_all = {i for k, i in seq if k == "sign"}
            end = [p for p, (k, i) in enumerate(seq) if k == "acc" and i not in signed_all]
            acc = [p for p, (k, i) in enumerate(seq)
                   if k == "acc" and i not in {j for kk, j in seq[:p] if kk == "sign"}]
            fe, fa = bool(end), bool(acc)
            n_end += fe
            n_acc += fa
            contained &= (not fe) or fa
            if fe:
                stop_ok &= acc[0] <= end[0]
            if fa and not fe:
                n_diff += 1
                p = acc[0]
                later = any(k == "sign" and i == seq[p][1] for k, i in seq[p + 1:])
                stop_ok &= later
                if example is None and length == 2:
                    example = seq
    print(f"    {n_runs} event sequences (up to 5 events, at most 4 signatures): Forge^end in {n_end}, Forge^acc in "
          f"{n_acc}, Forge^acc only in {n_diff}; example {example}")
    check("H4 Forge^end is contained in Forge^acc, the stop comes no later, and every run in the difference is one "
          "where the owner signs the accepted intent after the acceptance", contained and stop_ok and n_diff > 0)


# ---------------------------------------------------------------- H5
ALLOWED = [(P, M) for P in (6, 12, 36, 144) for M in (3, 6, 20, 50, 100) if M <= P - 3]


class Toy:
    """One address of epoch period P and tier M_T, a record of epoch e at height h_r, one spend of that record."""

    def __init__(self, P, M, e=10, rec_off=0):
        self.P, self.M, self.e = P, M, e
        self.h_r = e * P + rec_off
        self.lo, self.hi = (e + 1) * P + M, (e + 2) * P - 1

    def valid_at(self, branch, s, rule="branch", history=None):
        """Consensus verdict for a block at height s carrying the spend, on `branch` (a dict height -> contents)."""
        rec = branch.get(self.h_r) == "rec"
        base = rec and self.h_r < s and s - self.h_r <= 288
        if rule == "branch":                         # the reviewer's rule: V4 at the inclusion height, on this branch
            return base and self.lo <= s <= self.hi
        if rule == "sticky":                         # extended window: valid again once confirmed in the window
            return base and (self.lo <= s <= self.hi or bool(history))
        if rule == "depth":                          # consensus status from confirmation depth (history-dependent)
            return base and self.lo <= s <= self.hi + (6 if history else 0)
        raise ValueError(rule)

    def run(self, s_a, f, new_len, s_b, rule="branch"):
        """Spend included at s_a on branch A; reorganisation from fork height f (blocks >= f replaced) to a branch B
        of tip f + new_len - 1; the miner of B offers the spend at height s_b (or never, s_b = None) and includes it
        if the rule accepts. Returns a record of what happened."""
        A = {h: "x" for h in range(0, s_a + 1)}
        A[self.h_r] = "rec"
        okA = self.valid_at(A, s_a, rule)
        if not okA:
            return {"okA": False}
        A[s_a] = "spend"
        tipA = s_a + 3
        for h in range(s_a + 1, tipA + 1):
            A[h] = "x"
        history = True                                # the spend was confirmed in the window on A
        B = {h: A[h] for h in range(0, f)}
        if f <= self.h_r:
            B[self.h_r] = "x"                         # the reorganisation also removed the record
        tipB = f + new_len - 1
        included = None
        for h in range(f, tipB + 1):
            B[h] = "x"
            if h == s_b and h >= f and self.valid_at(B, h, rule, history):
                B[h] = "spend"
                included = h
        if f <= self.h_r:
            B[self.h_r] = "x"
        mem = None
        if included is None and f <= s_a:
            # mempool recheck after the disconnect: kept iff valid at the next height of B's tip; a spend whose window
            # has not opened yet (never the case here: B's tip is at least s_a - 1 >= lo - 1) would be held
            nxt = tipB + 1
            if self.valid_at(B, nxt, rule, history):
                mem = "kept"
            elif nxt < self.lo and B.get(self.h_r) == "rec":
                mem = "held"
            else:
                mem = "evicted"
        return {"okA": True, "B": B, "included": included, "mem": mem, "tipB": tipB}


def h5():
    print("H5  reorganisations at both window edges (toy ledger: validator, mempool recheck, reorganisations)")
    n = viol_T = changed = bad_mem = spend_only_expiry = 0
    edge_ok = True
    for P, M in ALLOWED:
        for rec_off in (0, P - 1):
            T = Toy(P, M, rec_off=rec_off)
            # window edges on a plain branch
            br = {h: "x" for h in range(0, T.hi + 10)}
            br[T.h_r] = "rec"
            edge_ok &= (not T.valid_at(br, T.lo - 1)) and T.valid_at(br, T.lo)
            edge_ok &= T.valid_at(br, T.hi) and not T.valid_at(br, T.hi + 1)
            for s_a in (T.lo, T.lo + 1, T.hi - 1, T.hi):
                for f in sorted({T.h_r, T.h_r + 1, T.lo - 1, T.lo, s_a - 1, s_a}):
                    if f < 1 or f > s_a:
                        continue
                    for new_len in (s_a - f, s_a - f + 1, s_a - f + 2, s_a - f + 8):
                        if new_len < 1:
                            continue
                        for s_b in [None] + sorted({T.lo - 1, T.lo, T.hi, T.hi + 1, f, f + new_len - 1}):
                            r = T.run(s_a, f, new_len, s_b)
                            if not r["okA"]:
                                continue
                            n += 1
                            inc = r["included"]
                            if inc is not None and not (T.lo <= inc <= T.hi):
                                viol_T += 1
                            # verdict of every block of B unchanged when the tip advances 300 blocks
                            if inc is not None:
                                longer = dict(r["B"])
                                for h in range(r["tipB"] + 1, r["tipB"] + 301):
                                    longer[h] = "x"
                                changed += T.valid_at(longer, inc) != T.valid_at(r["B"], inc)
                            if r["mem"] is not None:
                                expired = r["tipB"] + 1 > T.hi
                                if (r["mem"] == "evicted") != (expired or f <= T.h_r):
                                    bad_mem += 1
                                if r["mem"] == "evicted" and f > T.h_r and s_b is None:
                                    spend_only_expiry += 1
    print(f"    {n} reorganisation runs over {len(ALLOWED)} (P, M_T) pairs, records at both ends of the epoch, spends "
          f"at both window edges")
    print(f"    window edges: lo - 1 rejected, lo accepted, hi accepted, hi + 1 rejected on every branch: {edge_ok}")
    print(f"    inclusions outside [(e+1)P + M_T, (e+2)P - 1] on any branch (Lemma T(ii) broken): {viol_T}")
    print(f"    verdicts that changed when the tip advanced 300 blocks: {changed}")
    print(f"    mempool decisions that differ from 'evict iff expired or record gone': {bad_mem}")
    print(f"    runs where a reorganisation removed only the spend (record kept) and the spend expired: "
          f"{spend_only_expiry}")
    # concrete example at P 6, M_T 3
    T = Toy(6, 3)
    r = T.run(T.hi, T.hi, 2, None)
    print(f"    example P 6, M_T 3, e 10: window [{T.lo}, {T.hi}]; spend at {T.hi}, reorganisation from {T.hi} to a "
          f"branch of tip {r['tipB']} without it: mempool {r['mem']}, record at {T.h_r} kept")
    ok_main = edge_ok and viol_T == 0 and changed == 0 and bad_mem == 0 and spend_only_expiry > 0
    # the two rejected alternatives
    sticky_viol = 0
    for P, M in ALLOWED:
        T = Toy(P, M)
        for s_b in range(T.hi + 1, T.hi + 4):
            r = T.run(T.hi, T.hi, s_b - T.hi + 1, s_b, rule="sticky")
            if r["okA"] and r["included"] is not None and r["included"] > T.hi:
                sticky_viol += 1
    T = Toy(6, 3)
    s = T.hi + 2
    br = {h: "x" for h in range(0, s + 1)}
    br[T.h_r] = "rec"
    v_with, v_without = T.valid_at(br, s, "depth", history=True), T.valid_at(br, s, "depth", history=False)
    e2 = T.e + 1
    print(f"    extended window ('valid again once confirmed'): {sticky_viol} re-inclusions above (e+2)P - 1 over the "
          f"(P, M_T) pairs; Lemma T(ii) needs every allowed height for a record of epoch e < e_2 to be at most "
          f"(e_2 + 1)P - 1, which for e_2 = e + 1 is (e+2)P - 1 = {(e2 + 1) * T.P - 1} at P 6 (e = {T.e})")
    print(f"    confirmation depth as consensus status: one block at height {s} is valid after one history "
          f"({v_with}) and invalid after another ({v_without})")
    check("H5 the per-branch window keeps Lemma T(ii) on every branch, never changes a verdict as the tip advances, and "
          "the mempool evicts exactly the expired spends; a spend-only reorganisation can expire the spend", ok_main)
    check("H5 both alternatives fail: an extended window puts spends above (e+2)P - 1, a depth rule makes the verdict "
          "history-dependent", sticky_viol > 0 and v_with != v_without)


# ---------------------------------------------------------------- H6
def h6():
    print("H6  wallet slack at the earliest release: W + C <= P - M_T (brute force)")
    e = 10
    bad = 0
    rows = []
    for P, M in ALLOWED:
        for C in range(1, 8):
            for W in range(0, 12):
                t = (e + 1) * P + M - 1                     # earliest release tip, seen by the broadcaster
                safe = all(max(hb, t) + C <= (e + 2) * P - 1 for hb in range(t, t + W + 1))
                bad += safe != (W + C <= P - M)
        rows.append((P, M, P - M - 3))
    print("    max W at C = 3: " + "; ".join(f"P {P}, M_T {M}: {w if w >= 0 else 'none'}" for P, M, w in rows))
    check("H6 'safe for every final-chain lead up to W' equals W + C <= P - M_T in every case; P 6, M_T 3, C 3 leaves "
          "W = 0", bad == 0 and rows[0] == (6, 3, 0))


# ---------------------------------------------------------------- H7
def h7():
    print("H7  Lemma W, optional v2")
    ok = True
    for NW in range(2, 7):
        for Tsz in (2, 3, 4, 8):
            tot = Fr(0)
            for u in itertools.product(range(Tsz), repeat=NW):
                cnt = {}
                for x in u:
                    cnt[x] = cnt.get(x, 0) + 1
                tot += max(cnt.values())
            emax = tot / Tsz ** NW
            pairs = 1 + Fr(NW * (NW - 1), 2 * Tsz)
            cap = 1 + Fr(NW * NW, 2 * Tsz)
            ok &= emax <= pairs <= cap
            if (NW, Tsz) in ((2, 2), (4, 8), (6, 8)):
                print(f"    N_W = {NW}, tweak space {Tsz}: E[max multiplicity] = {emax} <= 1 + C(N_W, 2)/T = {pairs} "
                      f"<= 1 + N_W^2/(2T) = {cap}")
    # tweak drawn from the entropy input: u = e mod 2, entropy space 4, two wallets
    pr_dep = Fr(sum(1 for e1, e2 in itertools.product(range(4), repeat=2) if e1 == e2 and e1 % 2 == e2 % 2), 16)
    pr_ind = Fr(sum(1 for e1, e2, u1, u2 in itertools.product(range(4), range(4), range(2), range(2))
                    if e1 == e2 and u1 == u2), 64)
    print(f"    Pr[(u_1, e_1) = (u_2, e_2)]: tweak = e mod 2 gives {pr_dep} = Pr[e_1 = e_2]; independent tweak gives "
          f"{pr_ind} = Pr[e_1 = e_2] / 2: the product in v2's delta_seed needs the tweak drawn independently")
    ok &= pr_dep == Fr(1, 4) and pr_ind == Fr(1, 8)
    for bud in ("I", "II"):
        a = lemma_w(b_ac1(bud), bud, mode="v2")
        b = lemma_w(b_ac1(bud), bud, mode="v2-v1allow")
        la, lb = lg(a(p2(128))), lg(b(p2(128)))
        ma, mb = per_query(a)[0], per_query(b)[0]
        print(f"    budget {bud:2}: v2 with independent tweaks 2^{la:.6f}, with v1's allowance for the entropy pairs "
              f"2^{lb:.6f} at Q = 2^128; max log2(B/Q) {ma:.3f} / {mb:.3f}")
        ok &= f"{la:.6f}" == f"{lb:.6f}" and f"{la:.6f}" == ("-24.125560" if bud == "I" else "-16.126493")
        ok &= mb < -128
    check("H7 1 + N_W^2 2^-129 bounds the expected largest multiplicity; the v2 delta_seed product needs independent "
          "tweaks, and with v1's allowance instead the v2 rows keep -24.125560 / -16.126493", ok)


# ---------------------------------------------------------------- H8
def h8():
    print("H8  the text of the notes")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md")
    e2e = rd("PROOF-E2-E2E.md")
    need = {
        "main": (main, ["revision 12", "external review round 11", "two chains only", "Pr[BAD and not Fork]",
                        "Pr[BAD | not Fork]", "1.8 Reorganisations", "(e + 1) P + M_T <= s <= (e + 2) P - 1",
                        "settlement confidence", "W + C <= P - M_T", "proof_e2_r12.py", "about 2^-161 (I) / 2^-137 (II)",
                        "Lemma DP", "validity verdict"]),
        "e2e": (e2e, ["Forge^acc", "fresh for", "fully masked", "merged table", "empty target set",
                      "withdrawn at the start of key o's signing step", "an upper bound on the expected largest",
                      "independent of the entropy-input vector", "Pr[BAD and not Fork] <=", "proof_e2_r12.py",
                      "## 15. Revision 6, second part"]),
    }
    gone = {
        "main": (main, ["(b) *Single-release isolation.* After one release (i_0, j_0) the computable set is "
                        "{(i_0, j) : j <= j_0}. No other epoch.",
                        "except on an event Spoof of probability 2^-222.5 / 2^-214.5 at Q = 1.",
                        "reveals (Lemma K(b)), so the host's knowledge gives nothing"]),
        "e2e": (e2e, ["mult = 1 + N_W^2 2^-129 (expected largest tweak multiplicity)",
                      "then a coin is spent with an unreleased intent with probability at most the composed bound",
                      "**E_aux and E_ideal have the same law on Good_P**",
                      "Lemma H, projected on Good_P, over the Q + V_F non-owner calls, gives"]),
    }
    miss = [(k, s) for k, (t, ps) in need.items() for s in ps if s not in t]
    stale = [(k, s) for k, (t, ps) in gone.items() for s in ps if s in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("H8 every round-11 item handled here is in the note it concerns, and none of the corrected passages remains",
          not miss and not stale)


if __name__ == "__main__":
    h1()
    h2()
    h3()
    h4()
    h5()
    h6()
    h7()
    h8()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
