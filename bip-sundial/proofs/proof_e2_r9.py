"""Checks for the round-9 main-theorem remarks: PROOF-E2.md revision 9 and PROOF-E2-QROM.md revision 7.

Run with `python3 -I proof_e2_r9.py` (standard library only). Output saved as proof_e2_r9.out.

  N1  Lemma C with targets T*(X) from creation bodies: at most N_e = P * 6,553 per field and 64 N_e per input for every
      allowed P, whatever the bodies hold; the classical and quantum record terms are those of revision 8.
  N2  The case split of PROOF-E2.md 4.3 step 6 on an exhaustive toy ledger (two heights, tiny bodies, valid and invalid,
      placeholders, alternative bodies under one header): without Fork every commitment a pointer can name is in T*;
      a false claimed owner inclusion makes the owner's pointer fail; a true one does not; Fork with the same header and
      another body is counted as Fork, and there the named commitment can lie outside T* (so Fork must not be narrowed
      to header divergence).
  N3  Premise R for the concrete leaf: an exact toy of the W9 process over a random root domain (candidates in order,
      self-test discards fixed by leaf data, duplicate rejection). The k-th accepted salt is uniform on the values
      outside the wallet's earlier ones, whatever the self-test pattern; accepted salts of different wallets are
      independent; the triple probability over setup-capped potential addresses is within C(N_A, 3) p^2.
  N4  The SH domain framings used by the root domain (SE2D/leaf), the WOTS computations (QFB/...), the wallet
      derivation (QW1/...) and E2 (SE2/...) are prefix-free, so these are disjoint parts of one oracle; the candidate
      root input (0xC8, P || R_fb) differs from every hash-path leaf input; a test vector with real SHAKE256.
  N5  The round-9 reviewer's figures: log2 B_E2(2^128) = -24.529242 / -16.530315 (single-chain AC D40), log2 B(1) about
      -161 / -137; Lemma W composed with delta_R = N_T'^2 2^-257 charged: -23.973593 / -15.974477, max log2 B(Q)/Q
      about -151.974 / -137.
  N6  The intent constant: 27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3 for every q >= 0, 64 pi^2 < 632, and every
      displayed D40 row is the same to four decimals with either constant.
  N7  The recovery rebasing attack with real hashes (single chain and two chains): a restored wallet that pairs an old
      address's secrets with a new birth epoch publishes a key computable from an earlier release; fresh secrets
      (premise DESC) or birth parameters in the derivation do not.
  N8  The two notes carry the round-9 changes in their bodies, and the corrected phrases are gone.
"""
import hashlib
import itertools
import math
import os
from decimal import Decimal, getcontext
from fractions import Fraction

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


L_MAX = 1023
K_ADDR = 3072
ORD_CAP = 6553
N_E = 144 * ORD_CAP
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}   # N_A, N_T', N_I
N_W_OF = {"I": p2(32), "II": p2(40)}


def b_ac1(bud, intent="632", nv=40, b=320):
    """Theorem 1-Q' (AC, one chain), Adv_fb excluded, as printed in PROOF-E2-QROM.md revision 7."""
    n = 8 * nv
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    eS = max(64 * m * L_MAX * p2(-n), NA * p2(-n))
    J = NA * p2(24) * L_MAX + NA * K_ADDR
    consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        if intent == "632":
            it = 632 * (Q + NI + 1) ** 3 * p2(-512)
        else:
            it = 27 * (Q + NI + 2) ** 3 * p2(-512)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
              + it + NT ** 2 * p2(-(b + 1)))
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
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


# ---------------------------------------------------------------- N1
def n1():
    print("N1  Lemma C with T*(X): counts per field and per input, record terms")
    ok = True
    for P in (6, 12, 36, 144):
        ne = P * ORD_CAP
        ok &= ne <= N_E
        print(f"    P = {P:3d}: at most {P} heights x {ORD_CAP} ordinals = {ne:,} targets per field")
    print(f"    N_e = {N_E:,} = 2^{math.log2(N_E):.4f}; 64 N_e = 2^{math.log2(64 * N_E):.4f}")
    ok &= math.log2(N_E) < 19.85 and math.log2(64 * N_E) < 25.85
    cl = 64 * 2.0 ** 128 * N_E * 2.0 ** -320
    print(f"    classical record term 64 q_c N_e 2^-320 at q = 2^128: 2^{math.log2(cl):.2f}")
    qt = 8 * (2.0 ** 128 + 1) ** 2 * 64 * N_E * 2.0 ** -320
    print(f"    quantum record term 8 (Q + 1)^2 64 N_e 2^-320 at Q = 2^128: 2^{math.log2(qt):.2f}")
    ok &= abs(math.log2(cl) + 166.15) < 0.01
    check("T* has at most N_e targets per field and 64 N_e per input; the record terms are revision 8's", ok)


# ---------------------------------------------------------------- N2
def n2():
    print("N2  4.3 step 6 on an exhaustive toy ledger (P = 2 heights, commitments in {0, 1}, 2 ordinals per valid body)")
    cap = 2
    vals = (0, 1)
    bodies = [()] + [tuple(x) for k in (1, 2, 3) for x in itertools.product(vals, repeat=k)]   # length 3 = invalid
    valid = [b for b in bodies if len(b) <= cap]
    creation_opts = bodies + [None]                       # None = header with no body created before tau_g
    final_opts = [("same", b) for b in valid] + [("other", b) for b in valid]   # C_inf block: valid by definition
    stats = dict(nofork=0, missing=0, ia_false_valid=0, ia_true_invalid=0, fork_body=0, fork_body_outside=0,
                 tstar_over=0)
    for cre in itertools.product(creation_opts, repeat=2):
        tstar = set()
        for h in range(2):
            if cre[h] is not None:
                for o, c in enumerate(cre[h][:cap]):          # ordinals below the cap only
                    tstar.add((h, o, c))
        if len(tstar) > 2 * cap:
            stats["tstar_over"] += 1
        for fin in itertools.product(final_opts, repeat=2):
            agree = [cre[h] is not None and fin[h][0] == "same" and fin[h][1] == cre[h] for h in range(2)]
            fork = not all(agree)
            # every commitment a pointer (h_r, ord) can name in C_inf
            named = [(h, o, c) for h in range(2) for o, c in enumerate(fin[h][1])]
            if not fork:
                stats["nofork"] += 1
                stats["missing"] += sum(1 for x in named if x not in tstar)
                # the signer's claim: owner record c_o at (h_r, ord); true iff the creation body holds it there
                for h_r, o, c_o in itertools.product(range(2), range(cap), vals):
                    body = cre[h_r]
                    claim_true = o < len(body) and body[o] == c_o
                    owner_valid = o < len(fin[h_r][1]) and fin[h_r][1][o] == c_o     # V3 + V7 in C_inf
                    if not claim_true and owner_valid:
                        stats["ia_false_valid"] += 1
                    if claim_true and not owner_valid:
                        stats["ia_true_invalid"] += 1
            else:
                for h in range(2):
                    if cre[h] is not None and fin[h][0] == "same" and fin[h][1] != cre[h]:
                        stats["fork_body"] += 1
                        if any((h, o, c) not in tstar for o, c in enumerate(fin[h][1])):
                            stats["fork_body_outside"] += 1
                        break
    print(f"    runs without Fork: {stats['nofork']:,}; named commitments outside T*: {stats['missing']}; "
          f"|T*| above P x cap: {stats['tstar_over']}")
    print(f"    false claimed inclusion with a valid owner pointer: {stats['ia_false_valid']}; "
          f"true claim with an invalid pointer: {stats['ia_true_invalid']}")
    print(f"    Fork by a different body under the checked header: {stats['fork_body']:,} runs, "
          f"of which a named commitment lies outside T*: {stats['fork_body_outside']:,}")
    check("without Fork every commitment a pointer can name in C_inf is in T* (case B1), and |T*| <= P x cap",
          stats["missing"] == 0 and stats["tstar_over"] == 0 and stats["nofork"] > 0)
    check("without Fork a false claimed owner inclusion makes the owner's pointer fail, and a true one never does",
          stats["ia_false_valid"] == 0 and stats["ia_true_invalid"] == 0)
    check("the same header with another body is Fork, and there the named commitment can lie outside T* "
          "(so Fork cannot be narrowed to header divergence without content binding)",
          stats["fork_body"] > 0 and stats["fork_body_outside"] > 0)


# ---------------------------------------------------------------- N3
def w9_accept(salts, selftest_ok, cap):
    """W9 on one wallet: candidates in order, skip failed self-tests, reject a salt repeating an accepted one."""
    acc = []
    for s, ok in zip(salts, selftest_ok):
        if len(acc) == cap:
            break
        if not ok or s in acc:
            continue
        acc.append(s)
    return tuple(acc)


def n3():
    print("N3  premise R for the F3 leaf: exact W9 process over a random root domain (salt space S = 8)")
    S = 8
    cand = 4
    cap = 2
    patterns = [(True, True, True, True), (True, False, True, True), (False, True, False, True)]
    ok_uniform = True
    for pat in patterns:
        # distribution of (first, second) accepted salts over all S^cand root-domain values (distinct inputs: iid)
        joint = {}
        tot = 0
        for salts in itertools.product(range(S), repeat=cand):
            a = w9_accept(salts, pat, cap)
            if len(a) == cap:
                joint[a] = joint.get(a, 0) + 1
                tot += 1
        first = {}
        for (x, y), c in joint.items():
            first[x] = first.get(x, 0) + c
        cond_ok = all(Fraction(joint.get((x, y), 0), first[x]) == Fraction(1, S - 1)
                      for x in range(S) for y in range(S) if y != x)
        marg2 = {}
        for (x, y), c in joint.items():
            marg2[y] = marg2.get(y, 0) + c
        marg_ok = all(Fraction(marg2[v], tot) == Fraction(1, S) for v in range(S))
        ok_uniform &= cond_ok and marg_ok and all(Fraction(first[v], tot) == Fraction(1, S) for v in range(S))
        print(f"    self-test pattern {''.join('1' if t else '0' for t in pat)}: given the first accepted salt, the second "
              f"is uniform on the other {S - 1}: {cond_ok}; each accepted salt exactly uniform: {marg_ok}")
    check("the k-th accepted salt is uniform outside the earlier ones (sampling without replacement), "
          "whatever the self-test pattern", ok_uniform)
    # three wallets with caps 2 (N_A = 6 potential addresses), independent root-domain values per wallet
    per_wallet = {}
    pat = patterns[1]
    for salts in itertools.product(range(S), repeat=cand):
        a = w9_accept(salts, pat, cap)
        if len(a) == cap:
            per_wallet[a] = per_wallet.get(a, 0) + 1
    tot = sum(per_wallet.values())
    hit = Fraction(0)
    for w in itertools.product(per_wallet.items(), repeat=3):
        vals = [x for (pair, _) in w for x in pair]
        if any(vals.count(v) >= 3 for v in set(vals)):
            hit += Fraction(w[0][1] * w[1][1] * w[2][1], tot ** 3)
    p = Fraction(1, S - cap + 1)
    bound = math.comb(6, 3) * p ** 2
    print(f"    3 wallets x cap 2, Pr[some salt at three potential addresses] = {hit} (= {float(hit):.4f}) "
          f"<= C(6,3) p^2 = {bound} (= {float(bound):.4f}), p = 1/(S - cap + 1)")
    trip = Fraction(1, S ** 2)
    print(f"    one fixed triple of potential addresses in three wallets: Pr[equal salts] = {trip} exactly (independent, "
          f"uniform marginals)")
    check("triples over setup-capped potential addresses stay within C(N_A, 3) p^2", hit <= bound)


# ---------------------------------------------------------------- N4
def sh(d, m, n):
    db = d.encode()
    return hashlib.shake_256(bytes([len(db)]) + db + m).digest(n)


DOMAINS = ["SE2D/leaf", "SE2D/branch", "QFB/chain", "QFB/pk", "QFB/node", "QFB/msg", "QW1/root", "QW1/e2addr",
           "QW1/fbpub", "QW1/fbsk", "QW1/mldsa", "QW1/backup", "SE2/addr", "SE2/ftop", "SE2/gtop", "SE2/f", "SE2/g",
           "SE2/key", "SE2/rec", "SE2/intent"]


def leaf40(v, s):
    assert len(s) < 253
    return sh("SE2D/leaf", bytes([v, len(s)]) + s, 40)


def n4():
    print("N4  domain separation of the root domain and the candidate root input")
    fr = [bytes([len(d)]) + d.encode() for d in DOMAINS]
    pf = all(not b.startswith(a) for a, b in itertools.permutations(fr, 2))
    print(f"    {len(DOMAINS)} SH framings byte(len(d)) || d, pairwise prefix-free: {pf}")
    check("the SE2D/leaf root domain, the QFB WOTS domains, the QW1 derivation domains and the SE2 domains are disjoint "
          "parts of one oracle", pf)
    P = bytes(range(32))
    R_fb = bytes(range(32, 72))
    cand_in = bytes([0xC8, 72]) + P + R_fb
    hp2 = bytes([0xC6, 84])                  # hash-path leaf, two chains, n_v = 40: script of 2 n_v + 4 bytes
    hp1 = bytes([0xC6, 44])                  # one chain: n_v + 4 bytes
    B = leaf40(0xC8, P + R_fb)
    print(f"    candidate input byte(0xC8) || compact_size(72) || P || R_fb: {len(cand_in)} bytes; "
          f"B = Leaf40(0xC8, 00..47) = {B.hex()[:16]}...{B.hex()[-16:]}; sigma = {B[:16].hex()}")
    ok = cand_in[:2] != hp2 and cand_in[:2] != hp1 and len(B) == 40
    check("a candidate root input never equals a hash-path leaf input (leaf version 0xC8 against 0xC6)", ok)


# ---------------------------------------------------------------- N5
def eps_seed(s, k_in, NW):
    return D(NW) * (p2(-s) + p2(-k_in))


def delta_seed(s, k_in, NW):
    return D(NW) ** 2 * (p2(-(s + 1)) + p2(-(k_in + 1)))


def n5():
    print("N5  the round-9 reviewer's figures (single-chain AC D40, Adv_fb symbolic, set to 0 here)")
    want = {"I": (-24.529242, -16.530315), "II": None}
    vals = {}
    for bud in ("I", "II"):
        B = b_ac1(bud)
        vals[bud] = (lg(B(p2(128))), lg(B(1)))
        print(f"    budget {bud:2}: log2 B_E2(2^128) = {vals[bud][0]:.6f}; log2 B_E2(1) = {vals[bud][1]:.3f}")
    check("log2 B_E2(2^128) = -24.529242 (I) and -16.530315 (II); log2 B(1) about -161 and -137",
          abs(vals["I"][0] - want["I"][0]) < 5e-7 and abs(vals["II"][0] - want["I"][1]) < 5e-7
          and abs(vals["I"][1] + 161) < 0.01 and abs(vals["II"][1] + 137) < 0.01)
    comp = {}
    for bud in ("I", "II"):
        NA, NT, NI = BUDGETS[bud]
        dR = NT ** 2 * p2(-257)
        es, de = eps_seed(320, 320, N_W_OF[bud]), delta_seed(320, 320, N_W_OF[bud])
        Be = b_ac1(bud)

        def B(Q, Be=Be, dR=dR, es=es, de=de):
            return ((Be(Q) + dR).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
        mx, cv = per_query(B)
        comp[bud] = (lg(B(p2(128))), mx, cv)
        print(f"    budget {bud:2}: Lemma W composed, delta_R = N_T'^2 2^-257 = 2^{lg(dR):.0f} charged, s = k_in = 320: "
              f"log2 at 2^128 = {comp[bud][0]:.6f}; max log2 B(Q)/Q = {mx:.3f}")
    check("composed: -23.973593 (I), -15.974477 (II) at 2^128; max log2 B(Q)/Q about -151.974 / -137; criterion met",
          abs(comp["I"][0] + 23.973593) < 5e-7 and abs(comp["II"][0] + 15.974477) < 5e-7
          and abs(comp["I"][1] + 151.974) < 5e-4 and abs(comp["II"][1] + 137.0) < 5e-4
          and comp["I"][2] and comp["II"][2])


# ---------------------------------------------------------------- N6
def n6():
    print("N6  the intent constant: 632 (q + 1)^3 kept as conservative")
    ok = all(27 * (q + 2) ** 3 <= 216 * (q + 1) ** 3 < 632 * (q + 1) ** 3 for q in range(0, 100000))
    # for large q the ratio 27 (q+2)^3 / (632 (q+1)^3) decreases towards 27/632
    ok &= 27 * 8 < 632
    print(f"    27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3 for q in [0, 1e5) and asymptotically; 64 pi^2 = "
          f"{64 * math.pi ** 2:.4f}")
    check("27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3 and 64 pi^2 < 632", ok and 64 * math.pi ** 2 < 632)
    same = True
    for bud in ("I", "II"):
        a, b = b_ac1(bud, "632"), b_ac1(bud, "27")
        va, vb = lg(a(p2(128))), lg(b(p2(128)))
        ca, cb = crossover(a), crossover(b)
        same &= abs(va - vb) < 5e-5 and abs(ca - cb) < 5e-5
        print(f"    budget {bud:2}: at 2^128 2^{va:.4f} (632) / 2^{vb:.4f} (27 (q+2)^3); crossover 2^{ca:.4f} / 2^{cb:.4f}")
    check("the single-chain AC D40 rows are the same to four decimals with either constant", same)


# ---------------------------------------------------------------- N7
def le24(x):
    return x.to_bytes(3, "little")


def be32(x):
    return x.to_bytes(4, "big")


def chains(t, sigma, L, two_chains):
    N = L                                   # Lambda = 1
    g = [None] * (N + 1)
    g[N] = sh("SE2/gtop", t + sigma, 40)
    for q in range(N, 0, -1):
        g[q - 1] = sh("SE2/g", g[q] + sigma + be32(q), 40)
    f = None
    if two_chains:
        f = [None] * (L + 1)
        f[0] = sh("SE2/ftop", t + sigma, 40)
        for i in range(L):
            f[i + 1] = sh("SE2/f", f[i] + sigma + be32(i), 40)
    return f, g


def key(sigma, e, f_i, g_q):
    return sh("SE2/key", sigma + le24(e) + (f_i if f_i is not None else b"") + g_q, 40)


def n7():
    print("N7  recovery rebasing with real hashes (n_v = 40, Lambda = 1, L = 8)")
    L = 8
    sigma = bytes(range(100, 116))
    t = sh("SE2/addr", b"wallet-seed-toy" + bytes([0]) + (5).to_bytes(4, "little"), 40)
    ok = True
    for two in (False, True):
        f, g = chains(t, sigma, L, two)
        e0_old = 100
        # an old release at index 0, level 0: (f_0, g_1) with two chains, g_1 with one chain
        pub_f0 = f[0] if two else None
        pub_g1 = g[1]
        e0_new = 200                              # the restored wallet rebases the same t, B, sigma to a new birth epoch
        owner_key = key(sigma, e0_new + 0, f[0] if two else None, g[1])
        attacker = key(sigma, e0_new + 0, pub_f0, pub_g1)
        rebased = owner_key == attacker
        # premise DESC: a fresh secret for the new address
        t2 = sh("SE2/addr", b"wallet-seed-toy" + bytes([0]) + (6).to_bytes(4, "little"), 40)
        f2, g2 = chains(t2, sigma, L, two)
        fresh = key(sigma, e0_new, f2[0] if two else None, g2[1]) != attacker
        # birth parameters in the derivation (the alternative, not adopted): t depends on e_0
        t3 = sh("SE2/addr", b"wallet-seed-toy" + bytes([0]) + (5).to_bytes(4, "little") + le24(e0_new), 40)
        f3, g3 = chains(t3, sigma, L, two)
        birth = key(sigma, e0_new, f3[0] if two else None, g3[1]) != attacker
        ok &= rebased and fresh and birth
        print(f"    {'two chains' if two else 'one chain '}: old e_0 = {e0_old}, release at index 0 exposes "
              f"{'f_0, g_1' if two else 'g_1'}; rebased to e_0' = {e0_new}: attacker computes the new key: {rebased}; "
              f"fresh secret (DESC): {fresh}; birth epoch in the derivation: {birth}")
    check("rebasing exposes the new address's first key; a fresh secret or a birth-bound derivation does not", ok)


# ---------------------------------------------------------------- N8
def norm(t):
    return " ".join(t.split())


def n8():
    print("N8  the two notes carry the round-9 changes")
    here = os.path.dirname(os.path.abspath(__file__))
    main = norm(open(os.path.join(here, "PROOF-E2.md"), encoding="utf-8").read().split("\n## 13. Revision 2")[0])
    qrom = norm(open(os.path.join(here, "PROOF-E2-QROM.md"), encoding="utf-8").read().split("\n## 13. Revision 2")[0])
    need = {
        "main": (main, ["T*(X)", "creation body", "Premise DESC", "B = Leaf40(0xC8, P || R_fb)", "sampling without replacement",
                        "sum of the setup caps", "Fork is not narrowed", "kept as a conservative bound",
                        "Theorem 7 and its section 3.2", "REVIEW-R9.md", "-24.529242", "-16.530315", "-23.973593",
                        "proof_e2_r9.out"]),
        "qrom": (qrom, ["T*(X)", "creation bodies", "Premise DESC", "Leaf40(0xC8, P || R_fb)", "sampling without replacement",
                        "arXiv v3 preprint", "subscribers only", "kept as a conservative bound", "REVIEW-R9.md"]),
    }
    gone = {
        "main": (main, ["its **target set** is the set of commitments in the blocks of V(tau_g)",
                        "which is what Zhandry's published collision proof gives for a domain larger than twice the range",
                        "from Zhandry's published collision proof for a domain larger than twice the range",
                        "published proof gives C' (q + 2)^3 / N with C' = 8 pi^2 / 3 only for a domain of at most twice",
                        "the candidate's own leaf data and the wallet's own coins",
                        "is fixed by w's secrets and differs from every other wallet's inputs",
                        "Then R is a commitment of V(tau_g) at a height of epoch e"]),
        "qrom": (qrom, ["round-8 review proposed is what the published proof gives for M <= 2N",
                        "which that proof gives only for a domain of at most twice the range",
                        "the commitments in View(tau_g(a)) at heights",
                        "H(X) is a commitment of View(tau_g) at a height of epoch e"]),
    }
    miss = [(k, p) for k, (t, ps) in need.items() for p in ps if norm(p) not in t]
    stale = [(k, p) for k, (t, ps) in gone.items() for p in ps if norm(p) in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("every round-9 change is in the body of the note it concerns and no corrected phrase remains",
          not miss and not stale)


if __name__ == "__main__":
    n1()
    n2()
    n3()
    n4()
    n5()
    n6()
    n7()
    n8()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
