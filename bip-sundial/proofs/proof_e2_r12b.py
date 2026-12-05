"""Answers to the eighth internal check (PROOF-E2-CHECK8.md): figures and exact toys.

Made with PROOF-E2.md revision 12, PROOF-E2-QROM.md revision 10 and PROOF-E2-E2E.md revision 6 (third part,
section 16 there). Run with `python3 -I -B proof_e2_r12b.py`; standard library only; the output must be
byte-identical on a second run.

  P1  Finding 5: the exact values behind every exponent printed at Q = 1 and every printed max log2(B/Q) at
      budget II (Spoof, Lemma BB, the composed bound, revision 4's composed row, Theorem 1-Q' as printed), and the
      rounding direction of each.
  P2  Finding 4: the two routes through Lemma BCP (Spoof added outside the square root; the slot coupling with leaf
      mass 2 N_A), recomputed with revision 6's charged Spoof bound.
  P3  Finding 7: the classical row. (a) revision 4's design (the printed 2^-137.0 total, label-only secrets, no
      scan); (b) a conservative classical re-count for RC0 with a restore scan (every potential leaf and root a tree
      target, J with N_beta, the per-call hidden mass N_A 2^-n, the Spoof union); (c) the quantum composed bound,
      which also bounds classical adversaries.
  P4  Findings 1 and 2: on an exact toy (one label, three births, leaf values in [3], branch answers in [2], adaptive
      pre-issuance queries, a post-issuance query, collisions allowed) the masked run with real leaf values M and the
      pool run give the same joint law to the transcript, the issuance record, the leaf vector, the roots AND the
      hidden branch set at every call, written in M as {v_beta : beta not created} and in the pool run as the unheld
      slots; so the per-call mass and every event Lemma H's right-hand side needs can be evaluated in either run.
      The case of finding 2 (an unheld slot repeating the issued value keeps the issued branch input masked) has the
      same probability in both runs and occurs only on a leaf collision. A control that masks by birth fails.
  P5  Text probes: the stale passages of check 8 are gone and the repairs are present in the three notes.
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
    return D(x).ln() / LN2


def f9(x):
    return f"{float(x):.9f}"


# ------------------------------------------------------------------ parameters (PROOF-E2-E2E.md sections 1, 5.5, 5.6)
n = b = 320
m = 2
L = 1023
K = 3072
N_e = 144 * 6553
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


def treeown(B):
    return (B["NT"] + 2 * B["NA"] * N_beta) ** 2 * p2(-(b + 1))


def union(B):
    return N_X * B["NA"] * N_beta * p2(-n)


def spoof(B, charged=True):
    e = epsS_bb(B)
    c = notgood_bb(B) + bsalt(B) + treeown(B) if charged else D(0)
    return lambda Q: c + (union(B).sqrt() + 2 * D(Q) * e.sqrt()) ** 2


def bb(B):
    e = epsS_bb(B)

    def f(Q):
        Q = D(Q)
        eG = (Q * e + 8 * (Q + 1) ** 2 * (m * N_beta * p2(-n) + 64 * N_e * p2(-320) + B["NT"] * p2(-b))
              + 632 * (Q + B["NI"] + 1) ** 3 * p2(-512) + treeown(B) + union(B))
        return (eG.sqrt() + 2 * Q * e.sqrt()) ** 2 + notgood_bb(B) + bsalt(B)
    return f


def printed_1qp(B):
    e = max(64 * m * L, B["NA"]) * p2(-n)
    J = B["NA"] * p2(24) * L + B["NA"] * K
    ng = J * J * p2(-(n + 1))

    def f(Q):
        Q = D(Q)
        eG = (Q * e + 8 * (Q + 1) ** 2 * (m * p2(-n) + 64 * N_e * p2(-320) + B["NT"] * p2(-b))
              + 632 * (Q + B["NI"] + 1) ** 3 * p2(-512) + B["NT"] ** 2 * p2(-(b + 1)))
        return (eG.sqrt() + 2 * Q * e.sqrt()) ** 2 + bsalt(B) + ng
    return f


def slot_coupling(B):
    """The slot coupling of a draft of revision 5 (leaf mass 2 N_A), Spoof's union inside eps_G'."""
    e = max(64 * m * L * p2(-n), 2 * B["NA"] * p2(-n), (m + m * N_beta) * p2(-n), N_beta * p2(-n))
    J = B["NA"] * p2(24) * L + B["NA"] * K
    consts = bsalt(B) + J ** 2 * p2(-(n + 1))

    def f(Q):
        Q = D(Q)
        eG = (Q * e + 8 * (Q + 1) ** 2 * (m * p2(-n) + 64 * N_e * p2(-320) + B["NT"] * p2(-b))
              + 632 * (Q + B["NI"] + 1) ** 3 * p2(-512) + B["NT"] ** 2 * p2(-(b + 1)) + union(B))
        return (eG.sqrt() + 2 * Q * e.sqrt()) ** 2 + consts
    return f


def BF(B):
    Nfb = B["NT"]

    def f(Q):
        Q = D(Q)
        return ((8 * (Q + 1) ** 2 * p2(-320) + 4987 * Nfb * p2(-320)).sqrt() + 2 * Q * p2(-160)) ** 2 \
            + Nfb ** 2 * p2(-257)
    return f


def composed(B, inner, s=320, kin=320, fb=True):
    es = B["NW"] * (p2(-s) + p2(-kin))
    ds = B["NW"] ** 2 * (p2(-(s + 1)) + p2(-(kin + 1)))
    dR = B["NT"] ** 2 * p2(-257)
    bf = BF(B) if fb else (lambda Q: D(0))
    return lambda Q: ((inner(Q) + dR + bf(D(Q) + V_F)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + ds


def composed_v2(B, inner, s=320, kin=320):
    """Lemma W's optional v2 (revision 5 form): N_W kept in the source-input term."""
    nw = B["NW"]
    es = nw * p2(-kin) + (1 + nw ** 2 * p2(-129)) * p2(-s)
    ds = nw ** 2 * (p2(-(s + 129)) + p2(-(kin + 129)))
    dR = B["NT"] ** 2 * p2(-257)
    return lambda Q: ((inner(Q) + dR).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + ds


def profile(f, step=8):
    ts = [D(i) / step for i in range(0, 128 * step + 1)]
    ys = [lg(f(p2(t))) - t for t in ts]
    conv = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= D("-1e-12") for i in range(1, len(ys) - 1))
    return lg(f(1)), lg(f(p2(128))), max(ys), conv


# ------------------------------------------------------------------ P1
def p1():
    print("P1  finding 5: exact values behind the exponents printed at Q = 1 and the printed max log2(B/Q)")
    ok = True
    for k, B in BUD.items():
        rows = [("Spoof (Theorem RC)", spoof(B)),
                ("Lemma BB", bb(B)),
                ("composed (adopted)", composed(B, bb(B))),
                ("revision 4 composed (3.3 row 1/2)", composed(B, printed_1qp(B), fb=False)),
                ("v2 composed (3.3 v2 row)", composed_v2(B, printed_1qp(B))),
                ("Theorem 1-Q' as printed", printed_1qp(B))]
        for name, f in rows:
            q1, qh, mx, cv = profile(f)
            print(f"    budget {k:2}: {name:34s} Q=1 {f9(q1)}  2^128 {f9(qh)}  max {f9(mx)}  convex {cv}")
            ok &= cv and mx < -128
            if k == "II":
                ok &= mx > -137 and mx < D("-136.99999999")      # above -137, by less than 1e-8 bit
    print("    every printed 2^-161.0 / 2^-137.0 at Q = 1 and every printed -137.000 at budget II is the exact value")
    print("    rounded to nearest, which here is DOWN by less than 1e-6 bit; written '≈' (or rounded up) after check 8")
    check("P1 at budget II each max log2(B/Q) lies in (-137, -136.99999999): '-137.000' rounds down; all met, all "
          "convex", ok)


# ------------------------------------------------------------------ P2
def p2_routes():
    print("P2  finding 4: the two Lemma-BCP routes with revision 6's charged Spoof bound")
    ok = True
    for k, B in BUD.items():
        pr = printed_1qp(B)
        out_old = profile(composed(B, lambda Q, pr=pr, B=B: pr(Q) + spoof(B, charged=False)(Q)))
        out_new = profile(composed(B, lambda Q, pr=pr, B=B: pr(Q) + spoof(B, charged=True)(Q)))
        sc = slot_coupling(B)
        sc_old = profile(composed(B, sc))
        sc_new = profile(composed(B, lambda Q, sc=sc, B=B: sc(Q) + notgood_bb(B) + bsalt(B) + treeown(B)))
        print(f"    budget {k:2}: Spoof outside, revision 5's Spoof : 2^128 {f9(out_old[1])}  max {f9(out_old[2])}")
        print(f"    budget {k:2}: Spoof outside, charged Spoof     : 2^128 {f9(out_new[1])}  max {f9(out_new[2])}  "
              f"Q=1 {f9(out_new[0])}")
        print(f"    budget {k:2}: slot coupling, as in revision 5  : 2^128 {f9(sc_old[1])}  max {f9(sc_old[2])}")
        print(f"    budget {k:2}: slot coupling + Spoof's charged events outside: 2^128 {f9(sc_new[1])}  "
              f"max {f9(sc_new[2])}")
        ok &= abs(out_old[1] - out_new[1]) < D("1e-6") and out_new[2] < -128 and sc_new[2] < -128
        if k == "II":
            ok &= abs(out_new[2] + 136) < D("1e-3") and abs(sc_new[2] + 136) < D("1e-3")
    check("P2 both BCP routes keep their 2^128 digits (-23.947031 / -15.947898 and -23.829230 / -15.830072) and still "
          "meet the criterion, but with the charged Spoof their budget-II maximum is about -136.0, not -137.000", ok)


# ------------------------------------------------------------------ P3
def classical_rev4(B, q):
    q = D(q)
    na, nt, ni, nw = B["NA"], B["NT"], B["NI"], B["NW"]
    e = (m * 68 * q * p2(-n) + 64 * q * N_e * p2(-320) + q * nt * p2(-b) + nt ** 2 * p2(-(b + 1))
         + (q + ni) ** 2 * p2(-513) + na ** 3 * p2(-257) + (na * K) ** 2 * p2(-(n + 1)))
    seed = q * nw * (p2(-320) + p2(-320)) + nw ** 2 * (p2(-321) + p2(-321))
    return e + seed


def classical_rc0(B, q):
    """Conservative classical re-count for RC0 with a restore scan (sketch-level argument, section 16 of E2E)."""
    q = D(q)
    na, nt, ni, nw = B["NA"], B["NT"], B["NI"], B["NW"]
    terms = {
        "hidden points q eps_S'^BB (= q N_A 2^-n)": q * epsS_bb(B),
        "record 64 q N_e 2^-320": 64 * q * N_e * p2(-320),
        "tree q (N_T' + 2 N_A N_beta) 2^-b": q * (nt + 2 * na * N_beta) * p2(-b),
        "owner tree (N_T' + 2 N_A N_beta)^2 2^-(b+1)": treeown(B),
        "intent (q + N_I)^2 2^-513": (q + ni) ** 2 * p2(-513),
        "salt N_A^3 2^-257": bsalt(B),
        "owner collisions J^2 2^-(n+1), J = N_A N_beta (L+K)": notgood_bb(B),
        "Spoof union N_X N_A N_beta 2^-n": union(B),
        "seeds q N_W (2^-s + 2^-k_in) + delta_seed": q * nw * (p2(-320) + p2(-320)) + nw ** 2 * (p2(-321) + p2(-321)),
        "delta_R N_T'^2 2^-257": nt ** 2 * p2(-257),
    }
    return terms


def p3():
    print("P3  finding 7: the classical row (q non-owner calls; s = k_in = 320)")
    ok = True
    for k, B in BUD.items():
        old = lg(classical_rev4(B, p2(128)))
        terms = classical_rc0(B, p2(128))
        print(f"    budget {k:2}: revision 4 design (label-only secrets, no scan): total at q = 2^128 2^{float(old):.2f}")
        for name, v in terms.items():
            print(f"    budget {k:2}:   RC0 + scan, {name:52s} 2^{float(lg(v)):8.2f}")
        tot = lg(sum(terms.values()))
        f = lambda q, B=B: sum(classical_rc0(B, q).values())
        q1, qh, mx, cv = profile(f)
        qc = profile(composed(B, bb(B)))
        print(f"    budget {k:2}: RC0 + scan, conservative classical total: q=1 {f9(q1)}  q=2^128 {f9(qh)}  "
              f"max log2(B/q) {f9(mx)}  convex {cv}")
        print(f"    budget {k:2}: quantum composed bound (also bounds classical adversaries): 2^128 {f9(qc[1])}  "
              f"max {f9(qc[2])}")
        ok &= mx < -128 and cv and abs(tot - qh) < D("1e-9")
        if k == "II":
            ok &= abs(old + 137) < D("0.01") and abs(qh - D("-125.54")) < D("0.01")
        else:
            ok &= abs(qh - D("-133.54")) < D("0.01")
    check("P3 the printed classical total 2^-137.0 belongs to revision 4's design; for RC0 with a restore scan the "
          "conservative re-count gives 2^-133.54 (I) / 2^-125.54 (II) at q = 2^128, max log2(B/q) about -161 / -137, "
          "criterion met", ok)


# ------------------------------------------------------------------ P4  exact toy
def toy_laws(k, r, a, w1, f, g, h, mode):
    """Joint law of (x1, x2, beta*, P, x3, leaf vector, roots, S_pre, S_post, in1, in2, in3, keep).
    M: masked run with real leaf values v, hidden branch set {v_beta : beta not created}.
    pool: pool s, distinguished slot 0, uniform bijection of the others at issuance; hidden = unheld slots.
    bybirth: control, M with the pre-issuance hidden set taken as {v_0} (a mask by birth, not by set).
    keep = the issued branch input stays masked after issuance (an unheld slot repeats the issued value)."""
    law = {}
    perms = list(itertools.permutations(range(1, k)))
    for vec in itertools.product(range(r), repeat=k):
        for Hb in itertools.product(range(a), repeat=r):
            for Rb in itertools.product(range(a), repeat=r):
                runs = []
                if mode in ("M", "bybirth"):
                    S_pre = frozenset(vec) if mode == "M" else frozenset({vec[0]})
                    ans = lambda w, S=S_pre: Rb[w] if w in S else Hb[w]
                    x1 = ans(w1); w2 = f[x1]; x2 = ans(w2); bs = g[(x1, x2)]
                    v = vec
                    S_post = frozenset(v[j] for j in range(k) if j != bs)
                    runs.append((Fr(len(perms)), x1, w2, x2, bs, v, S_pre, S_post))
                else:
                    S_pre = frozenset(vec)
                    ans = lambda w, S=S_pre: Rb[w] if w in S else Hb[w]
                    x1 = ans(w1); w2 = f[x1]; x2 = ans(w2); bs = g[(x1, x2)]
                    others = [j for j in range(k) if j != bs]
                    for pm in perms:
                        pi = {bs: 0}
                        for j, sl in zip(others, pm):
                            pi[j] = sl
                        v = tuple(vec[pi[j]] for j in range(k))
                        S_post = frozenset(vec[j] for j in range(1, k))
                        runs.append((Fr(1), x1, w2, x2, bs, v, S_pre, S_post))
                for wt, x1, w2, x2, bs, v, S_pre, S_post in runs:
                    P = Rb[v[bs]] if v[bs] in S_post else Hb[v[bs]]
                    w3 = h[(x1, x2, P)]
                    x3 = Rb[w3] if w3 in S_post else Hb[w3]
                    keep = v[bs] in S_post
                    out = (x1, x2, bs, P, x3, v, tuple(Hb[v[j]] for j in range(k)), S_pre, S_post,
                           w1 in S_pre, w2 in S_pre, w3 in S_post, keep)
                    law[out] = law.get(out, 0) + wt
    return law


def marg(law, idx):
    out = {}
    for key, wt in law.items():
        out[key[idx]] = out.get(key[idx], 0) + wt
    return out


def p4():
    print("P4  findings 1 and 2: exact toy, hidden set and per-call mass in M and in the pool run")
    k, r, a = 3, 3, 2
    fs = list(itertools.product(range(r), repeat=a))
    gs = list(itertools.product(range(k), repeat=a * a))
    keys_g = [(x1, x2) for x1 in range(a) for x2 in range(a)]
    keys_h = [(x1, x2, P) for x1 in range(a) for x2 in range(a) for P in range(a)]
    hs = [tuple((x1 + 2 * x2 + P + c) % r for (x1, x2, P) in keys_h) for c in range(r)]
    tot = same = 0
    keep_ok = True
    mass_rows = []
    for fi, gi in itertools.product(range(len(fs)), range(len(gs))):
        if (fi * 81 + gi) % 11:                      # a fixed, deterministic subset of the (f, g) pairs
            continue
        f = dict(enumerate(fs[fi])); g = dict(zip(keys_g, gs[gi]))
        for hv in hs:
            h = dict(zip(keys_h, hv))
            lm, lp = toy_laws(k, r, a, 0, f, g, h, "M"), toy_laws(k, r, a, 0, f, g, h, "pool")
            tot += 1
            same += lm == lp
            total = sum(lm.values())
            pk = Fr(marg(lm, 12).get(True, 0), total)
            # keep happens only when the issued value equals another birth's value (a leaf collision)
            for key, wt in lm.items():
                if key[12] and len(set(key[5])) == k:
                    keep_ok = False
            if len(mass_rows) < 3:
                mass_rows.append((Fr(marg(lm, 9).get(True, 0), total), Fr(marg(lm, 10).get(True, 0), total),
                                  Fr(marg(lm, 11).get(True, 0), total), pk))
    print(f"    policies tried {tot}: joint law (transcript, issuance, leaf vector, roots, hidden sets, membership of")
    print(f"    every query point, keep) equal in M and in the pool run for {same}")
    for i, (a1, a2, a3, pk) in enumerate(mass_rows):
        print(f"    policy {i}: Pr[query 1 hidden] {a1}, Pr[query 2 hidden] {a2}, Pr[post-issuance query hidden] {a3}, "
              f"Pr[issued branch input stays masked] {pk}")
    print(f"    the issued branch input stays masked only when another birth repeats the issued leaf value: {keep_ok}")
    f = dict(enumerate(fs[1])); g = dict(zip(keys_g, (0, 1, 2, 0))); h = dict(zip(keys_h, hs[0]))
    ctrl = toy_laws(k, r, a, 0, f, g, h, "bybirth") != toy_laws(k, r, a, 0, f, g, h, "pool")
    print(f"    control: a pre-issuance mask by birth differs from the pool law: {ctrl}")
    check("P4 the hidden set at every call is the same function of (leaf vector, issuance record) in M and in the pool "
          "run, and the joint law including it is equal for every policy tried; so Lemma H can be applied between Aux' "
          "and M and its right-hand side evaluated in the pool run; the kept-masked case needs a leaf collision",
          same == tot and keep_ok and ctrl)


# ------------------------------------------------------------------ P5
def p5():
    print("P5  text probes")
    e2e = open("PROOF-E2-E2E.md", encoding="utf-8").read()
    qrom = open("PROOF-E2-QROM.md", encoding="utf-8").read()
    main = open("PROOF-E2.md", encoding="utf-8").read()
    gone = [
        ("E2E: 'the other two valid ways to charge the restore scan'", "the other two valid ways to charge the restore scan" in e2e),
        ("E2E: '-151.947 / -137.000'", "-151.947 / -137.000" in e2e),
        ("E2E: 'it still quotes revision 5's Spoof figure'", "it still quotes revision 5's Spoof figure" in e2e),
        ("E2E: verdict crediting Lemma D per label", "(Lemma D\nper label for the restore scan" in e2e),
        ("E2E: 'At Q = 1 the bound is 2^-161.00 (I)'", "At Q = 1 the bound is 2^-161.00 (I)" in e2e),
        ("E2E: 'Work in the **pool run** of Lemma DP'", "Work in the **pool run** of Lemma DP" in e2e),
        ("E2E: section 1 cites QROM revision 9's 9.7", "revision 9's section 9.7 for birth binding" in e2e),
        ("QROM: truncated 'unmasks exactly\\nvalues it exposes'", "a creation unmasks exactly\nvalues it exposes" in qrom),
        ("main: BCP route 'proved in draft' with old digits", "composed 2^-23.947031 / 2^-15.947898, met (B8; same figures" in main),
    ]
    present = [
        ("E2E: section 16 (check 8 answers)", "## 16. Revision 6, third part" in e2e),
        ("E2E: rule RC3' (any scan is a restore)", "RC3' (any scan counts as a restore" in e2e),
        ("E2E: Lemma H applied between Aux' and M", "between Aux' and the masked run M with real leaf values" in e2e),
        ("E2E: fourth case of the tree step", "a hidden pool branch input" in e2e),
        ("E2E: halting sentence of Theorem RC (ii)", "evaluated in the unhalted run G_I" in e2e),
        ("E2E: classical row recomputed", "2^-133.54 (I) and 2^-125.54 (II)" in e2e),
        ("QROM: section 23", "## 23. Revision 10, second part" in qrom),
        ("QROM: Lemma H between Aux' and M", "between Aux' and the masked run M with real leaf values" in qrom),
        ("QROM: fourth case", "a hidden pool branch input" in qrom),
        ("main: section 14.11", "### 14.11 Revision 12, second part" in main),
        ("main: BCP route not established for RC0", "not established for RC0 as written" in main),
    ]
    for lbl, hit in gone:
        print(f"    {'STILL PRESENT' if hit else 'gone         '}  {lbl}")
    for lbl, hit in present:
        print(f"    {'present      ' if hit else 'MISSING      '}  {lbl}")
    check("P5 every stale passage named by check 8 is gone and every repair is present",
          not any(h for _, h in gone) and all(h for _, h in present))


if __name__ == "__main__":
    for fn in (p1, p2_routes, p3, p4, p5):
        fn()
    print(f"\n{sum(RES)} of {len(RES)} checks pass")
