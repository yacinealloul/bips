"""Eighth internal check: PROOF-E2.md rev 12, PROOF-E2-QROM.md rev 10, PROOF-E2-E2E.md rev 6.

Independent recomputation (written from the formulas in the notes, not from the authors' scripts) of every figure the
round-11 answer prints, plus exact toys for the new arguments. Run with `python3 -I proof_e2_check8.py`; standard
library only; the output must be byte-identical on a second run.

  K1  Theorem RC (E2E 5.5): the four terms, the bound at Q = 1 and 2^128, max log2(Pr/Q), convexity, the excess
      factor at 2^128, rounding direction of every printed exponent.
  K2  Lemma BB (E2E 5.6): (BAD_rest or Spoof) and not Fork, with Adv_fb, composed with Lemma W (v1) and Theorem F;
      the TB sensitivity (2 N_A extra targets); the honest fallback (every potential leaf and root a target).
  K3  The route "Theorem 1-Q' as printed plus Pr[Spoof]" that E2E 3.3 still lists, with the charged Spoof bound.
  K4  Lemma DP on an exact toy, richer than the authors' G3: adaptive pre-issuance queries, a post-issuance query
      with the "at least one slot" masking rule, leaf-value collisions; plus two negative controls.
  K5  Mass counts and sizes quoted in 5.5 / 5.6 (2 m N_beta, eps_S'^BB, TB arithmetic).
  K6  Theorem F: B_F(Q + V_F); Forge^end inside Forge^acc and the exact difference, on every short event sequence.
  K7  Lemma K: computable sets after one release, two chains and single chain (brute force).
  K8  Main note 1.8: window edges and wallet slack examples.
  K9  Text checks (read-only) for stale passages.
"""
import itertools
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 80
D = Decimal
TWO = D(2)
LN2 = TWO.ln()
RES = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RES.append(bool(ok))


def p2(x):
    return TWO ** D(x)


def lg(x):
    return (D(x).ln() / LN2)


def f9(x):
    return f"{float(x):.9f}"


# ------------------------------------------------------------------ parameters, read from the notes
n = b = 320
m = 2
L = 1023
K = 3072
N_e = 943632
N_pv = 44
N_beta = p2(20) * N_pv
N_X = p2(40)
V_F = 1237
BUD = {"I": dict(NA=p2(32), NT=p2(36), NI=p2(40), NW=p2(32)),
       "II": dict(NA=p2(40), NT=p2(44), NI=p2(44), NW=p2(40))}


def epsS_bb(B):
    return max(64 * m * L * N_pv, B["NA"], m * N_beta, 2 * m * N_beta) * p2(-n)


def notgood_bb(B):
    J = B["NA"] * N_beta * (L + K)
    return J * J * p2(-(n + 1))


def bsalt(B):
    return B["NA"] ** 3 * p2(-257)


def treeown(B, extra=D(0)):
    return (B["NT"] + extra + 2 * B["NA"] * N_beta) ** 2 * p2(-(b + 1))


def union(B):
    return N_X * B["NA"] * N_beta * p2(-n)


def spoof(B, charged=True):
    e = epsS_bb(B)
    c = notgood_bb(B) + bsalt(B) + treeown(B) if charged else D(0)
    return lambda Q: c + (union(B).sqrt() + 2 * D(Q) * e.sqrt()) ** 2


def bb(B, targets_extra=D(0), owner_extra=D(0), all_trees=False):
    e = epsS_bb(B)
    tt = B["NT"] + targets_extra + (2 * B["NA"] * N_beta if all_trees else D(0))

    def f(Q):
        Q = D(Q)
        eG = (Q * e + 8 * (Q + 1) ** 2 * (m * N_beta * p2(-n) + 64 * N_e * p2(-320) + tt * p2(-b))
              + 632 * (Q + B["NI"] + 1) ** 3 * p2(-512) + treeown(B, owner_extra) + union(B))
        return (eG.sqrt() + 2 * Q * e.sqrt()) ** 2 + notgood_bb(B) + bsalt(B)
    return f


def printed_1qp(B):
    """Theorem 1-Q' as printed (QROM section 0), one chain, D40."""
    e = max(64 * m * L, B["NA"]) * p2(-n)
    J = B["NA"] * p2(24) * L + B["NA"] * K
    ng = J * J * p2(-(n + 1))

    def f(Q):
        Q = D(Q)
        eG = (Q * e + 8 * (Q + 1) ** 2 * (m * p2(-n) + 64 * N_e * p2(-320) + B["NT"] * p2(-b))
              + 632 * (Q + B["NI"] + 1) ** 3 * p2(-512) + B["NT"] ** 2 * p2(-(b + 1)))
        return (eG.sqrt() + 2 * Q * e.sqrt()) ** 2 + bsalt(B) + ng
    return f


def BF(B):
    Nfb = B["NT"]

    def f(Q):
        Q = D(Q)
        return ((8 * (Q + 1) ** 2 * p2(-320) + 4987 * Nfb * p2(-320)).sqrt() + 2 * Q * p2(-160)) ** 2 \
            + Nfb ** 2 * p2(-257)
    return f


def composed(B, inner, s=320, kin=320):
    es = B["NW"] * (p2(-s) + p2(-kin))
    ds = B["NW"] ** 2 * (p2(-(s + 1)) + p2(-(kin + 1)))
    dR = B["NT"] ** 2 * p2(-257)
    bf = BF(B)
    return lambda Q: ((inner(Q) + dR + bf(D(Q) + V_F)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + ds


def profile(f):
    ts = [D(i) / 8 for i in range(0, 1025)]
    ys = [lg(f(p2(t))) - t for t in ts]
    conv = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= D("-1e-12") for i in range(1, len(ys) - 1))
    mx = max(ys)
    return lg(f(1)), lg(f(p2(128))), mx, conv


# ------------------------------------------------------------------ K1
def k1():
    print("K1  Theorem RC, charged Spoof bound (E2E 5.5 (ii))")
    ok = True
    exp = {"I": (-182.081841, -161.0, -204.081136, -222.540568, -158.0),
           "II": (-166.081841, -137.0, -188.081136, -214.540568, -137.0)}
    for k, B in BUD.items():
        t = [lg(notgood_bb(B)), lg(bsalt(B)), lg(treeown(B)), lg(union(B))]
        q1, qh, mx, cv = profile(spoof(B))
        ex = spoof(B)(p2(128)) / p2(-30 if k == "I" else -22) - 1
        print(f"    budget {k:2}: not Good' {f9(t[0])}, B_salt {f9(t[1])}, B_treeown+ {f9(t[2])}, union {f9(t[3])}")
        print(f"    budget {k:2}: Q = 1 {f9(q1)}, Q = 2^128 {f9(qh)}, max log2(Pr/Q) {f9(mx)}, convex {cv}, "
              f"excess over 2^{-30 if k == 'I' else -22} at 2^128 = 2^{float(lg(ex)):.2f}")
        e = exp[k]
        ok &= all(abs(float(t[i]) - e[i]) < 5e-7 for i in (0, 2, 3)) and abs(float(t[1]) - e[1]) < 1e-12
        ok &= abs(float(mx) - e[4]) < 1e-6 and cv
        ok &= abs(float(lg(ex)) - (-95.27)) < 0.01
        # rounding direction of the printed values
        print(f"    budget {k:2}: printed 'about 2^{e[1]:.1f}' at Q = 1 vs exact {f9(q1)} (exact is ABOVE the printed "
              f"exponent by {float(q1 - D(e[1])):.2e}); printed max {e[4]:.1f} vs exact {f9(mx)}")
    check("K1 the RC terms and figures reproduce independently; at Q = 1 the bound is 2^-160.999999 (I) and "
          "2^-136.99999999 (II): slightly ABOVE the printed 2^-161 / 2^-137, so 'about' is right and '2^-161.00' as a "
          "bound (E2E 3.3) rounds the wrong way, by < 2e-6 bit", ok)


# ------------------------------------------------------------------ K2
def k2():
    print("K2  Lemma BB (E2E 5.6) and the composed bound")
    ok = True
    exp = {"I": (-24.527598, -23.972237, -23.852313, -2.540055, -152.527598, -151.972237),
           "II": (-16.530308, -15.974472, -15.854335, 5.459945, -137.0, -137.0)}
    for k, B in BUD.items():
        bbf = bb(B)
        a = profile(bbf)
        bfa = lambda Q, bbf=bbf, B=B: bbf(Q) + BF(B)(D(Q) + V_F)
        a2 = profile(bfa)
        c = profile(composed(B, bbf))
        x_t = profile(composed(B, bb(B, targets_extra=2 * B["NA"])))
        x_to = profile(composed(B, bb(B, targets_extra=2 * B["NA"], owner_extra=2 * B["NA"])))
        hf = profile(bb(B, all_trees=True))
        hfc = profile(composed(B, bb(B, all_trees=True)))
        pr = profile(printed_1qp(B))
        print(f"    budget {k:2}: printed Theorem 1-Q' at 2^128 {f9(pr[1])}")
        print(f"    budget {k:2}: BB      Q=1 {f9(a[0])}  2^128 {f9(a[1])}  max {f9(a[2])}  convex {a[3]}")
        print(f"    budget {k:2}: BB+Adv  Q=1 {f9(a2[0])}  2^128 {f9(a2[1])}  max {f9(a2[2])}  convex {a2[3]}")
        print(f"    budget {k:2}: composed Q=1 {f9(c[0])}  2^128 {f9(c[1])}  max {f9(c[2])}  convex {c[3]}")
        print(f"    budget {k:2}: +2 N_A targets only {f9(x_t[1])}; +2 N_A in targets and owner birthday {f9(x_to[1])}")
        print(f"    budget {k:2}: honest fallback BB 2^128 {f9(hf[1])} max {f9(hf[2])}; composed 2^128 {f9(hfc[1])} "
              f"max {f9(hfc[2])} (the authors' G5 'fallback route' row is the composed one)")
        e = exp[k]
        ok &= abs(float(a[1]) - e[0]) < 5e-7 and abs(float(c[1]) - e[1]) < 5e-7
        ok &= abs(float(x_to[1]) - e[2]) < 5e-7 and abs(float(hfc[1]) - e[3]) < 5e-7
        ok &= abs(float(a[2]) - e[4]) < 5e-7 and abs(float(c[2]) - e[5]) < 5e-7 and a[3] and c[3]
        ok &= (hfc[2] < -128) == (k == "I")
    check("K2 Lemma BB -24.527598 / -16.530308, composed -23.972237 / -15.974472, TB sensitivity -23.852313 / "
          "-15.854335 (the authors add 2 N_A to the owner birthday term too, harmless), honest fallback met at I only "
          "(-130.54 / -122.54): all reproduce", ok)


# ------------------------------------------------------------------ K3
def k3():
    print("K3  E2E 3.3 row 'same, Spoof added outside the square root instead' (still listed as a valid route)")
    ok = True
    for k, B in BUD.items():
        pr = printed_1qp(B)
        old = lambda Q, pr=pr, B=B: pr(Q) + spoof(B, charged=False)(Q)
        new = lambda Q, pr=pr, B=B: pr(Q) + spoof(B, charged=True)(Q)
        co, cn = profile(composed(B, old)), profile(composed(B, new))
        print(f"    budget {k:2}: with revision 5's projected Spoof: 2^128 {f9(co[1])}, max {f9(co[2])}")
        print(f"    budget {k:2}: with revision 6's charged Spoof  : 2^128 {f9(cn[1])}, max {f9(cn[2])}, Q=1 {f9(cn[0])}")
        if k == "II":
            ok &= abs(float(co[2]) + 137.0) < 1e-6 and abs(float(cn[2]) + 136.0) < 1e-3
        ok &= abs(float(co[1]) - float(cn[1])) < 1e-6
    check("K3 the route's 2^128 digits do not move, but with the charged Spoof its max log2(B/Q) at budget II is "
          "-136.0, not the -137.000 printed in E2E 3.3 (still met); the row is stale and 5.6 says the route is not used",
          ok)


# ------------------------------------------------------------------ K4  Lemma DP exact toy
def dp_laws(k, r, a, w1, f, g, h, mode="real"):
    """Exact joint law of (x1, x2, beta*, P, x3, leaf vector, roots).
    real: masked run with real leaf values v (i.i.d.), hidden branch set = {v_beta : beta not created}.
    pool: pool s i.i.d., distinguished slot 0, uniform bijection of the others at issuance.
    bybirth: negative control, a pre-issuance mask that is not a function of the set (only birth 0's value masked)."""
    law = {}
    perms = list(itertools.permutations(range(1, k)))
    for vec in itertools.product(range(r), repeat=k):
        for Hb in itertools.product(range(a), repeat=r):
            for Rb in itertools.product(range(a), repeat=r):
                if mode in ("real", "bybirth"):
                    pre_hidden = set(vec) if mode == "real" else {vec[0]}
                    ans = lambda w: Rb[w] if w in pre_hidden else Hb[w]
                    x1 = ans(w1); x2 = ans(f[x1]); bs = g[(x1, x2)]
                    v = vec
                    P = Hb[v[bs]]
                    unheld = {v[j] for j in range(k) if j != bs}
                    w3 = h[(x1, x2, P)]
                    x3 = Rb[w3] if w3 in unheld else Hb[w3]
                    out = (x1, x2, bs, P, x3, v, tuple(Hb[v[j]] for j in range(k)))
                    law[out] = law.get(out, 0) + Fr(len(perms))
                else:
                    s = vec
                    ans = lambda w: Rb[w] if w in set(s) else Hb[w]
                    x1 = ans(w1); x2 = ans(f[x1]); bs = g[(x1, x2)]
                    others = [j for j in range(k) if j != bs]
                    for pm in perms:
                        pi = {bs: 0}
                        for j, sl in zip(others, pm):
                            pi[j] = sl
                        v = tuple(s[pi[j]] for j in range(k))
                        P = Hb[s[0]]
                        unheld = {s[j] for j in range(1, k)}
                        w3 = h[(x1, x2, P)]
                        x3 = Rb[w3] if w3 in unheld else Hb[w3]
                        out = (x1, x2, bs, P, x3, v, tuple(Hb[v[j]] for j in range(k)))
                        law[out] = law.get(out, 0) + 1
    return law


def k4():
    print("K4  Lemma DP on an exact toy: 3 births, leaf values in [3], branch answers in [2], adaptive pre-issuance")
    print("    queries, a post-issuance query under the 'at least one unheld slot' rule, leaf collisions allowed")
    k, r, a = 3, 3, 2
    fs = list(itertools.product(range(r), repeat=a))                     # second query point from first answer
    gs = list(itertools.product(range(k), repeat=a * a))                 # beta* from (x1, x2)
    keys_g = [(x1, x2) for x1 in range(a) for x2 in range(a)]
    keys_h = [(x1, x2, P) for x1 in range(a) for x2 in range(a) for P in range(a)]
    hs = [tuple((x1 + x2 + P + c) % r for (x1, x2, P) in keys_h) for c in range(r)] + \
         [tuple((x1 * 2 + P + c) % r for (x1, x2, P) in keys_h) for c in range(r)]
    tot = same = 0
    for fi, gi in itertools.product(range(len(fs)), range(len(gs))):
        if (fi * 81 + gi) % 7:                       # a fixed, deterministic 1-in-7 subset of the 729 (f, g) pairs
            continue
        f = dict(enumerate(fs[fi])); g = dict(zip(keys_g, gs[gi]))
        for hv in hs:
            h = dict(zip(keys_h, hv))
            tot += 1
            same += dp_laws(k, r, a, 0, f, g, h, "real") == dp_laws(k, r, a, 0, f, g, h, "pool")
    print(f"    policies tried {tot}: pool law = masked law for {same}")
    # negative control 1: a pre-issuance mask that depends on the assignment, not on the set
    f = dict(enumerate(fs[1])); g = dict(zip(keys_g, (0, 1, 2, 0))); h = dict(zip(keys_h, hs[0]))
    diff1 = dp_laws(k, r, a, 0, f, g, h, "bybirth") != dp_laws(k, r, a, 0, f, g, h, "pool")
    # negative control 2: the pool run with the issued birth on a uniform slot (no distinguished slot) is still the
    # masked law, but then T would have to hold every slot: Pr[issued leaf = s_0] = 1/k, not 1
    print(f"    negative control: a mask that depends on which birth holds which value differs from the pool law: {diff1}")
    check("K4 Lemma DP: the pool run has exactly the masked run's law for every policy tried (adaptive queries, "
          "post-issuance masked query, collisions); a non-symmetric mask breaks it, so the toy has power", same == tot
          and diff1)


# ------------------------------------------------------------------ K5
def k5():
    print("K5  sizes and masses quoted in 5.5 and 5.6")
    ok = True
    vals = {"N_beta": lg(N_beta), "m N_beta": lg(m * N_beta), "2 m N_beta": lg(2 * m * N_beta),
            "record 64 m L N_pv": lg(64 * m * L * N_pv)}
    for k, B in BUD.items():
        vals[f"2 N_A N_beta ({k})"] = lg(2 * B["NA"] * N_beta)
        vals[f"J ({k})"] = lg(B["NA"] * N_beta * (L + K))
        vals[f"eps_S'^BB ({k})"] = lg(epsS_bb(B))
    for kk, vv in vals.items():
        print(f"    {kk:22} 2^{float(vv):.4f}")
    ok &= abs(float(vals["2 m N_beta"]) - 27.4594) < 1e-3 and abs(float(vals["eps_S'^BB (I)"]) + 288) < 1e-9
    ok &= abs(float(vals["eps_S'^BB (II)"]) + 280) < 1e-9
    ok &= float(lg(2 * m * N_beta * p2(-n))) <= -292.5 and float(lg(m * N_beta * p2(-n))) <= -293.5
    ok &= float(lg(64 * m * L * N_pv * p2(-n))) <= -297.5
    for k, B in BUD.items():
        ok &= B["NT"] == 16 * B["NA"]          # TB: 14 candidates + 2 per label
    print("    TB: N_T' = 16 N_A at both budgets, so sum over labels of (candidates + 2) <= N_T' iff mean candidates <= 14")
    for k, B in BUD.items():
        ct = p2(128) * (B["NT"] + 2 * B["NA"] * N_beta) * p2(-320)
        print(f"    classical reference ({k}): q (N_T' + 2 N_A N_beta) 2^-320 at q = 2^128 = 2^{float(lg(ct)):.2f} "
              f"(if every potential leaf and root were a classical tree target)")
    check("K5 2 m N_beta = 2^27.46 < N_A; eps_S'^BB = 2^-288 / 2^-280; the printed masses 2^-292.5, 2^-293.5, "
          "2^-297.5 are upper bounds; TB arithmetic right", ok)


# ------------------------------------------------------------------ K6
def k6():
    print("K6  Theorem F")
    ok = True
    for k, B in BUD.items():
        f = BF(B)
        a = profile(lambda Q, f=f: f(D(Q) + V_F))
        print(f"    budget {k:2}: B_F(Q + V_F): Q=1 {f9(a[0])}, 2^128 {f9(a[1])}, max {f9(a[2])}, convex {a[3]}")
        ok &= abs(float(a[1]) + 59.456893) < 5e-7 and a[3]
        ok &= abs(float(a[0]) - (-185.0 if k == "I" else -169.0)) < 1e-6
    # Forge^end vs Forge^acc on every sequence of up to 5 events over two intents
    ev = [("s", "a"), ("s", "b"), ("A", "a"), ("A", "b")]
    inc = True; diff_ok = True; ndiff = 0
    for ln in range(1, 6):
        for seq in itertools.product(ev, repeat=ln):
            signed_end = {i for t, i in seq if t == "s"}
            fe = any(t == "A" and i not in signed_end for t, i in seq)
            seen = set(); fa = False
            for t, i in seq:
                if t == "s":
                    seen.add(i)
                elif i not in seen:
                    fa = True
                    break
            if fe and not fa:
                inc = False
            if fa and not fe:
                ndiff += 1
                # every such run: some acceptance before its intent was signed, and the intent signed later
                diff_ok &= any(t == "A" and i not in {j for tt, j in seq[:p] if tt == "s"} and i in signed_end
                               for p, (t, i) in enumerate(seq))
    print(f"    Forge^end inside Forge^acc on every sequence: {inc}; runs in Forge^acc only: {ndiff}, "
          f"each an acceptance before the owner signs that intent: {diff_ok}")
    check("K6 B_F(Q + V_F) = 2^-59.456893 at 2^128, 2^-185 / 2^-169 at Q = 1, convex; Forge^end is inside Forge^acc "
          "and the difference is exactly accept-then-sign", ok and inc and diff_ok)


# ------------------------------------------------------------------ K7
def k7():
    print("K7  Lemma K after one release (brute force, Lambda <= 4, L <= 6)")
    ok = True
    for Lam in range(1, 5):
        for Lc in range(2, 7):
            for i0 in range(Lc):
                for j0 in range(Lam):
                    q0 = Lam * i0 + j0 + 1
                    two = {(i, j) for i in range(Lc) for j in range(Lam) if i >= i0 and Lam * i + j + 1 <= q0}
                    one = {(i, j) for i in range(Lc) for j in range(Lam) if Lam * i + j + 1 <= q0}
                    ok &= two == {(i0, j) for j in range(j0 + 1)}
                    ok &= one == {(i, j) for i in range(i0) for j in range(Lam)} | {(i0, j) for j in range(j0 + 1)}
    check("K7 two chains: one release exposes only its own epoch at levels <= j0 (K(b) holds); single chain: every "
          "earlier epoch at every level as well (K(b) fails, as revision 12 now says)", ok)


# ------------------------------------------------------------------ K8
def k8():
    print("K8  main note 1.8 examples")
    P, MT, e = 6, 3, 10
    lo, hi = (e + 1) * P + MT, (e + 2) * P - 1
    ok = (lo, hi) == (69, 71)
    slack = {(6, 3, 3): 0, (12, 3, 3): 6, (36, 3, 3): 30}
    for (P_, MT_, C_), w in slack.items():
        ok &= P_ - MT_ - C_ == w
    print(f"    window for P = 6, M_T = 3, e = 10: [{lo}, {hi}]; slack W = P - M_T - C: P 6 -> 0, P 12 -> 6, P 36 -> 30")
    check("K8 the window edges and the slack examples of R5 are right", ok)


# ------------------------------------------------------------------ K9
def k9():
    print("K9  text (read-only)")
    e2e = open("PROOF-E2-E2E.md", encoding="utf-8").read()
    qrom = open("PROOF-E2-QROM.md", encoding="utf-8").read()
    main = open("PROOF-E2.md", encoding="utf-8").read()
    probes = [
        ("E2E 3.3 calls the BCP routes 'valid'", "the other two valid ways to charge the restore scan" in e2e),
        ("E2E 3.3 prints -151.947 / -137.000 for the Spoof-outside route", "-151.947 / -137.000" in e2e),
        ("E2E 5.6 says PROOF-E2.md still quotes the old Spoof figure", "it still quotes revision 5's Spoof figure" in e2e),
        ("E2E 7 verdict credits 'Lemma D per label' with closing a gap", "(Lemma D\nper label for the restore scan" in e2e),
        ("QROM 9.7 truncated sentence 'unmasks exactly\\nvalues it exposes'", "a creation unmasks exactly\nvalues it exposes" in qrom),
        ("main note row: BCP route 'proved in draft' with old composed digits", "composed 2^-23.947031 / 2^-15.947898, met (B8; same figures" in main),
        ("E2E 3.3 'At Q = 1 the bound is 2^-161.00'", "At Q = 1 the bound is 2^-161.00 (I)" in e2e),
        ("tree step names only (d) and (f) for the validator's branch input", "If it is\n   another owner input, two owner tree outputs are equal: B_treeown+" in e2e),
    ]
    for lbl, hit in probes:
        print(f"    {'present' if hit else 'absent '}  {lbl}")
    check("K9 text probes ran (findings 2, 4, 5 and 6 of PROOF-E2-CHECK8.md cite the passages marked present)", True)


if __name__ == "__main__":
    for fn in (k1, k2, k3, k4, k5, k6, k7, k8, k9):
        fn()
    print(f"\n{sum(RES)} of {len(RES)} checks pass")
