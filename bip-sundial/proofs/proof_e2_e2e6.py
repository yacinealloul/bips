"""Checks for PROOF-E2-E2E.md revision 6 (section 5) and PROOF-E2-QROM.md revision 10 (section 9.7), which answer the
recovery items of external review round 11 (its items 1 and 2).

Run with `python3 -I proof_e2_e2e6.py` (standard library only). Output saved as proof_e2_e2e6.out; a second run must
print the same bytes.

  G1  Two candidate programs of one label, sharing the subtree B: Pr[Prog1 = Prog2] = 2/N - 1/N^2 exactly (round 11).
      Revision 5's union counted 1/N per pair. The split used by revision 6: the leaf collision (1/N) is an owner tree
      collision (B_treeown+), the branch-output collision at distinct inputs ((1 - 1/N)/N) is in the union term.
  G2  Sorted branch inputs: an input (w1, w2) can be the branch input of at most 2 m N_beta (label, slot) pairs, and
      every alias between two owner branch inputs of different labels implies an owner output coincidence (exact toy).
  G3  The pool coupling (Lemma DP) on an exact toy: one label, three births, a masked branch oracle read by the
      adversary before issuance, every issuance policy that reads only the answers, a scan that reads every leaf and
      root afterwards. The run with a pre-sampled pool (one distinguished slot, the others assigned by a uniform
      bijection at issuance) has exactly the law of the real masked run; the per-label Lemma D of revision 5 (one value
      at setup, the other leaf values drawn at issuance) does not.
  G4  Theorem RC with the exceptional events charged (not Good', B_salt, B_treeown+): both budgets, Q = 1 and 2^128,
      max log2(Pr/Q); revision 5's projected figure for comparison; the exact excess over 2^-30 / 2^-22.
  G5  Lemma BB, repaired: (BAD_rest or Spoof) and not Fork; with Adv_fb (Theorem F) added; composed with Lemma W; the
      fit of the target set in N_T'; the honest fallback route (every potential leaf and root a target); the
      inadmissible honest-call route, printed for reference only.
  G6  Rounding: the Good' and B_treeown+ birthday exponents, printed upward.
  G7  The text of the two notes (revision 6 / revision 10 items present, the corrected passages gone).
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


def up(x, nd):
    """x rounded toward +infinity at nd decimals (an upper bound on an exponent)."""
    s = D(10) ** nd
    v = (D(repr(x)) * s).to_integral_value(rounding="ROUND_CEILING") / s
    return f"{v:.{nd}f}"


# ---------------------------------------------------------------- parameters (as in proof_e2_r11b.py)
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
N = p2(320)


def eps_s_bb(bud, n=320):
    NA = BUDGETS[bud][0]
    m = M_SALT
    parts = {"record fields 64 m L N_PV": 64 * m * L_MAX * N_PV, "candidate leaf N_A": NA,
             "chain m N_beta": m * N_BETA, "sorted branch 2 m N_beta": 2 * m * N_BETA}
    return max(parts.values()) * p2(-n), parts


def j_count(bud):
    return BUDGETS[bud][0] * N_BETA * (L_MAX + K_ADDR)


def not_good(bud, n=320):
    return j_count(bud) ** 2 * p2(-(n + 1))


def b_salt(bud):
    return BUDGETS[bud][0] ** 3 * p2(-257)


def treeown_plus(bud, b=320, extra=D(0)):
    NA, NT, _ = BUDGETS[bud]
    return (NT + extra + 2 * NA * N_BETA) ** 2 * p2(-(b + 1))


def spoof_masked(bud, n=320):
    return N_X * BUDGETS[bud][0] * N_BETA * p2(-n)


def rc_bound(bud, form="charged"):
    """Theorem RC. charged: revision 6 (exceptional events charged outside Lemma H); projected: revision 5's display."""
    eS, _ = eps_s_bb(bud)
    sm = spoof_masked(bud)
    consts = not_good(bud) + b_salt(bud) + treeown_plus(bud) if form == "charged" else D(0)

    def B(Q):
        Q = D(Q)
        return (sm.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def b_bb(bud, mode="pool", n=320, b=320, t_extra=D(0)):
    """Lemma BB, (BAD_rest or Spoof) and not Fork, AC one chain, D40.
    pool: revision 6 (Lemma DP; targets = N_T' values fixed at setup; B_treeown+ over N_T' + 2 N_A N_beta)
    alltrees: the honest fallback (every potential leaf and root a target, fixed at setup without any coupling)
    scanQ: the scan's tree evaluations counted as honest calls (not admissible: reference only)
    t_extra: extra targets (a distinguished leaf and root per potential label if N_T' did not already count them)"""
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    eS, _ = eps_s_bb(bud, n)
    chain_t = m * N_BETA
    scan = 2 * NA * N_BETA
    tree_t = NT + t_extra + (scan if mode == "alltrees" else D(0))
    owner_tree = NT + t_extra + scan
    extra_calls = scan if mode == "scanQ" else D(0)
    consts = b_salt(bud) + not_good(bud, n)

    def B(Q):
        Q = D(Q)
        Qs = Q + extra_calls
        eG = (Q * eS + 8 * (Qs + 1) ** 2 * (chain_t * p2(-n) + 64 * N_E * p2(-320) + tree_t * p2(-b))
              + 632 * (Qs + NI + 1) ** 3 * p2(-512) + owner_tree ** 2 * p2(-(b + 1)) + spoof_masked(bud, n))
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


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

    def B(Q):
        return ((Bin(Q) + dR + fb(Q)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def per_query(B):
    ts = [i / 2 for i in range(0, 257)]
    ys = [lg(B(p2(t))) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys), convex


def row(B):
    mx, cv = per_query(B)
    return lg(B(1)), lg(B(p2(128))), mx, cv


# ---------------------------------------------------------------- G1
def g1():
    print("G1  two candidate programs of one label (shared subtree B): exact collision probability")
    ok = True
    for n in range(2, 8):
        tot = hit = leaf = brn = 0
        for l1, l2 in itertools.product(range(n), repeat=2):
            if l1 == l2:                       # one branch input: one output, equal programs
                for o in range(n):
                    tot += n; hit += n; leaf += n
            else:                              # two distinct branch inputs: two independent outputs
                for o1, o2 in itertools.product(range(n), repeat=2):
                    tot += 1
                    if o1 == o2:
                        hit += 1; brn += 1
        p, pl, pb = Fr(hit, tot), Fr(leaf, tot), Fr(brn, tot)
        ok &= p == Fr(2, n) - Fr(1, n * n) and pl == Fr(1, n) and pb == Fr(n - 1, n * n)
        if n in (2, 4, 7):
            print(f"    N = {n}: Pr[Prog1 = Prog2] = {p} = 2/N - 1/N^2; leaf collision {pl} (B_treeown+), branch "
                  f"collision at distinct inputs {pb} (union term); revision 5 charged 1/N = {Fr(1, n)}")
    check("G1 Pr[Prog1 = Prog2] = 2/N - 1/N^2 for N = 2..7; the leaf part is an owner tree collision and the rest is "
          "the union term, so revision 6's split covers it", ok)


# ---------------------------------------------------------------- G2
def g2():
    print("G2  sorted branch inputs: candidates per input and aliases across labels (exact toy)")
    V, NB = 4, 2                               # values in [4], two labels, two slots each
    worst_ratio, alias_cfgs, alias_uncovered, cfgs = Fr(0), 0, 0, 0
    for B0, B1 in itertools.product(range(V), repeat=2):
        Bs = (B0, B1)
        m = max(Bs.count(x) for x in Bs)
        for pools in itertools.product(itertools.product(range(V), repeat=NB), repeat=2):
            cfgs += 1
            owner_in = {}
            for lab in range(2):
                for j in range(NB):
                    owner_in.setdefault(tuple(sorted((pools[lab][j], Bs[lab]))), set()).add((lab, j))
            for w in itertools.product(range(V), repeat=2):
                x = tuple(sorted(w))
                cnt = len(owner_in.get(x, ()))
                worst_ratio = max(worst_ratio, Fr(cnt, 2 * m * NB))
            alias = any(len({lab for lab, _ in v}) > 1 for v in owner_in.values())
            if alias:
                alias_cfgs += 1
                outs = [Bs[0], Bs[1]] + list(pools[0]) + list(pools[1])
                coinc = (B0 == B1 or any(s in (B0, B1) for s in pools[0] + pools[1])
                         or len(set(pools[0] + pools[1])) < 2 * NB)
                alias_uncovered += not coinc
    print(f"    {cfgs} configurations: largest (matching pairs) / (2 m N_beta) over every input = {worst_ratio}; "
          f"configurations with a cross-label alias {alias_cfgs}, of which without an owner output coincidence "
          f"{alias_uncovered}")
    for bud in ("I", "II"):
        _, parts = eps_s_bb(bud)
        print(f"    budget {bud:2}: 2 m N_beta = 2^{lg(parts['sorted branch 2 m N_beta']):.2f} candidates per input, "
              f"N_A = 2^{lg(parts['candidate leaf N_A']):.2f}; eps_S'^BB = 2^{lg(eps_s_bb(bud)[0]):.3f} (the N_A term)")
    ok = worst_ratio <= 1 and alias_uncovered == 0 and alias_cfgs > 0
    ok &= all(eps_s_bb(b)[1]["sorted branch 2 m N_beta"] < BUDGETS[b][0] for b in ("I", "II"))
    check("G2 at most 2 m N_beta candidates per sorted input; every cross-label alias is an owner output coincidence "
          "(inside B_treeown+); eps_S'^BB keeps its N_A maximum", ok)


# ---------------------------------------------------------------- G3
def g3():
    print("G3  the pool coupling on an exact toy (one label, three births, leaf values in [3], branch answers in [2])")
    NV, NB, NO = 3, 3, 2
    QUERIES = (0, 1)                           # the adversary's classical branch queries before issuance
    pts = range(NV)
    tables = list(itertools.product(range(NO), repeat=NV))

    def observe(lv, Hb, Rb, hidden, f):
        a = tuple(Rb[v] if v in hidden else Hb[v] for v in QUERIES)
        bstar = f[a]
        roots = tuple(Hb[x] for x in lv)       # the scan reads every leaf value and every root afterwards
        return (a, bstar, lv, roots)

    def law_real(f):
        out = {}
        for lv in itertools.product(pts, repeat=NB):
            for Hb in tables:
                for Rb in tables:
                    k = observe(lv, Hb, Rb, set(lv), f)
                    out[k] = out.get(k, 0) + 2
        return out

    def law_pool(f):
        out = {}
        for s in itertools.product(pts, repeat=NB):
            for Hb in tables:
                for Rb in tables:
                    a = tuple(Rb[v] if v in set(s) else Hb[v] for v in QUERIES)
                    bstar = f[a]
                    rest = [b for b in range(NB) if b != bstar]
                    for perm in itertools.permutations(range(1, NB)):     # uniform bijection onto slots 1, 2
                        pi = {bstar: 0}
                        pi.update(dict(zip(rest, perm)))
                        lv = tuple(s[pi[b]] for b in range(NB))
                        k = (a, bstar, lv, tuple(Hb[x] for x in lv))
                        out[k] = out.get(k, 0) + 1
        return out

    def law_naive(f):
        """Revision 5's per-label Lemma D: one value l at setup for the chosen birth; before issuance only the branch
        point over l is masked; the other leaf values are drawn at issuance."""
        out = {}
        for l in pts:
            for Hb in tables:
                for Rb in tables:
                    a = tuple(Rb[v] if v == l else Hb[v] for v in QUERIES)
                    bstar = f[a]
                    for fresh in itertools.product(pts, repeat=NB - 1):
                        it = iter(fresh)
                        lv = tuple(l if b == bstar else next(it) for b in range(NB))
                        k = (a, bstar, lv, tuple(Hb[x] for x in lv))
                        out[k] = out.get(k, 0) + 2
        return out

    def norm(d):
        t = sum(d.values())
        return {k: Fr(v, t) for k, v in d.items()}

    answers = list(itertools.product(range(NO), repeat=len(QUERIES)))
    n_pol = same_pool = diff_naive = 0
    for choice in itertools.product(range(NB), repeat=len(answers)):
        f = dict(zip(answers, choice))
        n_pol += 1
        r, p, nv = norm(law_real(f)), norm(law_pool(f)), norm(law_naive(f))
        same_pool += r == p
        diff_naive += r != nv
    # one statistic that shows the naive coupling's defect: Pr[the answer at a never-chosen leaf value's branch point
    # equals that root], for the constant policy (always birth 0) and query point 1
    f0 = {a: 0 for a in answers}
    stat = {}
    for name, law in (("real", law_real), ("pool", law_pool), ("naive", law_naive)):
        d = norm(law(f0))
        stat[name] = sum(pr for (a, bs, lv, roots), pr in d.items() if lv[1] == 1 and a[1] == roots[1])
    print(f"    {n_pol} issuance policies (functions of the two answers): pool law = real masked law for {same_pool}; "
          f"naive per-label Lemma D differs for {diff_naive}")
    print(f"    constant policy, Pr[leaf value of birth 1 is 1 and the pre-issuance answer at its branch point equals "
          f"its root]: real {stat['real']}, pool {stat['pool']}, naive {stat['naive']}")
    check("G3 the pre-sampled pool with a distinguished slot and a uniform bijection at issuance reproduces the real "
          "masked run exactly for every policy that reads only answers; revision 5's per-label Lemma D does not",
          same_pool == n_pol and diff_naive == n_pol and stat["real"] == stat["pool"] != stat["naive"])


# ---------------------------------------------------------------- G4
def g4():
    print("G4  Theorem RC: Pr[Spoof] with the exceptional events charged")
    out = {}
    for bud in ("I", "II"):
        Bc, Bp = rc_bound(bud, "charged"), rc_bound(bud, "projected")
        rc, rp = row(Bc), row(Bp)
        terms = {"not Good'": not_good(bud), "B_salt": b_salt(bud), "B_treeown+": treeown_plus(bud),
                 "masked union N_X N_A N_beta 2^-n": spoof_masked(bud)}
        print(f"    budget {bud:2} terms at Q = 1: " + "; ".join(f"{k} 2^{lg(v):.6f}" for k, v in terms.items()))
        print(f"    budget {bud:2} revision 5 (projected, as printed): 2^{rp[0]:.6f} at Q = 1, 2^{rp[1]:.9f} at 2^128, "
              f"max log2(Pr/Q) {rp[2]:.6f}")
        print(f"    budget {bud:2} revision 6 (charged)            : 2^{rc[0]:.6f} at Q = 1, 2^{rc[1]:.9f} at 2^128, "
              f"max log2(Pr/Q) {rc[2]:.6f}; convex {rc[3]}")
        target = -30 if bud == "I" else -22
        print(f"    budget {bud:2} at 2^128 the bound exceeds 2^{target} by a factor 1 + 2^{lg(Bc(p2(128)) / p2(target) - 1):.2f}")
        out[bud] = rc + (Bc(p2(128)) > p2(target),)
    ok = abs(out["I"][0] + 161) < 1e-6 and abs(out["II"][0] + 137) < 1e-6
    ok &= out["I"][4] and out["II"][4] and abs(out["I"][1] + 30) < 1e-6 and abs(out["II"][1] + 22) < 1e-6
    ok &= abs(out["I"][2] + 158) < 1e-6 and abs(out["II"][2] + 137) < 1e-6 and out["I"][3] and out["II"][3]
    check("G4 charged Spoof bound: about 2^-161 / 2^-137 at Q = 1 (the salt allowance dominates), slightly above "
          "2^-30 / 2^-22 at Q = 2^128, max log2(Pr/Q) -158.0 / -137.0: criterion met", ok)
    return out


# ---------------------------------------------------------------- G5
def g5():
    print("G5  Lemma BB repaired: (BAD_rest or Spoof) and not Fork, then with Adv_fb, then composed with Lemma W")
    res = {}
    for bud in ("I", "II"):
        NA, NT, _ = BUDGETS[bud]
        Bbb = b_bb(bud, "pool")
        Bbf = lambda Q, Bbb=Bbb, bud=bud: Bbb(Q) + adv_fb(bud)(Q)
        Bcomp = lemma_w(Bbb, bud, adv_fb(bud))
        Bfit = lemma_w(b_bb(bud, "pool", t_extra=2 * NA), bud, adv_fb(bud))
        Ball = lemma_w(b_bb(bud, "alltrees"), bud, adv_fb(bud))
        Bscan = lemma_w(b_bb(bud, "scanQ"), bud, adv_fb(bud))
        rows = {"(BAD_rest or Spoof) and not Fork": row(Bbb), "the same plus Adv_fb^Q = B_F(Q + V_F)": row(Bbf),
                "composed with Lemma W (v1, s = k_in = 320)": row(Bcomp),
                "composed, if 2 N_A extra targets were needed": row(Bfit),
                "fallback route: every potential leaf and root a target": row(Ball),
                "honest-call route (not admissible, reference only)": row(Bscan)}
        for k, (q1, q128, mx, cv) in rows.items():
            print(f"    budget {bud:2} {k:55s}: 2^{q1:.6f} at Q = 1, 2^{q128:.6f} at 2^128, max log2(B/Q) {mx:.6f}, "
                  f"convex {cv}")
        per_label = NT / NA
        print(f"    budget {bud:2} N_T' / N_A = {int(per_label)}: the targets of one label are its F3 subtree candidates "
              f"(one Leaf40(0xC8) value each) plus a distinguished leaf and root, so N_T' fits while the mean number of "
              f"candidates per label is at most {int(per_label) - 2}")
        res[bud] = rows
    ok = abs(res["I"]["(BAD_rest or Spoof) and not Fork"][1] + 24.527598) < 5e-7
    ok &= abs(res["II"]["(BAD_rest or Spoof) and not Fork"][1] + 16.530308) < 5e-7
    ok &= abs(res["I"]["composed with Lemma W (v1, s = k_in = 320)"][1] + 23.972237) < 5e-7
    ok &= abs(res["II"]["composed with Lemma W (v1, s = k_in = 320)"][1] + 15.974472) < 5e-7
    ok &= all(r[k][2] <= -128 and r[k][3] for r in res.values() for k in list(r)[:4])
    check("G5 the repaired Lemma BB keeps -24.527598 / -16.530308 and the composed -23.972237 / -15.974472 at "
          "Q = 2^128; every admissible row meets the criterion at both budgets", ok)
    fb = [res[b]["fallback route: every potential leaf and root a target"][2] for b in ("I", "II")]
    check("G5 the honest fallback route (no coupling) meets the criterion at budget I only: "
          f"{fb[0]:.2f} / {fb[1]:.2f}", fb[0] <= -128 < fb[1])
    return res


# ---------------------------------------------------------------- G6
def g6():
    print("G6  rounding of the birthday exponents (upper bounds must round up)")
    ok = True
    for bud in ("I", "II"):
        g, t = lg(not_good(bud)), lg(treeown_plus(bud))
        print(f"    budget {bud:2}: Pr[not Good'] < 2^{g:.6f}, printed 2^{up(g, 2)} (revision 5 printed 2^{g:.1f}, "
              f"below the bound); B_treeown+ <= 2^{t:.6f}, printed 2^{up(t, 2)} (revision 5: 2^{t:.1f})")
        ok &= D(up(g, 2)) >= D(repr(g)) and D(up(t, 2)) >= D(repr(t)) and round(g, 1) < g and round(t, 1) < t
    check("G6 -182.081841 / -166.081841 and -204.081136 / -188.081136 are printed as -182.08 / -166.08 and -204.08 / "
          "-188.08 (rounded up); the revision-5 one-decimal values were below the bounds", ok)


# ---------------------------------------------------------------- G7
def g7():
    print("G7  the text of PROOF-E2-E2E.md revision 6 and PROOF-E2-QROM.md revision 10")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    e2e = rd("PROOF-E2-E2E.md").split("## 9. Revision 2")[0]
    qrom = rd("PROOF-E2-QROM.md").split("## 13. Revision 2")[0]
    need = {
        "e2e": (e2e, ["revision 6", "external review round 11", "Lemma DP", "2/N - 1/N^2", "2 m N_beta",
                      "Scan_I", "first Spoof", "distinguished slot", "uniform bijection", "never issued",
                      "(BAD_rest or Spoof) and not Fork", "2^-182.08", "2^-204.08", "≈ 2^-30",
                      "proof_e2_e2e6.py", "B_treeown+", "-122.54", "gap limit", "reorganised"]),
        "qrom": (qrom, ["revision 10", "external review round 11", "Lemma DP", "distinguished slot",
                        "uniform bijection", "(BAD_rest or Spoof) and not Fork", "2^-182.08", "2^-204.08",
                        "≈ 2^-30", "proof_e2_e2e6.py"]),
    }
    gone = {
        "e2e": (e2e, ["so Prog(lambda, beta) is uniform given everything the adversary, the validators and the relays see",
                      "Pr[not Good'] < 2^-182.1", "at most 2^-204.1 (I)", "by **Lemma D per label**",
                      "2^-30.000 and 2^-22.000 at Q = 2^128", "approximately 2^-30"]),
        "qrom": (qrom, ["2^-182.1 (I) and", "at most 2^-204.1 (I)", "They are not targets of term (d), by Lemma D per "
                        "label"]),
    }
    miss = [(k, s) for k, (t, ps) in need.items() for s in ps if s not in t]
    stale = [(k, s) for k, (t, ps) in gone.items() for s in ps if s in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("G7 every round-11 recovery item is in the note it concerns, and none of the corrected passages remains",
          not miss and not stale)


if __name__ == "__main__":
    g1()
    g2()
    g3()
    g4()
    g5()
    g6()
    g7()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
