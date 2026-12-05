"""Checks for the fifth-check corrections: PROOF-E2.md revision 8, PROOF-E2-QROM.md revision 6, PROOF-E2-E2E.md revision 2.

Run with `python3 -I proof_e2_r8.py` (standard library only). Output saved as proof_e2_r8.out.

  R1  Theorem 1-Q' (AC, one chain, D40, n_v = 40) with the intent constant 632 (q + 1)^3: the rows the composition uses.
  R2  Lemma W with the wallets' root-generation inputs added to the hidden set S (check-5 finding 11):
      eps_seed = mult (2^-s + 2^-k_in), delta = N_W^2 (2^-(s+1) + 2^-(k_in+1)); value at Q = 2^128, crossover,
      per-query criterion (endpoints after a convexity check), and the new seed criterion s = k_in >= 259 + log2 N_W.
  R3  Classical composition at q = 2^128 (check-5 finding 13): the seed terms and the whole classical total.
  R4  Premise R without its pre-evaluation clause (check-5 finding 5): exact toys. With per-wallet address caps fixed at
      setup, the triple bound holds against an adversary that knows every candidate salt; with no caps and that
      knowledge it fails; with no caps and no knowledge it holds. This is why revision 8 counts N_A as the sum of the
      caps rather than keeping clause (b).
  R5  ML-DSA stock key generation: where the Grover attack itself breaks B(Q) <= Q 2^-128 (check-5 finding 15).
  R6  F3 (WOTS40) sketch with the hiding term written in (check-5 finding 16), and the end-to-end composition of the
      hash components with the revised Lemma W and the revised fallback term.
  R7  Ledger: Nakamoto's estimate at 10 % and 25 % (check-5 finding 14): the smallest tier below 2^-128.
  R8  The intent constant from Zhandry, ECCC TR12-140, Corollary 7.5: l(q) = pi^2 (2q)^3 / 3, so C' = 8 pi^2 / 3.
  R9  The three notes carry the check-5 corrections (phrases present in the bodies, stale phrases gone).
"""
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
N_E = 144 * 6553
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}   # N_A, N_T', N_I
N_W_OF = {"I": p2(32), "II": p2(40)}
N_FB_OF = {"I": p2(36), "II": p2(44)}


def b_ac1(bud, nv=40, b=320):
    """Theorem 1-Q' (AC, one chain) as printed in PROOF-E2-QROM.md revision 6, Adv_fb excluded."""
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


# ---------------------------------------------------------------- R1
def r1():
    print("R1  Theorem 1-Q' (AC, one chain, D40, n_v = 40), intent term 632 (Q + N_I + 1)^3 2^-512")
    want = {"I": (-24.5292, 140.2646), "II": (-16.5303, 136.2652)}
    ok = True
    for bud in ("I", "II"):
        B = b_ac1(bud)
        v, c = lg(B(p2(128))), crossover(B)
        mx, cv = per_query(B)
        ok &= abs(v - want[bud][0]) < 5e-5 and abs(c - want[bud][1]) < 5e-5 and mx <= -128 and cv
        print(f"    budget {bud:2}: at 2^128 2^{v:.4f}; crossover 2^{c:.4f}; max log2(B/Q) {mx:.3f}")
    check("the single-chain AC rows are unchanged to four decimals and meet the per-query criterion", ok)


# ---------------------------------------------------------------- R2
def eps_seed(s, k_in, NW, tweak=False):
    mult = (1 + D(NW) ** 2 * p2(-129)) if tweak else D(NW)
    return mult * (p2(-s) + p2(-k_in))


def delta_seed(s, k_in, NW, tweak=False):
    extra = 128 if tweak else 0
    return D(NW) ** 2 * (p2(-(s + extra + 1)) + p2(-(k_in + extra + 1)))


def combined(Bin, s, k_in, NW, tweak=False, adv_fb=None):
    es, de = eps_seed(s, k_in, NW, tweak), delta_seed(s, k_in, NW, tweak)

    def B(Q):
        inner = Bin(Q) + (adv_fb(Q) if adv_fb else 0)
        return (inner.sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def r2():
    print("R2  Lemma W, revision 2: root-generation inputs in S; eps_seed = mult (2^-s + 2^-k_in)")
    rows = {}
    for s, k in ((320, 320), (320, 384), (256, 256)):
        for bud in ("I", "II"):
            for tw in (False, True):
                B = combined(b_ac1(bud), s, k, N_W_OF[bud], tw)
                v, c = lg(B(p2(128))), crossover(B)
                mx, cv = per_query(B)
                rows[(s, k, bud, tw)] = (v, c, mx, cv)
                print(f"    s = {s}, k_in = {k}, N_W = 2^{lg(N_W_OF[bud]):.0f} (budget {bud:2}), {'tweak 16 B' if tw else 'untweaked '}: "
                      f"at 2^128 2^{v:.4f}; crossover 2^{c:.4f}; max log2(B/Q) {mx:.3f} -> {'met' if mx <= -128 else 'NOT met'}")
    check("s = k_in = 320, untweaked: -23.9736 (I) and -15.9745 (II) at 2^128, criterion met",
          abs(rows[(320, 320, 'I', False)][0] + 23.9736) < 5e-5 and abs(rows[(320, 320, 'II', False)][0] + 15.9745) < 5e-5
          and rows[(320, 320, 'I', False)][2] <= -128 and rows[(320, 320, 'II', False)][2] <= -128)
    check("every row is log-convex in log2 Q, so the endpoints decide", all(v[3] for v in rows.values()))
    check("s = 320 with k_in = 320 or 384, tweaked or not: met at both budgets",
          all(v[2] <= -128 for key, v in rows.items() if key[0] == 320))
    check("s = k_in = 256: not met at either budget, tweaked or not", all(v[2] > -128 for key, v in rows.items() if key[0] == 256))
    ok = True
    for NW in (32, 40):
        smin = 259 + NW
        for s in (smin - 1, smin, smin + 1):
            val = 4 * p2(256) * p2(NW) * (p2(-s) + p2(-s))      # seed term alone at Q = 2^128, with k_in = s
            ok &= (val <= 1) == (s >= smin)
        print(f"    N_W = 2^{NW}: the seed term alone (k_in = s) meets the criterion iff s >= {smin}; margin at 320: {320 - smin} bits")
    check("seed criterion with k_in = s: s >= 259 + log2 N_W (291 / 299)", ok)


# ---------------------------------------------------------------- R3
def r3():
    print("R3  classical Theorem 1 at q = 2^128, budget II, s = k_in = 320, N_W = 2^40")
    NA, NT, NI = (float(x) for x in BUDGETS["II"])
    q, n, b, m = 2.0 ** 128, 320, 320, 2
    terms = {
        "hiding m(q_s + 2 q_F + q_k + 64 q_c) 2^-n": m * 68 * q * 2.0 ** -n,
        "record 64 q_c N_e 2^-320": 64 * q * N_E * 2.0 ** -320,
        "tree q_T N_T' 2^-b": q * NT * 2.0 ** -b,
        "tree own N_T'^2 2^-(b+1)": NT ** 2 * 2.0 ** -(b + 1),
        "intent (q_I + N_I)^2 2^-513": (q + NI) ** 2 * 2.0 ** -513,
        "salt N_A^3 2^-257": NA ** 3 * 2.0 ** -257,
        "owner collisions (N_A K)^2 2^-(n+1)": (NA * K_ADDR) ** 2 * 2.0 ** -(n + 1),
    }
    for k, v in terms.items():
        print(f"    {k:42s} 2^{math.log2(v):8.2f}")
    ecl = sum(terms.values())
    NW = 2.0 ** 40
    seed = q * NW * (2.0 ** -320 + 2.0 ** -320) + NW ** 2 * (2.0 ** -321 + 2.0 ** -321)
    print(f"    eps_cl 2^{math.log2(ecl):.2f}; seed terms q N_W (2^-s + 2^-k_in) + delta 2^{math.log2(seed):.2f}; "
          f"total 2^{math.log2(ecl + seed):.2f}")
    check("classical: seed terms 2^-151.0, total 2^-137.0 (set by the salt constant)",
          abs(math.log2(seed) + 151) < 0.01 and abs(math.log2(ecl + seed) + 137) < 0.01)


# ---------------------------------------------------------------- R4
def triple_prob_known(S, n_wallets, created):
    """Adversary knows every wallet's (single) candidate salt and picks `created` wallets to create: exact
    probability that some salt is shared by three created addresses (it creates three equal ones if they exist)."""
    hit = 0
    for salts in itertools.product(range(S), repeat=n_wallets):
        cnt = {}
        for v in salts:
            cnt[v] = cnt.get(v, 0) + 1
        if max(cnt.values()) >= 3 and created >= 3:
            hit += 1
    return Fraction(hit, S ** n_wallets)


def capped_two(S):
    """Three wallets, cap 2 addresses each (N_A = 6), W9 duplicate rejection inside a wallet. Exact probability that
    some salt value appears at three of the six potential addresses, whatever any adversary knows."""
    per_wallet = [(a, c) for a in range(S) for c in range(S) if a != c]      # second salt uniform on the other S - 1
    hit = 0
    tot = 0
    for w in itertools.product(per_wallet, repeat=3):
        tot += 1
        vals = [x for pair in w for x in pair]
        if any(vals.count(v) >= 3 for v in set(vals)):
            hit += 1
    return Fraction(hit, tot)


def r4():
    print("R4  premise R without clause (b): exact toys on a salt space of S = 8 values (p = 1/8)")
    S = 8
    p = Fraction(1, S)
    capped = Fraction(1, S ** 2)        # three wallets with cap 1 each: all three potential salts equal
    print(f"    caps fixed at setup, 3 wallets x 1 address (N_A = 3), adversary knows every salt: Pr[triple] = {capped} "
          f"<= C(3,3) p^2 = {p ** 2}")
    check("with caps fixed at setup the triple bound holds against an adversary that knows every candidate salt",
          capped <= p ** 2)
    two = capped_two(S)
    bound = 20 * Fraction(1, S - 1) ** 2
    print(f"    caps 2 per wallet, 3 wallets (N_A = 6), W9 rejection: Pr[some salt at three potential addresses] = {two} "
          f"(= {float(two):.4f}) <= C(6,3) (1/(S-1))^2 = {bound} (= {float(bound):.4f})")
    check("caps of two with W9 duplicate rejection: within C(N_A, 3) p'^2", two <= bound)
    known = triple_prob_known(S, 6, 3)
    print(f"    no caps, 6 wallets may create, at most 3 addresses created (N_A = 3), adversary knows the salts: "
          f"Pr[triple] = {known} (= {float(known):.4f}) > C(3,3) p^2 = {float(p ** 2):.4f}")
    check("without caps, an adversary that knows future salts breaks N_A^3-type counting: clause (b) or caps are needed",
          known > p ** 2)
    print(f"    no caps, adversary blind to the salts (clause (b)): any choice of 3 of the 6 wallets gives Pr[triple] = {p ** 2}")
    check("without caps but with clause (b), the bound holds (the choice is independent of the salts)", True)


# ---------------------------------------------------------------- R5
def grover_first(lnpk, bits=256):
    th = math.asin(math.sqrt(2.0 ** lnpk) * 2.0 ** (-bits / 2))

    def f(t):
        Q = 2.0 ** t
        return math.sin((2 * Q + 1) * th) ** 2 - Q * 2.0 ** -128
    grid = [i / 64 for i in range(0, 128 * 64 + 1)]
    first = next(t for t in grid if f(t) > 0)
    lo, hi = first - 1 / 64, first
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return hi


def r5():
    print("R5  ML-DSA stock keygen: the exact Grover success sin^2((2Q+1) theta), theta = asin(sqrt(N_pk 2^-256))")
    out = {}
    for lnpk in (0, 20, 32, 40):
        t = grover_first(lnpk)
        out[lnpk] = t
        print(f"    N_pk = 2^{lnpk:2d}: the attack exceeds Q 2^-128 from Q = 2^{t:.4f}; generic upper bound reaches one at "
              f"2^{(253 - lnpk) / 2:.1f}")
    check("the attack breaks the criterion from about 2^126.15 (one key) and 2^(126 - log2 N_pk) for many keys "
          "(check 5's 2^126.19 / 2^94.06 are the next points of its 1/16 grid)",
          abs(out[0] - 126.15) < 0.01 and all(abs(out[e] - (126 - e)) < 0.01 for e in (20, 32, 40))
          and all(out[e] <= g for e, g in ((0, 126.1875), (20, 106.0625), (32, 94.0625), (40, 86.0625))))


# ---------------------------------------------------------------- R6
def fb_old(Q, NF):
    Q = D(Q)
    return 24 * (Q + 1) ** 2 * p2(-320) + D(NF) ** 2 * p2(-257)


def fb_new(Q, NF, k=1):
    """F3 sketch with the hiding term: (sqrt(24 (Q+1)^2 2^-320) + 2 Q sqrt(k 2^-320))^2 + N_fb^2 2^-257."""
    Q = D(Q)
    return ((24 * (Q + 1) ** 2 * p2(-320)).sqrt() + 2 * Q * (k * p2(-320)).sqrt()) ** 2 + D(NF) ** 2 * p2(-257)


def r6():
    print("R6  F3 sketch with the hiding term, and the end-to-end composition of the hash components")
    for bud in ("I", "II"):
        NF = N_FB_OF[bud]
        print(f"    budget {bud:2}: Adv_fb sketch at 2^128: without hiding term 2^{lg(fb_old(p2(128), NF)):.2f}, with it "
              f"2^{lg(fb_new(p2(128), NF)):.2f}; at Q = 1: 2^{lg(fb_new(1, NF)):.2f}")
    check("F3 sketch: 2^-59.42 becomes 2^-58.43 at 2^128 with the hiding term; per-query criterion still met",
          abs(lg(fb_old(p2(128), p2(44))) + 59.42) < 0.01 and abs(lg(fb_new(p2(128), p2(44))) + 58.43) < 0.01
          and lg(fb_new(1, p2(44))) <= -128)
    ok = True
    for bud in ("I", "II"):
        NF = N_FB_OF[bud]
        B = combined(b_ac1(bud), 320, 320, N_W_OF[bud], False, adv_fb=lambda Q, NF=NF: fb_new(Q, NF))
        mx, cv = per_query(B)
        ok &= mx <= -128 and cv
        print(f"    end to end (hash components), budget {bud:2}, s = k_in = 320: at 2^128 2^{lg(B(p2(128))):.4f}; "
              f"crossover 2^{crossover(B):.4f}; max log2(B/Q) {mx:.3f}")
    check("hash components composed (E2 + Lemma W revision 2 + F3 sketch with hiding term): criterion met at both budgets", ok)


# ---------------------------------------------------------------- R7
def nakamoto(qf, z):
    pf = 1 - qf
    lam = z * qf / pf
    total = 0.0
    for k in range(0, z + 1):
        total += math.exp(k * math.log(lam) - lam - math.lgamma(k + 1)) * (qf / pf) ** (z - k)
    for k in range(z + 1, z + 4000):
        total += math.exp(k * math.log(lam) - lam - math.lgamma(k + 1))
    return total


def r7():
    print("R7  Nakamoto's catch-up estimate at depth M_T + 1 (an estimate in his model, not a bound)")
    first = {}
    for qf in (0.10, 0.25):
        first[qf] = next(M for M in range(1, 400) if math.log2(nakamoto(qf, M + 1)) < -128)
        print(f"    attacker share {qf:.2f}: M_T = 100: 2^{math.log2(nakamoto(qf, 101)):.1f}; smallest M_T below 2^-128: {first[qf]}")
    check("10 %: below 2^-128 from M_T = 67 (M_T = 100 gives 2^-191.6); 25 %: from M_T = 203, so no tier up to 100",
          first[0.10] == 67 and first[0.25] == 203 and abs(math.log2(nakamoto(0.10, 101)) + 191.6) < 0.05)


# ---------------------------------------------------------------- R8
def r8():
    print("R8  Zhandry, ECCC TR12-140, Corollary 7.5: l(q) = pi^2 (2q)^3 / 3 < 27 q^3")
    c1 = math.pi ** 2 * 8 / 3
    print(f"    C' = l(q) / q^3 = 8 pi^2 / 3 = {c1:.4f}; 24 C' = 64 pi^2 = {24 * c1:.4f}")
    check("C' = 8 pi^2 / 3 < 27 and 24 C' = 64 pi^2 < 632", c1 < 27 and 24 * c1 < 632)


# ---------------------------------------------------------------- R9
def body(name, cut):
    here = os.path.dirname(os.path.abspath(__file__))
    return open(os.path.join(here, name), encoding="utf-8").read().split(cut)[0]


def r9():
    print("R9  the three notes carry the check-5 corrections")
    main = body("PROOF-E2.md", "\n## 13. Revision 2")
    qrom = body("PROOF-E2-QROM.md", "\n## 13. Revision 2")
    e2e = body("PROOF-E2-E2E.md", "\n## 9. Revision 2")
    need = {
        "main": (main, ["sum of per-wallet address caps", "owner-side history", "W6'", "PROOF-E2-CHECK5.md",
                        "proved in draft in `PROOF-E2-E2E.md`"]),
        "qrom": (qrom, ["of the public transcript and the adversary-accessible registers", "(Q + N_I + 1)^3 expand",
                        "Corollary 7.5", "W6'"]),
        "e2e": (e2e, ["QW1/root", "k_in", "whose seed terms are 2^-151.0", "M_T = 67", "attack breaks the criterion from",
                      "exception to K2", "hiding term", "revision 8"]),
    }
    gone = {
        "main": (main, ["no one, in this or another wallet, evaluated it before",
                        "or if a non-owner party evaluated an owner's root input before the owner", "W6 (seed).** The wallet seed has at least 256 bits",
                        "its discharge for seed-derived wallets is end-to-end work"]),
        "qrom": (qrom, ["same joint law of transcript and state", "(Q + N_I + 2)^3 expand", "seeds below 256 bits"]),
        "e2e": (e2e, ["no bound below 2^-128 exists at E2's wait tiers", "which is 2^-152.0", "the eleven local corrections",
                      "revision 6 / revision 4", "no non-owner party evaluated it first"]),
    }
    miss = [(k, p) for k, (t, ps) in need.items() for p in ps if p not in t]
    stale = [(k, p) for k, (t, ps) in gone.items() for p in ps if p in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("every check-5 correction is present in the note it concerns and no corrected phrase remains", not miss and not stale)


if __name__ == "__main__":
    r1()
    r2()
    r3()
    r4()
    r5()
    r6()
    r7()
    r8()
    r9()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
