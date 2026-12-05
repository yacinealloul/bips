"""Checks for the round-10 revision: PROOF-E2.md revision 11 and PROOF-E2-QROM.md revision 9.

Written from the notes' text and from REVIEW-R10.md, not from the earlier scripts. Run with python3 -I (standard
library only). Output: proof_e2_r11.out.

Birth binding (an address's secret values and fallback-leaf data derived under a label that holds its birth
descriptor d = (e_0, pcode, chain variant)):

  B1  The descriptor space: 11 allowed (P, tier) pairs, 22 pcodes, 44 shapes with the variant, 2^24 birth epochs.
  B2  The coupling, exact toy: one index, three descriptors, per-descriptor tuples i.i.d. uniform; the descriptor is
      chosen from a public bit and the owner's random bit; a second creation under the same index (a rebase) picks
      another descriptor after a public function of the first tuple is shown. For every policy the law of
      (public bit, descriptors, tuples used) equals the law with one tuple per creation slot drawn at setup.
  B3  Controls: a wallet that reads its tuples to pick the descriptor (grinding) breaks the coupling; the round-10
      reviewer's F3 selection counterexample (keep the first of two candidates whose c_0 starts with bit 0) gives
      hit probability 3/(2N) instead of 1/N.
  B4  W9's duplicate-salt rejection under birth binding: against created slots it makes the accepted salt depend on
      which earlier slots were created, so it cannot be fixed at setup; without it, independent uniform salts still
      give Pr[three equal] <= C(N_A, 3) 2^-256 < N_A^3 2^-257 (exact toy and the inequality).
  B5  Route 1 (Lambda and variant fixed per index at setup): Theorem 1-Q' as printed, D40, n_v = 40, recomputed; the
      figures are those of PROOF-E2-QROM.md section 0 (nothing moves).
  B6  Route 2 (Lambda or the variant chosen at creation): one setup tuple per shape, s = 2 or 4: N_A, N_T' and J
      multiplied by s; corrected figures.
  B7  Route 3 (one setup tuple per full descriptor): the salt constant alone fails the criterion.
  B8  The design that PROOF-E2-E2E.md revision 5 adopts (rule RC0: only t_alpha is birth-bound; the fallback subtree,
      hence the salt, stays per index). With Lambda and the variant fixed per label, through the same coupling with c
      created births per index: c = 1 gives the printed figures; c = 2, 4 corrected figures; with a restore scan, the
      printed bound plus Pr[Spoof] charged additively (identical until Spoof). For every case, Lambda and the variant
      inside the birth (RC0 as written) included: the pre-sampled re-count (that note's Lemma BB, counts checked in
      PROOF-E2-QROM.md 9.7), alone and composed with Lemma W, against that note's figures.

Fork (PROOF-E2.md 2.2):

  F1  Exhaustive toy ledger (one height, the signer's header H, another header H', bodies A, B and a garbage body G,
      creation and publication times around the release): revision 9 (first created), revision 10 (first published)
      and revision 11 (first valid published) definitions.
      (a) revision 10 is not an enlargement of revision 9: cases in each and not the other (the reviewer's
          private-body example among them); (b) the garbage-first case is Fork under revision 10 and not under
          revision 11; (c) revision 11's Fork is contained in revision 10's; (d) without body availability a Fork
          with no header divergence and no binding failure exists; (e) under availability and content binding,
          revision 11's Fork is exactly header divergence.

  T1  The two notes' bodies carry the revision-11 changes and no longer carry the passages the round-10 review
      corrected (revision records excluded).
"""
import itertools
import math
import os
from decimal import Decimal as D, getcontext
from fractions import Fraction

getcontext().prec = 80
TWO = D(2)
LN2 = TWO.ln()
RESULTS = []


def check(label, ok):
    RESULTS.append(bool(ok))
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")


def p2(x):
    return TWO ** D(x)


def lg(x):
    x = D(x)
    return float(x.ln() / LN2) if x > 0 else float("-inf")


# ---------------------------------------------------------------- B1
M_T = [3, 6, 20, 50, 100]
P_VALUES = [6, 12, 36, 144]


def b1():
    print("B1  the birth-descriptor space")
    pt = [(P, T) for P in P_VALUES for T in range(5) if M_T[T] <= P - 3]
    pcodes = len(pt) * 2
    shapes = 2 * 2
    desc = 2 ** 24 * pcodes * 2
    print(f"    allowed (P, tier) pairs: {len(pt)}; pcodes (x Lambda): {pcodes}; shapes (Lambda x variant): {shapes}; "
          f"descriptors per index (2^24 birth epochs x 44): 2^{math.log2(desc):.3f}")
    check("11 (P, tier) pairs, 22 pcodes, 4 shapes, 2^29.459 descriptors per index",
          len(pt) == 11 and pcodes == 22 and abs(math.log2(desc) - 29.459) < 5e-4)
    return desc


# ---------------------------------------------------------------- B2
DESCS = (0, 1, 2)
TUP = 4                      # tuple space {0, 1, 2, 3}; "public part" of a tuple = its low bit (a salt stand-in)


def law_real(pol1, pol2):
    """Real birth-bound experiment: tuples t[d] i.i.d. for every descriptor, never read before creation."""
    out = {}
    w = Fraction(1, 2 * 2 * TUP ** len(DESCS))
    for b, r in itertools.product((0, 1), (0, 1)):
        for t in itertools.product(range(TUP), repeat=len(DESCS)):
            d1 = pol1(b, r)
            u1 = t[d1]
            d2 = pol2(b, r, d1, u1 & 1)
            u2 = t[d2]
            key = (b, d1, u1, d2, u2)
            out[key] = out.get(key, 0) + w
    return out


def law_coupled(pol1, pol2):
    """Coupled experiment: one tuple per creation slot drawn at setup, assigned to whatever descriptor is chosen."""
    out = {}
    w = Fraction(1, 2 * 2 * TUP * TUP)
    for b, r in itertools.product((0, 1), (0, 1)):
        for v1, v2 in itertools.product(range(TUP), repeat=2):
            d1 = pol1(b, r)
            d2 = pol2(b, r, d1, v1 & 1)
            key = (b, d1, v1, d2, v2)
            out[key] = out.get(key, 0) + w
    return out


def b2():
    print("B2  the coupling (route 1), exact toy: 3 descriptors, tuples uniform on 4 values, two creations under one index")
    pols1 = [lambda b, r, f=f: f[(b, r)] for f in
             (dict(zip(itertools.product((0, 1), (0, 1)), vals)) for vals in itertools.product(DESCS, repeat=4))]
    pols2 = []
    # second creation: a different descriptor (a rebase), chosen from (b, r, d1, public bit of the first tuple)
    for choice in itertools.product((0, 1), repeat=4):
        def pol2(b, r, d1, pub, choice=choice):
            others = [d for d in DESCS if d != d1]
            return others[choice[(b ^ pub) * 2 + r]]
        pols2.append(pol2)
    n, same = 0, 0
    for p1 in pols1:
        for p2_ in pols2:
            n += 1
            same += law_real(p1, p2_) == law_coupled(p1, p2_)
    print(f"    policy pairs: {n}; laws equal: {same}")
    check("for every policy pair (81 x 16), (b, d1, tuple used, d2, tuple used) has exactly the coupled law", same == n)


# ---------------------------------------------------------------- B3
def b3():
    print("B3  controls: grinding over descriptors, and the round-10 reviewer's F3 selection counterexample")
    # grinding: pick the first descriptor whose tuple is even, else descriptor 0
    tot = Fraction(0)
    for t in itertools.product(range(TUP), repeat=len(DESCS)):
        d = next((i for i in DESCS if t[i] % 2 == 0), 0)
        tot += Fraction(1, TUP ** len(DESCS)) * (t[d] % 2 == 0)
    print(f"    grinding wallet: Pr[tuple used is even] = {tot} (coupled law: 1/2)")
    check("a wallet that reads its tuples to choose the descriptor gets 7/8, not 1/2: the coupling needs BB2", tot == Fraction(7, 8))
    # reviewer: two candidate leaves, keep the first whose c_0 has first bit 0, else the second; adversary queries 0
    N = 8
    hit = Fraction(0)
    for c1, c2 in itertools.product(range(N), repeat=2):
        kept = c1 if c1 < N // 2 else c2           # "first bit 0" = the lower half
        hit += Fraction(1, N * N) * (kept == 0)
    print(f"    F3 selection toy, N = {N}: Pr[c_0 of the kept candidate = 0] = {hit} (3/(2N) = {Fraction(3, 2 * N)}; 1/N = {Fraction(1, N)})")
    check("the reviewer's selection policy gives 3/(2N) instead of 1/N (the same phenomenon as grinding)",
          hit == Fraction(3, 2 * N))


# ---------------------------------------------------------------- B4
def b4():
    print("B4  W9's duplicate-salt rejection under birth binding")
    S = 2
    # slot 1's salt s1 and slot 2's two candidate salts (x0, x1) are setup data; slot 1 is created iff a public coin c,
    # decided later. Rejection against created slots: slot 2 rejects x0 only if slot 1 was created with salt x0.
    dep, total = 0, 0
    for s1, x0, x1 in itertools.product(range(S), repeat=3):
        acc = {c: (x1 if (c and x0 == s1) else x0) for c in (0, 1)}
        total += 1
        dep += acc[0] != acc[1]
    print(f"    rejection against created slots: the accepted salt of slot 2 changes with the creation coin in {dep} of "
          f"{total} setup assignments")
    check("rejection against created slots makes the accepted salt depend on a later creation decision, so it is not "
          "a setup function (the coupling to AC needs W9 without it)", dep > 0)
    # without rejection: N slots, independent uniform salts on S values
    ok = True
    for S2, N in ((4, 4), (3, 5), (5, 4)):
        bad = Fraction(0)
        for sal in itertools.product(range(S2), repeat=N):
            if any(sal.count(v) >= 3 for v in range(S2)):
                bad += Fraction(1, S2 ** N)
        bound = Fraction(math.comb(N, 3), S2 * S2)
        ok &= bad <= bound <= Fraction(N ** 3, 2 * S2 * S2)
        print(f"    no rejection, salt space {S2}, {N} slots: Pr[three equal] = {bad} <= C(N,3)/S^2 = {bound} <= N^3/(2 S^2)")
    ok &= all(math.comb(N, 3) * 2 < N ** 3 for N in (3, 2 ** 10, 2 ** 20))
    check("without rejection Pr[three equal] <= C(N_A, 3) 2^-256 < N_A^3 2^-257 (exact toys; C(N,3) <= N^3 / 6)", ok)


# ---------------------------------------------------------------- B5, B6, B7: Theorem 1-Q / 1-Q'
L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553
M = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}   # N_A, N_T', N_I


def bound(model, chains, bud, s=1, n=320, b=320):
    """Theorem 1-Q (SP) or 1-Q' (AC) as printed in PROOF-E2-QROM.md section 0; Adv_fb^Q left out.
    s multiplies N_A, N_T' and J (route 2: one setup tuple per shape)."""
    NA, NT, NI = BUDGETS[bud]
    NA, NT = NA * s, NT * s
    if model == "SP":
        eS = 64 * M * p2(-n)
        consts = NA ** 3 * p2(-257) + (NA * K_ADDR) ** 2 * p2(-(n + 1)) + NT ** 2 * p2(-(b + 1))
        inner_q = eS
        inner = D(0)
    else:
        eS = max(64 * M * L_MAX * p2(-n), NA * (p2(-2 * n) if chains == 2 else p2(-n)))
        J = NA * p2(24) * L_MAX + NA * K_ADDR
        consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))
        inner_q = eS
        inner = NT ** 2 * p2(-(b + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * inner_q + 8 * (Q + 1) ** 2 * (M * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
              + 632 * (Q + NI + 1) ** 3 * p2(-512) + inner)
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def crossover(B, lo=0.0, hi=400.0):
    for _ in range(90):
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
    return max(ys), convex and abs(max(ys) - max(ys[0], ys[-1])) < 1e-9


def composed(B, bud, s=1):
    """Lemma W composition of PROOF-E2-E2E.md 3.3 (v1, s = k_in = 320), delta_R = (s N_T')^2 2^-257."""
    NA, NT, NI = BUDGETS[bud]
    NW = p2(32) if bud == "I" else p2(40)
    dR = (s * NT) ** 2 * p2(-257)
    es = NW * (p2(-320) + p2(-320))
    de = NW ** 2 * (p2(-321) + p2(-321))
    return lambda Q: ((B(Q) + dR).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de


ROWS = [("SP", 2), ("AC", 2), ("AC", 1)]


def b5():
    print("B5  route 1: Theorem 1-Q / 1-Q' as printed, D40, n_v = 40 (crossover, log2 B(2^128), log2 B(1), max log2 B/Q)")
    want = {("SP", 2, "I"): 140.4993, ("SP", 2, "II"): 136.5000, ("AC", 2, "I"): 140.4980, ("AC", 2, "II"): 136.4999,
            ("AC", 1, "I"): 140.2646, ("AC", 1, "II"): 136.2652}
    ok = True
    at = {}
    for model, ch in ROWS:
        for bud in ("I", "II"):
            B = bound(model, ch, bud)
            c, v, v1 = crossover(B), lg(B(p2(128))), lg(B(1))
            mx, cv = per_query(B)
            at[(model, ch, bud)] = v
            ok &= abs(c - want[(model, ch, bud)]) < 5e-5 and mx <= -128 and cv
            print(f"    {model} {'two chains' if ch == 2 else 'one chain '} {bud:2s}: 2^{c:.4f}; 2^{v:.6f}; 2^{v1:.3f}; {mx:.3f}")
    ok &= abs(at[("AC", 1, "I")] + 24.529242) < 5e-7 and abs(at[("AC", 1, "II")] + 16.530315) < 5e-7
    check("route 1 leaves every displayed figure unchanged (crossovers to 4 decimals, -24.529242 / -16.530315, met)", ok)


def b6():
    print("B6  route 2: one setup tuple per shape, N_A, N_T' and J times s")
    ok = True
    for s in (2, 4):
        for model, ch in ROWS[1:]:
            for bud in ("I", "II"):
                B = bound("AC", ch, bud, s=s)
                c, v, v1 = crossover(B), lg(B(p2(128))), lg(B(1))
                mx, cv = per_query(B)
                Bc = composed(B, bud, s=s)
                mxc, cvc = per_query(Bc)
                ok &= mx <= -128 and cv and mxc <= -128 and cvc
                print(f"    s = {s} AC {'two chains' if ch == 2 else 'one chain '} {bud:2s}: crossover 2^{c:.4f}; "
                      f"B(2^128) 2^{v:.4f}; B(1) 2^{v1:.3f}; max log2 B/Q {mx:.3f}; with Lemma W {lg(Bc(p2(128))):.4f} / {mxc:.3f}")
    NA2 = BUDGETS["II"][0]
    print(f"    salt constant (s N_A)^3 2^-257 at budget II: s = 2: 2^{lg((2 * NA2) ** 3 * p2(-257)):.0f}; "
          f"s = 4: 2^{lg((4 * NA2) ** 3 * p2(-257)):.0f}")
    check("route 2 meets the per-query criterion for s = 2 and s = 4, both budgets, with and without Lemma W", ok)


def b7(desc):
    print("B7  route 3: one setup tuple per full descriptor (salt constant only)")
    vals = {}
    for bud in ("I", "II"):
        NA = BUDGETS[bud][0]
        Nc = NA * desc
        vals[bud] = lg(Nc ** 3 * p2(-257))
        print(f"    budget {bud:2s}: N_A x descriptors = 2^{lg(Nc):.2f}; salt constant 2^{vals[bud]:.1f}")
    check("route 3 fails at Q = 1 (salt constant above 2^-128 at both budgets): the coupling is needed",
          vals["I"] > -128 and vals["II"] > -128)


def bound_vb(chains, bud, c):
    """Design of PROOF-E2-E2E.md revision 5 (RC0: t_alpha birth-bound, fallback subtree and salt per index), through the
    coupling: c created births per index share the index's salt and subtree, so the per-tweak count m becomes m c, J
    scales by c, each extra birth adds its own leaf and root evaluations (N_T' + 2 (c - 1) N_A), and B_salt stays over
    indices."""
    n = b = 320
    NA, NT, NI = BUDGETS[bud]
    NT_c = NT + 2 * (c - 1) * NA
    mc = M * c
    eS = max(64 * mc * L_MAX * p2(-n), c * NA * (p2(-2 * n) if chains == 2 else p2(-n)))
    J = c * (NA * p2(24) * L_MAX + NA * K_ADDR)
    consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (mc * p2(-n) + 64 * N_E * p2(-320) + NT_c * p2(-b))
              + 632 * (Q + NI + 1) ** 3 * p2(-512) + NT_c ** 2 * p2(-(b + 1)))
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def bound_presampled(bud):
    """The pre-sampled birth space of PROOF-E2-E2E.md revision 5 (its Lemma BB, 5.6), one chain, with the counts as
    that note's script proof_e2_e2e5.py states them: N_beta = 2^20 x 44, N_X = 2^40 programs compared by scans."""
    n = b = 320
    NA, NT, NI = BUDGETS[bud]
    n_pv, n_beta, n_x = 44, p2(20) * 44, p2(40)
    eS = max(64 * M * L_MAX * n_pv * p2(-n), NA * p2(-n), M * n_beta * p2(-n))
    J = NA * n_beta * (L_MAX + K_ADDR)
    consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (M * n_beta * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
              + 632 * (Q + NI + 1) ** 3 * p2(-512) + NT ** 2 * p2(-(b + 1)) + n_x * NA * n_beta * p2(-n))
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def b8():
    print("B8  the design of PROOF-E2-E2E.md revision 5 (t birth-bound, salt per index) through the coupling, c created "
          "births per index")
    ok = True
    vals = {}
    for c in (1, 2, 4):
        for ch in (2, 1):
            for bud in ("I", "II"):
                B = bound_vb(ch, bud, c)
                cr, v, v1 = crossover(B), lg(B(p2(128))), lg(B(1))
                mx, cv = per_query(B)
                vals[(c, ch, bud)] = v
                ok &= mx <= -128 and cv
                print(f"    c = {c} AC {'two chains' if ch == 2 else 'one chain '} {bud:2s}: crossover 2^{cr:.4f}; "
                      f"B(2^128) 2^{v:.6f}; B(1) 2^{v1:.3f}; max log2 B/Q {mx:.3f}")
    same = abs(vals[(1, 1, "I")] + 24.529242) < 5e-7 and abs(vals[(1, 1, "II")] + 16.530315) < 5e-7
    add = {}
    for bud in ("I", "II"):
        NA = BUDGETS[bud][0]
        eS, spf = NA * p2(-320), p2(40) * NA * p2(20) * 44 * p2(-320)      # N_X N_A N_beta 2^-n, Theorem RC
        Bp = bound_vb(1, bud, 1)
        Bs = lambda Q, Bp=Bp, eS=eS, spf=spf: Bp(Q) + (spf.sqrt() + 2 * D(Q) * eS.sqrt()) ** 2
        Bc = composed(Bs, bud)
        mx, cv = per_query(Bs)
        mxc, cvc = per_query(Bc)
        add[bud] = (lg(Bs(p2(128))), lg(Bc(p2(128))))
        ok &= mx <= -128 and cv and mxc <= -128 and cvc
        print(f"    c = 1 with a restore scan, printed bound + Pr[Spoof] (identical until Spoof) {bud:2s}: B(2^128) "
              f"2^{add[bud][0]:.6f}; with Lemma W 2^{add[bud][1]:.6f} / {mxc:.3f}")
    ok &= abs(add["I"][1] + 23.947031) < 5e-7 and abs(add["II"][1] + 15.947898) < 5e-7
    pre, com = {}, {}
    for bud in ("I", "II"):
        Bp = bound_presampled(bud)
        Bc = composed(Bp, bud)
        mx, cv = per_query(Bp)
        mxc, cvc = per_query(Bc)
        pre[bud], com[bud] = lg(Bp(p2(128))), lg(Bc(p2(128)))
        ok &= mx <= -128 and cv and mxc <= -128 and cvc
        print(f"    RC0 as written (Lambda and variant in the birth), pre-sampled re-count, one chain {bud:2s}: crossover "
              f"2^{crossover(Bp):.4f}; B(2^128) 2^{pre[bud]:.6f}; B(1) 2^{lg(Bp(1)):.3f}; max log2 B/Q {mx:.3f}; "
              f"with Lemma W 2^{com[bud]:.6f} / {mxc:.3f}")
    ok &= same and abs(pre["I"] + 24.527598) < 5e-7 and abs(pre["II"] + 16.530308) < 5e-7
    ok &= abs(com["I"] + 23.972237) < 5e-7 and abs(com["II"] + 15.974472) < 5e-7
    ok &= vals[(1, 1, "I")] < pre["I"] and vals[(1, 1, "II")] < pre["II"]
    check("c = 1 gives Theorem 1-Q' as printed (-24.529242 / -16.530315); with a restore scan, + Pr[Spoof] gives composed "
          "-23.947031 / -15.947898; the pre-sampled re-count (every case) gives -24.527598 / -16.530308, composed "
          "-23.972237 / -15.974472 (both as in that note's 5.6); all met; c = 2 and 4 meet the criterion", ok)


# ---------------------------------------------------------------- F1: Fork definitions
TAU = 3
TIMES = (None, 1, 2, 4)        # None: never; 1, 2 before the release time tau = 3; 4 after it


def runs():
    bodies = ("A", "B", "G")
    for valid_B in (False, True):                       # valid_B: B is a second valid body (content binding fails)
        valid = {"A": True, "B": valid_B, "G": False}
        for ct in itertools.product(TIMES, repeat=3):   # creation times of (H, A), (H, B), (H, G)
            pubs = [(None,) + tuple(t for t in TIMES[1:] if c is not None and t >= c) for c in ct]
            for pt in itertools.product(*pubs):
                blk = {x: (ct[i], pt[i]) for i, x in enumerate(bodies)}
                finals = [("H", x) for x in bodies if valid[x] and blk[x][0] is not None] + [("H'", "A")]
                for fin in finals:
                    yield valid, blk, fin


def first(blk, key, pred):
    cands = [(blk[x][key], i, x) for i, x in enumerate(("A", "B", "G"))
             if blk[x][key] is not None and blk[x][key] < TAU and pred(x)]
    return min(cands)[2] if cands else None


def fork(valid, blk, fin, rev):
    if rev == 9:
        bstar = first(blk, 0, lambda x: True)
    elif rev == 10:
        bstar = first(blk, 1, lambda x: True)
    else:
        bstar = first(blk, 1, lambda x: valid[x])
    return bstar is None or fin != ("H", bstar)


def f1():
    print("F1  Fork definitions on an exhaustive toy ledger (one height; release at time 3)")
    n = 0
    only9, only10, g_first, sub, av_fail, exact, n_avcb = [], [], [], True, [], True, 0
    for valid, blk, fin in runs():
        n += 1
        f9, f10, f11 = (fork(valid, blk, fin, r) for r in (9, 10, 11))
        if f9 and not f10:
            only9.append((blk, fin))
        if f10 and not f9:
            only10.append((blk, fin))
        if f10 and not f11:
            g_first.append((valid, blk, fin))
        if f11 and not f10:
            sub = False
        av = first(blk, 1, lambda x: valid[x]) is not None
        cb = not valid["B"]
        if f11 and not av and fin[0] == "H" and cb:
            av_fail.append((blk, fin))
        if av and cb:
            n_avcb += 1
            if f11 != (fin[0] != "H"):
                exact = False
    print(f"    runs: {n}; Fork r9 and not r10: {len(only9)}; Fork r10 and not r9: {len(only10)}; "
          f"Fork r10 and not r11: {len(g_first)}; runs with availability and binding: {n_avcb}")
    # the reviewer's example: a body created first and kept private, another published, the chain uses the latter
    rev_ex = any(b["G"][0] == 1 and b["G"][1] is None and b["A"][0] == 2 and b["A"][1] == 2 and f == ("H", "A")
                 for b, f in only9)
    late = any(b["A"][0] in (1, 2) and b["A"][1] == 4 and f == ("H", "A") for b, f in only10)
    garbage = len(g_first) > 0
    for valid, b, f in g_first:
        firstpub = first(b, 1, lambda x: True)
        garbage &= firstpub is not None and not valid[firstpub] and f == ("H", first(b, 1, lambda x: valid[x]))
    check("(a) revision 10 redefines Fork: the reviewer's private-body case is Fork under r9 only; a body created before "
          "and published after the release is Fork under r10 only", rev_ex and late)
    check("(b) every run that is Fork under r10 and not under r11 has another body published first, which r11 skips "
          "because it is invalid (the reviewer's garbage-body case)", garbage)
    check("(c) Fork under r11 implies Fork under r10 (r11 removes only the garbage-first cases)", sub)
    check("(d) without body availability: Fork with the signer's header in the final chain, one valid body, no binding "
          "failure", len(av_fail) > 0)
    check("(e) under availability and content binding, r11 Fork holds exactly when the final header differs", exact)


# ---------------------------------------------------------------- T1
def body(path, cut_markers):
    text = open(path, encoding="utf-8").read()
    for mk in cut_markers:
        i = text.find(mk)
        if i >= 0:
            text = text[:i]
    return text


def t1():
    print("T1  the notes' bodies (revision records excluded)")
    here = os.path.dirname(os.path.abspath(__file__))
    main = body(os.path.join(here, "PROOF-E2.md"), ["\n## 13. Revision 2"])
    qrom = body(os.path.join(here, "PROOF-E2-QROM.md"), ["\n## 13. Revision 2"])
    need = {
        "main: revision 11 header": ("Status: revision 11" in main),
        "main: valid published body": ("**published** before tau and is\n  **valid on** V(tau) below h" in main),
        "main: premise AV": ("**AV (pre-release body availability" in main),
        "main: premise CB": ("**CB (content binding" in main),
        "main: Fork redefined": ("Fork is redefined" in main and "proved directly" in main),
        "main: Fact F2": ("**Fact F2" in main),
        "main: DESC wording": ("no derivation label is reassigned to a different address or creation descriptor" in main),
        "main: recovery theorem pointer": ("recovery theorem" in main),
        "main: birth binding section": ("**Birth binding (revision 11" in main),
        "main: restore scan plus Pr[Spoof]": ("**plus Pr[Spoof]**" in main),
        "main: pre-sampled re-count as that note's Lemma BB": ("adopts as its **Lemma BB**" in main),
        "qrom: pre-sampled re-count covers every case": ("**The pre-sampled re-count covers every case**" in qrom),
        "qrom: pre-sampled counts item by item": ("**J <= N_A N_beta (L + K)**" in qrom and "r_max = 64 m L N_PV" in qrom),
        "qrom: revision 9 header": ("Status: revision 9 of this file" in qrom),
        "qrom: birth binding in AC": ("### 9.7 Birth binding" in qrom),
        "qrom: valid published": ("valid" in qrom and "published" in qrom and "AV" in qrom),
        "qrom: DESC wording": ("no derivation label is reassigned to a different address or creation descriptor" in qrom),
    }
    stale = {
        "main: revision 10's 'more case inside Fork' sentence": ("more case inside Fork: a header the signer accepted" in main),
        "main: 'Fork gains the unpublished-body case'": ("Fork gains the unpublished-body case" in main),
        "main: DESC clause (ii) as an active rule": ("(ii) no derivation label is reused across a recovery; (iii)" in main),
        "main: 'Alternative, not adopted'": ("*Alternative, not adopted.*" in main),
        "main: Fork bullet says 'By the release rule this means'": ("By the release rule this means" in main),
        "main: 'paired with the body of a block created before tau_g'": ("paired with the body of a block created before tau_g" in main),
        "qrom: DESC as an active rule 'no derivation label is reused across a recovery, and'": ("no derivation label is reused across a\nrecovery, and an ambiguous restore" in qrom),
        "qrom: 'needs an update of Lemmas L', D and the candidate counting of section 9; not done'": ("candidate counting of section 9; not done" in qrom),
        "main: E2E's Lemma BB described as pre-sampling": ("That note's own Lemma BB (its 5.6) instead pre-samples" in main),
        "qrom: E2E's Lemma BB described as pre-sampling": ("BB (its 5.6) pre-samples the whole birth space instead" in qrom),
        "main: Spoof inside eps_G' with the coupling as a live claim": ("Theorem RC, charged as N_X N_A N_beta 2^-n inside eps_G' (2^-222.5" in main),
        "qrom: Spoof inside eps_G' with the coupling as a live claim": ("charged as N_X N_A N_beta 2^-n inside eps_G' (2^-222.5" in qrom),
    }
    miss = [k for k, v in need.items() if not v]
    st = [k for k, v in stale.items() if v]
    print(f"    missing: {', '.join(miss) if miss else 'none'}; stale: {', '.join(st) if st else 'none'}")
    check("every revision-11 / revision-9 change is in the note it concerns, and none of the corrected passages remains",
          not miss and not st)


def main():
    desc = b1()
    b2()
    b3()
    b4()
    b5()
    b6()
    b7(desc)
    b8()
    f1()
    t1()
    print()
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")


if __name__ == "__main__":
    main()
