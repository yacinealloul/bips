"""Checks for PROOF-E2-E2E.md revision 7 (sections 5.5 and 5.6) and PROOF-E2-QROM.md revision 11 (section 9.7), which
make the correction accepted by external review round 12 for the quantitative recovery proof.

Run with `python3 -I proof_e2_e2e7.py` (standard library only). Output saved as proof_e2_e2e7.out; a second run must
print the same bytes.

  H1  The reference run, on two exact toys. Toy A: one label, two births, leaf and subtree values in [3], branch
      answers in [2], a pre-issuance query, an issuance that reads its answer, the issued leaf value and program
      published, a post-issuance query, 112 policies. Toy B: two labels with one birth each, values in [4], the label
      of the second never issued (the cross-label case), 6 policies. For each toy:
        (a) the swap C = R, D = H on the pool branch inputs and C = H, D = R elsewhere is, for every subtree value and
            leaf vector (hence every pool partition), a bijection of table pairs: it preserves the joint law;
        (b) on Gamma (no owner tree collision) the masked run M and the unhalted reference run Ref agree pointwise:
            transcript, Spoof, and the hidden-call indicator of every call;
        (c) off Gamma they can differ, only on a pool coincidence (Coinc'), and in toy A an answer other than p at the
            issued branch input reveals that the unheld slot repeats the issued one (round 12's counterexample);
        (d) in Ref the transcript is a function of the public data, the issued slot value and the tables C, D: an
            unheld slot never determines an answer;
        (e) the masses: Pr_M[Gamma and call k hidden] = Pr_Ref[Gamma and call k hidden] <= Pr_Ref[call k hidden] <=
            E[c(w, B) N_unheld / V] (the slot value uniform given the state), the toy form of 2 m N_beta 2^-n;
            after conditioning on Gamma the unheld slot is not uniform (it avoids the issued value), which the proof
            never claims;
        (f) the Spoof step: for every program X of the view and every unheld pair u,
            Pr_Ref[X = D(z_u) and z_u not open] = Pr_Ref[z_u not open] / NO exactly, so the union bound
            N_X N_unheld / NO holds for Pr_Ref[Spoof and not Coinc'] >= Pr_M[Spoof and Gamma].
  H2  The tree exception charged once outside the hybrid: r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2 (exact identity
      for the difference), and the outside-charged Lemma BB bound is below the printed one at every Q of the grid.
  H3  delta_R absorbed in the salt term: C(N_A, 3) (1 + 2^-63)^2 2^-256 + N_T'^2 2^-257 <= N_A^3 2^-257 at
      N_T' = 16 N_A, at both budgets (exact rationals) and for every N_A >= 2^32 (the ratio is decreasing in N_A).
  H4  The figures: charged Theorem RC, Lemma BB (BAD_rest or Spoof) and not Fork, the same with Adv_fb, composed
      with Lemma W; Q = 1, Q = 2^128, max log2(B/Q) and where it is reached, log2(B/Q) at 2^128; Theorem F; checked
      against the digits of external review round 12 at 9 decimals.
  H5  The budget cap TB: N_T' = 16 N_A = 14 N_A candidate subtree evaluations plus two reserved values per label.
  H6  The text of the two notes (revision 7 / revision 11 items present, the corrected passages gone).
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
N_PV = 44
N_BETA = p2(20) * N_PV
N_X = p2(40)
V_F = 1237


def eps_s_bb(bud, n=320):
    NA = BUDGETS[bud][0]
    m = M_SALT
    return max(64 * m * L_MAX * N_PV, NA, m * N_BETA, 2 * m * N_BETA) * p2(-n)


def not_good(bud, n=320):
    return (BUDGETS[bud][0] * N_BETA * (L_MAX + K_ADDR)) ** 2 * p2(-(n + 1))


def b_salt(bud):
    return BUDGETS[bud][0] ** 3 * p2(-257)


def treeown_plus(bud, b=320):
    NA, NT, _ = BUDGETS[bud]
    return (NT + 2 * NA * N_BETA) ** 2 * p2(-(b + 1))


def spoof_masked(bud, n=320):
    return N_X * BUDGETS[bud][0] * N_BETA * p2(-n)


def rc_bound(bud):
    """Theorem RC (ii), revision 7: the exceptional events of Gamma charged outside, Lemma H projected on Gamma."""
    eS = eps_s_bb(bud)
    sm = spoof_masked(bud)
    consts = not_good(bud) + b_salt(bud) + treeown_plus(bud)
    return lambda Q: (sm.sqrt() + 2 * D(Q) * eS.sqrt()) ** 2 + consts


def bb_parts(bud, n=320, b=320):
    """Lemma BB: returns (a(Q), r, consts, h(Q)) with eps_G'^BB = a + r, r the B_treeown+ term."""
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    eS = eps_s_bb(bud, n)
    r = treeown_plus(bud, b)

    def a(Q):
        Q = D(Q)
        return (Q * eS + 8 * (Q + 1) ** 2 * (m * N_BETA * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
                + 632 * (Q + NI + 1) ** 3 * p2(-512) + spoof_masked(bud, n))
    return a, r, b_salt(bud) + not_good(bud, n), (lambda Q: 2 * D(Q) * eS.sqrt())


def b_bb(bud):
    """The printed display: B_treeown+ inside eps_G'^BB."""
    a, r, c, h = bb_parts(bud)
    return lambda Q: ((a(Q) + r).sqrt() + h(Q)) ** 2 + c


def b_bb_outside(bud):
    """The form the revision-7 proof gives: B_treeown+ charged once, outside the hybrid."""
    a, r, c, h = bb_parts(bud)
    return lambda Q: (a(Q).sqrt() + h(Q)) ** 2 + r + c


def adv_fb(bud, shift=V_F):
    NT = BUDGETS[bud][1]
    bmask = NT * OWNER_POINTS_PER_LEAF * p2(-320)

    def A(Q):
        Q = D(Q) + shift
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return A


def lemma_w(Bin, bud, fb, s=320, k_in=320):
    NW = N_W_OF[bud]
    NT = BUDGETS[bud][1]
    es = NW * (p2(-s) + p2(-k_in))
    de = NW ** 2 * (p2(-(s + 1)) + p2(-(k_in + 1)))
    dR = NT ** 2 * p2(-257)
    return lambda Q: ((Bin(Q) + dR + fb(Q)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de


GRID = [i / 2 for i in range(0, 257)]


def per_query(B):
    ys = [lg(B(p2(t))) - t for t in GRID]
    i = max(range(len(ys)), key=lambda j: ys[j])
    convex = all(ys[j - 1] - 2 * ys[j] + ys[j + 1] >= -1e-9 for j in range(1, len(ys) - 1))
    return ys[i], GRID[i], convex


def row(B):
    mx, at, cv = per_query(B)
    return lg(B(1)), lg(B(p2(128))), mx, at, lg(B(p2(128))) - 128, cv


# ---------------------------------------------------------------- H1: the reference run on exact toys
def sortp(a, b):
    return (a, b) if a <= b else (b, a)


def run_m(pol, s, B, H, R, labels, V):
    """The masked run with real leaf values. Hidden branch inputs: the pool inputs of the pairs not yet created
    ("at least one pair" rule). Owner evaluations read H."""
    pool = {u: sortp(s[u], B[u[0]]) for u in labels}
    hid0 = set(pool.values())
    q1 = pol["q1"](B, V)
    if q1 is None:
        a1, h1 = None, False
    else:
        h1 = q1 in hid0
        a1 = R[q1] if h1 else H[q1]
    bst = pol["f"](a1)
    star = (0, bst)
    zs = pool[star]
    sst = s[star]
    p = H[zs]
    unc = [u for u in labels if u != star]
    hid1 = {pool[u] for u in unc}
    q2 = pol["q2"](B, sst, p, V)
    h2 = q2 in hid1
    a2 = R[q2] if h2 else H[q2]
    view = {p, pol["X"](a1, a2, p)}
    spoof = any(x == H[pool[u]] for x in view for u in unc)
    return (a1, bst, sst, p, a2), spoof, h1, h2


def run_ref(pol, s, B, C, Dt, labels, V):
    """The unhalted issued-only reference run: two branch tables; an input not open is answered from C; the issued
    input opens at issuance, its program is D there, and later calls there read D."""
    pool = {u: sortp(s[u], B[u[0]]) for u in labels}
    hid0 = set(pool.values())
    q1 = pol["q1"](B, V)
    if q1 is None:
        a1, h1 = None, False
    else:
        h1 = q1 in hid0
        a1 = C[q1]
    bst = pol["f"](a1)
    star = (0, bst)
    zs = pool[star]
    sst = s[star]
    p = Dt[zs]
    opened = {zs}
    unc = [u for u in labels if u != star]
    hid1 = {pool[u] for u in unc}
    q2 = pol["q2"](B, sst, p, V)
    h2 = q2 in hid1
    a2 = Dt[q2] if q2 in opened else C[q2]
    view = {p, pol["X"](a1, a2, p)}
    spoof = any(x == Dt[pool[u]] for x in view for u in unc)
    per = {}
    for xi, x in enumerate(sorted(view)):
        for u in unc:
            per[(xi, u)] = (x == Dt[pool[u]] and pool[u] not in opened, pool[u] not in opened)
    return (a1, bst, sst, p, a2), spoof, h1, h2, per


def toy(name, V, NO, labels, n_births0, rel_of, policies, slot_is_free):
    """Exact enumeration. labels: list of pairs (label, birth); label 0 is issued, others never.
    rel_of(B, s): the branch inputs the runs can read (all pool inputs included); tables are drawn on it."""
    nlab = 1 + max(l for l, _ in labels)
    tot = 0
    swap_ok = True
    agree_ok = True
    diff_only_coinc = True
    n_diff = 0
    reveal = {"a2!=p": 0, "and slot repeats": 0}
    stats = {pi: {"MG1": 0, "RG1": 0, "R1": 0, "MG2": 0, "RG2": 0, "R2": 0, "B1": Fr(0), "B2": Fr(0),
                  "MGs": 0, "RGs": 0, "Rsnc": 0} for pi in range(len(policies))}
    per_ok = True
    inv = {}
    inv_ok = True
    cond_g = {"unheld = issued": 0, "all": 0}
    w = 0
    for B in itertools.product(range(V), repeat=nlab):
        for sv in itertools.product(range(V), repeat=len(labels)):
            s = dict(zip(labels, sv))
            rel = rel_of(B, s)
            pool = {u: sortp(s[u], B[u[0]]) for u in labels}
            P = set(pool.values())
            vals = list(B) + list(sv)
            leaf_distinct = len(set(vals)) == len(vals)
            coinc = len(P) < len(labels)
            images = set()
            n_rel = len(rel)
            for Hv in itertools.product(range(NO), repeat=n_rel):
                H = dict(zip(rel, Hv))
                roots_distinct = len({H[z] for z in P}) == len(P)
                gamma = leaf_distinct and roots_distinct
                for Rv in itertools.product(range(NO), repeat=n_rel):
                    R = dict(zip(rel, Rv))
                    C = {z: (R[z] if z in P else H[z]) for z in rel}
                    Dt = {z: (H[z] if z in P else R[z]) for z in rel}
                    images.add((tuple(C[z] for z in rel), tuple(Dt[z] for z in rel)))
                    tot += 1
                    for pi, pol in enumerate(policies):
                        m = run_m(pol, s, B, H, R, labels, V)
                        r = run_ref(pol, s, B, C, Dt, labels, V)
                        st = stats[pi]
                        same = m == r[:4]
                        if gamma and not same:
                            agree_ok = False
                        if not same:
                            n_diff += 1
                            diff_only_coinc &= coinc
                        if pol.get("attack") and m[0][4] != m[0][3]:
                            reveal["a2!=p"] += 1
                            star = (0, m[0][1])
                            reveal["and slot repeats"] += any(pool[u] == pool[star] for u in labels if u != star)
                        st["MG1"] += gamma and m[2]
                        st["RG1"] += gamma and r[2]
                        st["R1"] += r[2]
                        st["MG2"] += gamma and m[3]
                        st["RG2"] += gamma and r[3]
                        st["R2"] += r[3]
                        st["MGs"] += gamma and m[1]
                        st["RGs"] += gamma and r[1]
                        st["Rsnc"] += (not coinc) and r[1]
                        # the bound E[c(w, B) N_unheld / V] for each call (slot values uniform given the state)
                        bst = r[0][1]
                        for key, q, unc in (("B1", pol["q1"](B, V), labels),
                                            ("B2", pol["q2"](B, r[0][2], r[0][3], V),
                                             [u for u in labels if u != (0, bst)])):
                            if q is None:
                                continue
                            c = sum(1 for u in unc if B[u[0]] in q)
                            st[key] += Fr(c, V)
                        for k2, (hit, free) in r[4].items():
                            st.setdefault(("per", k2), [0, 0])
                            st[("per", k2)][0] += hit
                            st[("per", k2)][1] += free
                        # invariance: Ref's transcript is a function of (B, issued birth, issued slot, C, D on rel)
                        kk = (pi, B, bst, r[0][2], tuple(sorted((z, C[z], Dt[z]) for z in rel if slot_is_free(z, B, r[0][2]))))
                        if kk in inv and inv[kk] != r[0]:
                            inv_ok = False
                        inv[kk] = r[0]
                        if pi == 0 and gamma and n_births0 > 1:
                            cond_g["all"] += 1
                            cond_g["unheld = issued"] += any(s[u] == r[0][2] for u in labels if u[0] == 0 and u != (0, bst))
            swap_ok &= len(images) == NO ** (2 * n_rel)
    for pi, st in stats.items():
        for k, v in st.items():
            if isinstance(k, tuple) and k[0] == "per":
                per_ok &= Fr(v[0], tot) == Fr(v[1], tot * NO)
    mass_ok = all(st["MG1"] == st["RG1"] <= st["R1"] and st["MG2"] == st["RG2"] <= st["R2"]
                  and Fr(st["R1"], tot) <= st["B1"] / tot and Fr(st["R2"], tot) <= st["B2"] / tot
                  and st["MGs"] == st["RGs"] <= st["Rsnc"] for st in stats.values())
    print(f"    toy {name}: {tot} outcomes (subtree values, leaf vector, two tables on the readable inputs), "
          f"{len(policies)} policies")
    print(f"      (a) swap preserves the joint law for every pool partition: {swap_ok}")
    print(f"      (b) M and Ref agree pointwise on Gamma (transcript, Spoof, hidden-call indicators): {agree_ok}")
    print(f"      (c) disagreements off Gamma: {n_diff} (policy, outcome) pairs, all on Coinc': {diff_only_coinc}"
          + (f"; attack policy: answer at the issued input != p in {reveal['a2!=p']} outcomes, the unheld slot repeats "
             f"the issued one in {reveal['and slot repeats']}" if any(p.get("attack") for p in policies) else ""))
    print(f"      (d) Ref's transcript never depends on an unheld slot: {inv_ok}")
    st0 = stats[0]
    print(f"      (e) policy 0: Pr_M[Gamma, call 1 hidden] = {Fr(st0['MG1'], tot)} = Pr_Ref[Gamma, ...] "
          f"<= Pr_Ref[call 1 hidden] = {Fr(st0['R1'], tot)} <= {st0['B1'] / tot}; call 2: {Fr(st0['MG2'], tot)} <= "
          f"{Fr(st0['R2'], tot)} <= {st0['B2'] / tot}; all policies: {mass_ok}")
    if cond_g["all"]:
        print(f"      (e) after conditioning on Gamma, Pr_Ref[the unheld slot equals the issued value | Gamma] = "
              f"{Fr(cond_g['unheld = issued'], cond_g['all'])} (1/{V} without conditioning): not uniform, never "
              f"claimed")
    print(f"      (f) Pr_Ref[X = D(z_u), z_u not open] = Pr_Ref[z_u not open] / {NO} for every program X and unheld "
          f"pair u, every policy: {per_ok}; Pr_M[Spoof and Gamma] = {Fr(st0['MGs'], tot)} <= "
          f"Pr_Ref[Spoof and not Coinc'] = {Fr(st0['Rsnc'], tot)}")
    return swap_ok and agree_ok and diff_only_coinc and inv_ok and mass_ok and per_ok and n_diff > 0, reveal


def h1():
    print("H1  the reference run Ref with two branch tables, coupled to the masked run M (exact toys)")
    FIX = (0, 1)
    # toy A: one label, two births, values in [3], answers in [2]
    V = 3
    q1s = [lambda B, V, x=x: sortp(x, B[0]) for x in range(V)] + [lambda B, V: FIX]
    fs = [lambda a: 0, lambda a: 1, lambda a: a, lambda a: 1 - a]
    q2s = ([lambda B, s, p, V: sortp(s, B[0])]
           + [lambda B, s, p, V, d=d: sortp((s + d) % V, B[0]) for d in (1, 2)]
           + [lambda B, s, p, V, x=x: sortp(x, B[0]) for x in range(V)] + [lambda B, s, p, V: FIX])
    pols = []
    for q2i, q1, f in itertools.product(range(len(q2s)), q1s, fs):
        pols.append({"q1": q1, "f": f, "q2": q2s[q2i], "X": lambda a1, a2, p: a2, "attack": q2i == 0})
    labels = [(0, 0), (0, 1)]
    rel_a = lambda B, s: sorted({sortp(x, B[0]) for x in range(V)} | {FIX})
    free_a = lambda z, B, sst: True
    okA, revA = toy("A", V, 2, labels, 2, rel_a, pols, free_a)
    # toy B: two labels, one birth each, the second never issued, values in [4]
    V = 4
    q2s = [lambda B, s, p, V: sortp(s, B[0]), lambda B, s, p, V: sortp(s, B[1]), lambda B, s, p, V: FIX]
    polsB = []
    for q2i, X in itertools.product(range(3), (lambda a1, a2, p: a2, lambda a1, a2, p: p)):
        polsB.append({"q1": lambda B, V: None, "f": lambda a: 0, "q2": q2s[q2i], "X": X, "attack": q2i == 0})
    labelsB = [(0, 0), (1, 0)]
    rel_b = lambda B, s: sorted({sortp(s[(0, 0)], B[0]), sortp(s[(1, 0)], B[1]), sortp(s[(0, 0)], B[1]), FIX})
    # Ref may read only the issued input, the post-issuance query and FIX; the never-issued label's pool input is
    # excluded from the invariance key unless it coincides with one of them
    free_b = lambda z, B, sst: z in (sortp(sst, B[0]), sortp(sst, B[1]), FIX)
    okB, revB = toy("B", V, 2, labelsB, 1, rel_b, polsB, free_b)
    check("H1 the swap preserves the joint law for every pool partition; M and the unhalted issued-only Ref agree "
          "pointwise on Gamma; they differ only on Coinc' (round 12's counterexample, within and across labels); "
          "in Ref no unheld slot determines an answer; the projected masses and the Spoof step are bounded by the "
          "reference quantities", okA and okB and revA["a2!=p"] == revA["and slot repeats"] > 0
          and revB["a2!=p"] == revB["and slot repeats"] > 0)


# ---------------------------------------------------------------- H2
def h2():
    print("H2  the tree exception charged once outside the hybrid")
    ok = True
    # (sqrt(a + r) + h)^2 - (r + (sqrt(a) + h)^2) = 2 h (sqrt(a + r) - sqrt(a)) >= 0, checked on a rational grid
    for a, r, h in itertools.product((D(0), D(1) / 7, D(3), D(10) ** -30), (D(0), D(2) / 3, D(10) ** -40),
                                     (D(0), D(1) / 5, D(10) ** 20)):
        lhs = r + (a.sqrt() + h) ** 2
        rhs = ((a + r).sqrt() + h) ** 2
        diff = rhs - lhs - 2 * h * ((a + r).sqrt() - a.sqrt())
        ok &= lhs <= rhs * (1 + D(10) ** -50) and abs(diff) <= D(10) ** -35 * max(D(1), rhs)
    worst = None
    for bud in ("I", "II"):
        Bp, Bo = b_bb(bud), b_bb_outside(bud)
        for t in GRID:
            q = p2(t)
            gap = lg(Bp(q)) - lg(Bo(q))
            ok &= Bo(q) <= Bp(q)
            worst = gap if worst is None else min(worst, gap)
        print(f"    budget {bud:2}: outside-charged 2^{lg(Bo(1)):.9f} at Q = 1, 2^{lg(Bo(p2(128))):.9f} at 2^128; printed "
              f"2^{lg(Bp(1)):.9f} / 2^{lg(Bp(p2(128))):.9f}")
    print(f"    smallest gap log2(printed) - log2(outside-charged) over both budgets and the grid: {worst:.3e} (>= 0)")
    check("H2 r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2, so the printed Lemma BB expression is a conservative upper "
          "bound on the outside-charged form at every Q of the grid", ok and worst >= 0)


# ---------------------------------------------------------------- H3
def comb3(n):
    return n * (n - 1) * (n - 2) // 6


def h3():
    print("H3  delta_R absorbed in the salt term (exact rationals)")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        NT = 16 * NA
        lhs = Fr(comb3(NA)) * (1 + Fr(1, 2 ** 63)) ** 2 / Fr(2 ** 256) + Fr(NT * NT, 2 ** 257)
        rhs = Fr(NA ** 3, 2 ** 257)
        ratio = lhs / rhs
        ok &= lhs <= rhs
        print(f"    budget {bud:2}: (C(N_A, 3) (1 + 2^-63)^2 2^-256 + N_T'^2 2^-257) / (N_A^3 2^-257) = "
              f"{float(ratio):.12f}")
    # for N_A >= 2^32: ratio <= (1/3)(1 + 2^-63)^2 + 256 / N_A <= (1/3)(1 + 2^-62 + 2^-126) + 2^-24 < 1
    bound = Fr(1, 3) * (1 + Fr(1, 2 ** 63)) ** 2 + Fr(256, 2 ** 32)
    ok &= bound < 1
    print(f"    every N_A >= 2^32: the ratio is at most (1/3)(1 + 2^-63)^2 + 256 / N_A <= {float(bound):.12f} < 1")
    check("H3 C(N_A, 3) (1 + 2^-63)^2 2^-256 + N_T'^2 2^-257 <= N_A^3 2^-257 at N_T' = 16 N_A for every N_A >= 2^32, "
          "so the printed Pr[B_salt] term absorbs delta_R in E_ideal", ok)


# ---------------------------------------------------------------- H4
REVIEW = {
    ("RC", "I"): ("-160.999999350", None), ("RC", "II"): ("-136.999999997", None),
    ("BB", "I"): ("-160.999999350", "-24.527598014"), ("BB", "II"): ("-136.999999997", "-16.530308199"),
    ("composed", "I"): ("-160.999999178", "-23.972236621"), ("composed", "II"): ("-136.999999997", "-15.974472112"),
}


def h4():
    print("H4  the figures (Q = 1; Q = 2^128; max log2(B/Q) over 1 <= Q <= 2^128 and its location; log2(B/Q) at 2^128)")
    ok = True
    res = {}
    for bud in ("I", "II"):
        rows = {"RC": rc_bound(bud), "BB": b_bb(bud),
                "BB plus Adv_fb": (lambda Q, bud=bud: b_bb(bud)(Q) + adv_fb(bud)(Q)),
                "BB outside-charged": b_bb_outside(bud),
                "composed": lemma_w(b_bb(bud), bud, adv_fb(bud)),
                "composed outside-charged": lemma_w(b_bb_outside(bud), bud, adv_fb(bud)),
                "Theorem F, B_F(Q + V_F)": adv_fb(bud)}
        for k, B in rows.items():
            q1, q128, mx, at, at128, cv = row(B)
            res[(k, bud)] = (q1, q128, mx, at, at128, cv)
            print(f"    budget {bud:2} {k:26s}: 2^{q1:.9f} at Q = 1, 2^{q128:.9f} at 2^128; max log2(B/Q) {mx:.9f} at "
                  f"Q = 2^{at:g}; log2(B/Q) at 2^128 {at128:.6f}; convex {cv}")
            if k != "Theorem F, B_F(Q + V_F)":
                ok &= mx <= -128 and cv
        tgt = -30 if bud == "I" else -22
        exc = rows["RC"](p2(128)) / p2(tgt) - 1
        print(f"    budget {bud:2} Theorem RC at 2^128 exceeds 2^{tgt} by a factor 1 + 2^{lg(exc):.2f}")
        ok &= exc > 0 and lg(exc) < -90
    print("    external review round 12 digits (9 decimals): ", end="")
    match = []
    for (k, bud), (r1, r128) in REVIEW.items():
        q1, q128 = res[(k, bud)][0], res[(k, bud)][1]
        m1 = f"{q1:.9f}" == r1
        m128 = r128 is None or f"{q128:.9f}" == r128
        match.append(m1 and m128)
    print("all match" if all(match) else f"MISMATCH {match}")
    ok &= all(match)
    ok &= f"{res[('composed', 'II')][4]:.6f}" == "-143.974472"
    ok &= f"{res[('Theorem F, B_F(Q + V_F)', 'I')][1]:.9f}" == "-59.456893394"
    ok &= abs(res[("RC", "I")][1] + 30) < 1e-6 and abs(res[("RC", "II")][1] + 22) < 1e-6
    print(f"    budget II composed: max log2(B/Q) {res[('composed', 'II')][2]:.9f} at Q = 2^{res[('composed', 'II')][3]:g}; "
          f"log2(B/Q) at 2^128 = {res[('composed', 'II')][4]:.6f}")
    check("H4 charged RC, Lemma BB and the composed bound reproduce external review round 12's digits "
          "(-160.999999350 / -136.999999997; -24.527598014 / -16.530308199; -160.999999178 / -136.999999997; "
          "-23.972236621 / -15.974472112; -143.974472 at 2^128, budget II; F -59.456893394); every row meets the "
          "criterion and is convex on the grid", ok)
    return res


# ---------------------------------------------------------------- H5
def h5():
    print("H5  the budget cap TB")
    ok = True
    for bud in ("I", "II"):
        NA, NT, _ = BUDGETS[bud]
        ok &= NT == 16 * NA and 14 * NA + 2 * NA == NT
        print(f"    budget {bud:2}: N_T' = 2^{lg(NT):.0f} = 16 N_A = 14 N_A (candidate subtree evaluations, total cap) + "
              f"2 N_A (distinguished slot value and its root, reserved per label)")
    check("H5 TB as a cap on the experiment fits N_T' exactly at both budgets", ok)


# ---------------------------------------------------------------- H6
def h6():
    print("H6  the text of PROOF-E2-E2E.md revision 7 and PROOF-E2-QROM.md revision 11")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    e2e = rd("PROOF-E2-E2E.md").split("## 9. Revision 2")[0]
    qrom = rd("PROOF-E2-QROM.md").split("## 13. Revision 2")[0]
    need = {
        "e2e": (e2e, ["revision 7", "external review round 12", "Gamma = Good' and not B_salt and not B_treeown+",
                      "reference run Ref", "two independent uniform tables C and D", "C = R and D = H",
                      "there exists a scanned view containing such a program", "I_root and R_t",
                      "W9", "W10-F3", "Premises of (ii)", "delta_R", "(1 + 2^-63)^2",
                      "r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2", "14 N_A", "proof_e2_e2e7.py",
                      "-160.999999350", "-136.999999997", "-23.972236621", "-15.974472112", "-143.974472",
                      "an uncreated pair of another label", "without claiming", "Corollary P'"]),
        "qrom": (qrom, ["revision 11", "external review round 12", "Gamma = Good' and not B_salt and not B_treeown+",
                        "reference run Ref", "C = R and D = H", "r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2",
                        "14 N_A", "proof_e2_e2e7.py", "-24.527598014", "-16.530308199",
                        "an uncreated pair of another label"]),
    }
    gone = {
        "e2e": (e2e, ["is the event that some D40 program in **every chain view any restore scan reads**",
                      "equal their values in the pool run, where the pool values are i.i.d. and independent of the "
                      "adversary's registers, and they are computed there",
                      "the pool values are i.i.d. and independent of the adversary's registers in the pool run, so "
                      "this part needs no projection",
                      "and a binding made off Spoof is never withdrawn or changed by a later one",
                      "c' another owner input (another label's candidate leaf, a subtree leaf) is B_treeown+",
                      "so TB holds while labels average at most 14 candidates"]),
        "qrom": (qrom, ["met at N_T' = 16 N_A while labels average at most 14 F3 candidates",
                        "another birth's candidate leaf input (a call in S', event (a)), another owner input (event (f))",
                        "the mass with i.i.d. pool values, no projection"]),
    }
    miss = [(k, s) for k, (t, ps) in need.items() for s in ps if s not in t]
    stale = [(k, s) for k, (t, ps) in gone.items() for s in ps if s in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("H6 every round-12 recovery item is in the note it concerns, and none of the corrected passages remains",
          not miss and not stale)


if __name__ == "__main__":
    h1()
    h2()
    h3()
    h4()
    h5()
    h6()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
