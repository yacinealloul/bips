"""Internal check 11: independent checks of PROOF-E2.md revision 15, PROOF-E2-QROM.md revision 13 and
PROOF-E2-E2E.md revision 9 (the answers to external review round 14).

Run with `python3 -I -B proof_e2_check11.py` (standard library only); a second run prints the same bytes.
Written without reading the authors' toy code beyond its output; the models below differ from theirs (two releases,
four publication times, a non-strict variant of the creation body, a masked-verdict pass, a separate common-weight
toy and a separate salt toy).

K1  Lemma FP on an exhaustive two-release, two-height toy ledger (real traces: honest verdicts are correct).
K2  The inclusions of the charge: Fork_P in Fork or not LP0; not LP0 in not TD and in (not TV or not CB);
    Fork in CPF or not AV or not CB.
K3  Extraction A2 and B2 for Fork_P with arbitrary (masked) verdicts; unfrozen procedure U.
K4  Strictness: with a creation body read "published at or before tau", Lemma FP fails on LP0 runs.
K5  Common weights on an exact one-call toy with an observation correlated with not Good'.
K6  The fresh-salt coupling on exact capped-setup toys.
K7  Figures: N_e, record terms, content binding integers, Rep_K, eps_TB constants, RC / BB / composed / Theorem F,
    the room left for a binding allowance and the crossover with the generic binding bound.
K8  Text: places in the three notes that still carry the semantic Fork, TD-conditional or stale wording.
"""
import itertools
import os
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 110
D = Decimal
HERE = os.path.dirname(os.path.abspath(__file__))
RES = []


def out(s=""):
    print(s)


def verdict(tag, ok, text):
    RES.append(bool(ok))
    out(("  PASS  " if ok else "  FAIL  ") + tag + " " + text)


LN2 = D(2).ln()


def lg(x):
    return D(x).ln() / LN2


def two(e):
    return D(2) ** e


# ---------------------------------------------------------------------------------------------------------------- toy
N_ = 9            # "never" (after every time of the toy)
TAUS = (1, 2)     # release rho1 at tau = 1, release rho2 at tau = 2; both views hold headers H0, H1
PUBS = (0, 1, 2, N_)
VTS = (0, 1, N_)  # verdict times; 2 and later are all "not strictly before either release"


def h0_cands():
    res = []
    for p in PUBS:
        for v in (0, 1):
            for t in VTS:
                if t != N_ and (p == N_ or t < p):
                    continue
                res.append((p, v, t))
    return res


def h1_cands(pa, pb):
    res = []
    for p in PUBS:
        for va, vb in itertools.product((0, 1), repeat=2):
            for ta in VTS:
                if ta != N_ and (p == N_ or pa == N_ or ta < max(p, pa)):
                    continue
                for tb in VTS:
                    if tb != N_ and (p == N_ or pb == N_ or tb < max(p, pb)):
                        continue
                    res.append((p, (va, vb), (ta, tb)))
    return res


# A run: C0 = {0: (p, v, t), 1: (p, v, t)} for a0, b0; C1 = {0: (p, (v_on_a0, v_on_b0), (t_on_a0, t_on_b0)), 1: ...}
# Judgments J: in a real trace the honest verdict equals validity; in a masked pass it is arbitrary.

def before(p, tau, strict):
    return p < tau if strict else p <= tau


def ordered(C, tau, strict):
    return sorted((i for i in (0, 1) if before(C[i][0], tau, strict)), key=lambda i: (C[i][0], i))


def val0(C0, i):
    return C0[i][1]


def val1(C1, i, pre):
    return C1[i][1][pre]


def first_valid0(C0, tau, strict=True):
    for i in ordered(C0, tau, strict):
        if C0[i][1]:
            return i
    return None


def first_valid1(C1, pre, tau, strict=True):
    for i in ordered(C1, tau, True if strict else False):
        if C1[i][1][pre]:
            return i
    return None


def star(C0, C1, tau, strict=True):
    s0 = first_valid0(C0, tau, strict)
    s1 = None if s0 is None else first_valid1(C1, s0, tau, strict)
    return (s0, s1)


def proc(C0, C1, J0, J1, lim):
    # earliest candidate published strictly before lim with a positive (judged) verdict given strictly before lim
    p0 = None
    for i in ordered(C0, lim, True):
        if C0[i][2] < lim and J0[i]:
            p0 = i
            break
    if p0 is None:
        return (None, None)
    p1 = None
    for i in ordered(C1, lim, True):
        if C1[i][2][p0] < lim and J1[i][p0]:
            p1 = i
            break
    return (p0, p1)


def td_h(cands, tau, vt, val):
    od = ordered(cands, tau, True)
    # (b): every candidate judged invalid before tau (or none)
    if all(vt(i) < tau and not val(i) for i in od):
        return True
    for k, i in enumerate(od):
        if vt(i) < tau and val(i):
            return all(vt(j) < tau and not val(j) for j in od[:k])
    return False


def tv_h(cands, tau, vt, val):
    return any(vt(i) < tau and val(i) for i in ordered(cands, tau, True))


def lcb_h(cands, tau, val):
    return sum(1 for i in ordered(cands, tau, True) if val(i)) <= 1


def av_h(cands, tau, val):
    return any(val(i) for i in ordered(cands, tau, True))


def premises(C0, C1, tau):
    s0 = first_valid0(C0, tau)
    v0 = lambda i: C0[i][1]
    t0 = lambda i: C0[i][2]
    td0 = td_h(C0, tau, t0, v0)
    tv0 = tv_h(C0, tau, t0, v0)
    lc0 = lcb_h(C0, tau, v0)
    av0 = av_h(C0, tau, v0)
    if s0 is None:
        td1, tv1, lc1, av1 = True, False, True, False
    else:
        v1 = lambda i: C1[i][1][s0]
        t1 = lambda i: C1[i][2][s0]
        td1 = td_h(C1, tau, t1, v1)
        tv1 = tv_h(C1, tau, t1, v1)
        lc1 = lcb_h(C1, tau, v1)
        av1 = av_h(C1, tau, v1)
    lp0 = (td0 or (tv0 and lc0)) and (td1 or (tv1 and lc1))
    return dict(LP0=lp0, TD=td0 and td1, TV=tv0 and tv1, AV=av0 and av1)


def cb_global(C0, C1):
    if C0[0][1] and C0[1][1]:
        return False
    for pre in (0, 1):
        if C1[0][1][pre] and C1[1][1][pre]:
            return False
    return True


def finals(C0, C1):
    # final chain: at h0 a valid candidate or X (another header); at h1 a candidate valid on it, or Y
    for c0 in (0, 1, "X"):
        if c0 != "X" and not C0[c0][1]:
            continue
        for c1 in ((0, 1, "Y") if c0 != "X" else ("Y",)):
            if c1 != "Y" and not C1[c1][1][c0]:
                continue
            yield (c0, c1)


def fork(fin, view):
    return any(fin[h] != view[h] or view[h] is None for h in (0, 1))


def late(C0, C1, fin, tau):
    # a block of C_inf published at or after tau (created at its publication in this toy) or with another header
    if fin[0] == "X" or C0[fin[0]][0] >= tau:
        return True
    return fin[1] == "Y" or C1[fin[1]][0] >= tau


def ledger_toy():
    st = dict(runs=0, pairs=0, lp0=0, lp=0, P_ne_star_lp0=0, forkP_ne_fork_lp0=0,
              incl_fp=0, incl_lp0_td=0, incl_lp0_tvcb=0, incl_fork=0, a2_fail=0,
              off_P_not_F=0, off_F_not_P=0,
              ns_ne_lp0_pairs=0, ns_ne_lp0_runs=0, ns_ne_lp_pairs=0,
              U_ne_lp0=0, U_ne_lp=0, U_ne_td=0, U_a2_fail=0)
    ex_ns = None
    c0s = h0_cands()
    for a0, b0 in itertools.product(c0s, repeat=2):
        C0 = {0: a0, 1: b0}
        J0 = {0: a0[1], 1: b0[1]}
        c1s = h1_cands(a0[0], b0[0])
        cbg0 = not (a0[1] and b0[1])
        for a1, b1 in itertools.product(c1s, repeat=2):
            C1 = {0: a1, 1: b1}
            J1 = {0: a1[1], 1: b1[1]}
            st["runs"] += 1
            cbg = cbg0 and not (a1[1][0] and b1[1][0]) and not (a1[1][1] and b1[1][1])
            pr = [premises(C0, C1, t) for t in TAUS]
            LP0 = pr[0]["LP0"] and pr[1]["LP0"]
            TD = pr[0]["TD"] and pr[1]["TD"]
            TV = pr[0]["TV"] and pr[1]["TV"]
            AV = pr[0]["AV"] and pr[1]["AV"]
            st["lp0"] += LP0
            st["lp"] += LP0 and AV
            S = [star(C0, C1, t) for t in TAUS]
            Sns = [star(C0, C1, t, strict=False) for t in TAUS]
            P = [proc(C0, C1, J0, J1, t) for t in TAUS]
            U = proc(C0, C1, J0, J1, TAUS[1])      # rho1's view read at the later opening tau2
            if LP0 and (P[0] != S[0] or P[1] != S[1]):
                st["P_ne_star_lp0"] += 1
            if not LP0 and TD:
                st["incl_lp0_td"] += 1
            if not LP0 and TV and cbg:
                st["incl_lp0_tvcb"] += 1
            if LP0 and U != S[0]:
                st["U_ne_lp0"] += 1
                st["U_ne_lp"] += AV
            if TD and U != S[0]:
                st["U_ne_td"] += 1
            run_ns = False
            for fin in finals(C0, C1):
                st["pairs"] += 1
                F = [fork(fin, s) for s in S]
                FP = [fork(fin, p) for p in P]
                Fns = [fork(fin, s) for s in Sns]
                cpf = fin[0] == "X" or fin[1] == "Y"
                if LP0 and F != FP:
                    st["forkP_ne_fork_lp0"] += 1
                if any(FP) and not (any(F) or not LP0):
                    st["incl_fp"] += 1
                for k in (0, 1):
                    if F[k] and not (cpf or not pr[k]["AV"] or not cbg):
                        st["incl_fork"] += 1
                    if late(C0, C1, fin, TAUS[k]) and not FP[k]:
                        st["a2_fail"] += 1
                if not LP0:
                    if any(FP) and not any(F):
                        st["off_P_not_F"] += 1
                    if any(F) and not any(FP):
                        st["off_F_not_P"] += 1
                if LP0 and Fns != FP:
                    st["ns_ne_lp0_pairs"] += 1
                    st["ns_ne_lp_pairs"] += AV
                    run_ns = True
                    if ex_ns is None:
                        ex_ns = (C0, C1, fin, S, Sns, P)
                if late(C0, C1, fin, TAUS[0]) and not fork(fin, U):
                    st["U_a2_fail"] += 1
            st["ns_ne_lp0_runs"] += run_ns
    return st, ex_ns


def masked_toy():
    # verdict judgments arbitrary (as in a game whose validators get masked answers); A2 and B2 are definitional
    fails = 0
    pairs = 0
    P_ne = 0
    runs = 0
    c0s = [c for c in h0_cands() if c[0] in (0, 1, N_)]
    for a0, b0 in itertools.product(c0s, repeat=2):
        C0 = {0: a0, 1: b0}
        c1s = [c for c in h1_cands(a0[0], b0[0]) if c[0] in (0, 1, N_) and c[2][0] == c[2][1]]
        for a1, b1 in itertools.product(c1s, repeat=2):
            C1 = {0: a1, 1: b1}
            for j in itertools.product((0, 1), repeat=6):
                J0 = {0: j[0], 1: j[1]}
                J1 = {0: (j[2], j[3]), 1: (j[4], j[5])}
                runs += 1
                for tau in TAUS:
                    Pv = proc(C0, C1, J0, J1, tau)
                    if Pv != star(C0, C1, tau):
                        P_ne += 1
                    for fin in finals(C0, C1):
                        pairs += 1
                        d = [fin[h] != Pv[h] or Pv[h] is None for h in (0, 1)]
                        if late(C0, C1, fin, tau) and not any(d):
                            fails += 1
                        # B1: agreement at h means the final block there is the selected body
                        for h in (0, 1):
                            if not d[h] and fin[h] != Pv[h]:
                                fails += 1
    return runs, pairs, P_ne, fails


def k1_k4():
    out("K1-K4  exhaustive toy ledger: two releases (tau = 1, 2) over one header view (H0, H1); two candidates per")
    out("       header; publication times 0, 1, 2, never; honest verdict times 0, 1, never; validity per prefix")
    st, ex = ledger_toy()
    out(f"    {st['runs']:,} runs, {st['pairs']:,} (run, final chain) pairs; LP0 on {st['lp0']:,} runs, LP on {st['lp']:,}")
    out(f"    K1 LP0 runs with P_rho != body* (either release): {st['P_ne_star_lp0']}; LP0 pairs with Fork_P(rho) != "
        f"Fork(rho) at some release: {st['forkP_ne_fork_lp0']}")
    verdict("K1", st["P_ne_star_lp0"] == 0 and st["forkP_ne_fork_lp0"] == 0 and st["lp"] > 0,
            "Lemma FP holds on every LP0 run of this toy, release by release")
    out(f"    K2 pairs with Fork_P outside (Fork or not LP0): {st['incl_fp']}; runs with not LP0 but TD: "
        f"{st['incl_lp0_td']}; runs with not LP0 but TV and CB: {st['incl_lp0_tvcb']}; (pair, release) with Fork "
        f"outside CPF or not AV or not CB: {st['incl_fork']}")
    out(f"       off LP0: pairs with Fork_P and not Fork {st['off_P_not_F']:,}; with Fork and not Fork_P "
        f"{st['off_F_not_P']:,}")
    verdict("K2", st["incl_fp"] == 0 and st["incl_lp0_td"] == 0 and st["incl_lp0_tvcb"] == 0 and st["incl_fork"] == 0
            and st["off_P_not_F"] > 0 and st["off_F_not_P"] > 0,
            "the charge's inclusions hold; off LP0 the two events differ both ways")
    out(f"    K3 (real traces) (pair, release) where a final block published at or after tau agrees with the P view: "
        f"{st['a2_fail']}")
    runs, pairs, pne, fails = masked_toy()
    out(f"       masked pass (verdicts arbitrary): {runs:,} runs, {pairs:,} (pair, release) checks; P_rho != body* "
        f"on {pne:,} (run, release); A2 or B1 failures: {fails}")
    out(f"       unfrozen U (rho1's view read at tau2): LP0 runs with U != body*(rho1) {st['U_ne_lp0']:,} (on LP: "
        f"{st['U_ne_lp']}); TD runs {st['U_ne_td']:,}; pairs where a late final block agrees with U: "
        f"{st['U_a2_fail']:,}")
    verdict("K3", st["a2_fail"] == 0 and fails == 0 and pne > 0 and st["U_ne_td"] > 0 and st["U_ne_lp"] == 0
            and st["U_a2_fail"] > 0,
            "A2 and B1 hold for Fork_P with any verdicts; the unfrozen U is wrong on TD runs (never on LP) and breaks A2")
    out(f"    K4 creation body read 'published at or before tau' (non-strict), P strict: LP0 pairs with Fork_P != "
        f"Fork_ns: {st['ns_ne_lp0_pairs']:,} ({st['ns_ne_lp0_runs']:,} runs; on LP: {st['ns_ne_lp_pairs']:,})")
    if ex:
        C0, C1, fin, S, Sns, P = ex
        out(f"       example: a0 {C0[0]}, b0 {C0[1]}, a1 {C1[0]}, b1 {C1[1]}; final {fin}; body* strict {S}, "
            f"non-strict {Sns}, P {P}")
    verdict("K4", st["ns_ne_lp0_pairs"] > 0,
            "Lemma FP needs body*'s 'published before tau' to be strict, as P's; 2.2 does not say 'strictly' there")


# ----------------------------------------------------------------------------------------------------- K5 weights
def k5():
    out("K5  common weights: J = 3 table values uniform on [N], Good' = injective; one query after seeing the exposed")
    out("    value v1 and the bit [v1 in {v2, v3}] (correlated with not Good'); domains A (hit iff w = v2, c = 1),")
    out("    B (hit iff w in {v2, v3}, c = 2), branch C (hit iff w = s, s uniform on [N] independent, c = 1)")
    ok = True
    for N in (4, 5, 6):
        J = 3
        tabs = list(itertools.product(range(N), repeat=3))
        good = {t: len(set(t)) == 3 for t in tabs}
        pg = Fr(sum(good.values()), len(tabs))
        ok &= pg <= Fr(N - J + 1, N)
        obs = {}
        for t in tabs:
            o = (t[0], int(t[0] in (t[1], t[2])))
            obs.setdefault(o, []).append(t)
        best = Fr(0)
        perpoint = True
        for o, ts in obs.items():
            gts = [t for t in ts if good[t]]
            pog = Fr(len(gts), len(tabs))
            cands = []
            for w in range(N):
                hA = Fr(sum(1 for t in gts if t[1] == w), len(gts)) if gts else Fr(0)
                hB = Fr(sum(1 for t in gts if w in (t[1], t[2])), len(gts)) if gts else Fr(0)
                hC = Fr(1, N)
                perpoint &= hA <= Fr(1, N - J + 1) and hB <= Fr(2, N - J + 1) and hC <= Fr(1, N)
                cands += [pog * hA, pog * hB, pog * hC]
            best += max(cands)
        ok &= perpoint and best <= Fr(2, N)
        out(f"    N = {N}: Pr[Good'] = {pg} <= (N - J + 1)/N = {Fr(N - J + 1, N)}; per point given Good' and the "
            f"observation <= c/(N - J + 1) (C: c/N): {perpoint}; best Pr[hit and Good'] over all policies = {best} "
            f"<= max c/N = {Fr(2, N)}: {best <= Fr(2, N)}")
    verdict("K5", ok, "the common-weight inequality holds for every policy of the toy, including ones whose domain "
            "choice reads a signal of not Good'")


# --------------------------------------------------------------------------------------------------------- K6 salts
def k6():
    out("K6  fresh-salt coupling: wallets with caps take candidate seeds in order (seed space S, uniform, repeats allowed);")
    out("    salt = H(seed), H uniform on salt space R; salt 0 is discarded (next candidate); cap K evaluations;")
    out("    B_salt = two completed wallets with equal accepted salt; fresh run: every evaluation a fresh uniform salt")
    ok = True
    for (W, S, R, K) in ((2, 2, 3, 3), (2, 3, 3, 4), (3, 3, 3, 4), (2, 3, 4, 5)):
        def run(seeds, salts_of):
            acc = []
            k = 0
            for w in range(W):
                got = None
                while k < K:
                    s = salts_of(k, seeds[k])
                    k += 1
                    if s != 0:
                        got = s
                        break
                if got is None:
                    return acc, k
                acc.append(got)
            return acc, k

        def bsalt(acc):
            return len(acc) == W and len(set(acc)) < len(acc)

        pr_real_b_norep = Fr(0)
        pr_real_norep = Fr(0)
        tot = Fr(0)
        for seeds in itertools.product(range(S), repeat=K):
            for Hm in itertools.product(range(R), repeat=S):
                wgt = Fr(1, S ** K * R ** S)
                acc, k = run(seeds, lambda i, sd: Hm[sd])
                rep = len(set(seeds[:k])) < k
                if not rep:
                    pr_real_norep += wgt
                    if bsalt(acc):
                        pr_real_b_norep += wgt
                tot += wgt
        pr_fresh_b = Fr(0)
        pr_fresh_b_norep = Fr(0)
        for seeds in itertools.product(range(S), repeat=K):
            for fs in itertools.product(range(R), repeat=K):
                wgt = Fr(1, S ** K * R ** K)
                acc, k = run(seeds, lambda i, sd: fs[i])
                rep = len(set(seeds[:k])) < k
                if bsalt(acc):
                    pr_fresh_b += wgt
                    if not rep:
                        pr_fresh_b_norep += wgt
        cond = pr_real_b_norep / pr_real_norep if pr_real_norep else Fr(0)
        eq = pr_real_b_norep == pr_fresh_b_norep
        ok &= eq and pr_real_b_norep <= pr_fresh_b and tot == 1
        out(f"    W={W} S={S} R={R} K={K}: Pr[B_salt and not Rep] real {pr_real_b_norep} = fresh {pr_fresh_b_norep}: "
            f"{eq}; <= Pr_fresh[B_salt] = {pr_fresh_b}; Pr[B_salt | not Rep] = {float(cond):.6f} "
            f"(above fresh: {cond > pr_fresh_b})")
    verdict("K6", ok, "Pr[B_salt and not Rep_K] is the same in the capped and fresh setups and at most Pr_fresh[B_salt]")


# ------------------------------------------------------------------------------------------------------- K7 figures
CON = dict(m=2, L=1023, K=3072, NPV=44, P=144, ORD=6553, NX=two(40), VF=1237, OWN=4987, n=320, b=320)
BUD = {"I": dict(NA=two(32), NT=two(36), NI=two(40), NW=two(32)),
       "II": dict(NA=two(40), NT=two(44), NI=two(44), NW=two(40))}
TB = two(-1000)


def comps(bud, Q):
    c, B = CON, BUD[bud]
    m, L, n, b = c["m"], c["L"], c["n"], c["b"]
    NB = two(20) * c["NPV"]
    NE = c["P"] * c["ORD"]
    NA, NT, NI, NW = B["NA"], B["NT"], B["NI"], B["NW"]
    eS = max(64 * m * L * c["NPV"], NA, m * NB, 2 * m * NB) * two(-n)          # eps_S'^BB = N_A 2^-n
    J = NA * NB * (L + c["K"])
    notG = J * J * two(-(n + 1))
    bs = NA ** 3 * two(-257)
    r = (NT + 2 * NA * NB) ** 2 * two(-(b + 1))
    sp = c["NX"] * NA * NB * two(-n)
    eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * NB * two(-n) + 64 * NE * two(-320) + NT * two(-b))
          + 632 * (Q + NI + 1) ** 3 * two(-512) + r + sp)
    BBv = (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + notG + bs
    RCv = notG + bs + r + (sp.sqrt() + 2 * Q * eS.sqrt()) ** 2

    def BF(q):
        return ((8 * (q + 1) ** 2 * two(-320) + c["OWN"] * NT * two(-320)).sqrt() + 2 * q * two(-160)) ** 2 + NT ** 2 * two(-257)
    es = NW * (two(-320) + two(-320))
    ds = NW ** 2 * (two(-321) + two(-321))
    dR = NT ** 2 * two(-257)
    comp = ((BBv + TB + dR + BF(Q + c["VF"])).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds
    return dict(RC=RCv + TB, BB=BBv + TB, comp=comp, BFs=BF(Q + c["VF"]))


def maxratio(bud, key):
    best = None
    N = 512
    for i in range(N + 1):
        t = D(128) * i / N
        v = lg(comps(bud, two(t))[key]) - t
        if best is None or v > best[0]:
            best = (v, t)
    return best


def k7():
    out("K7  figures")
    ok = True
    NE = CON["P"] * CON["ORD"]
    out(f"    N_e = {CON['P']} * {CON['ORD']} = {NE:,}; log2 N_e = {lg(NE):.6f}; 64 N_e = {64 * NE:,}")
    ok &= NE == 943632 and lg(NE) < D("19.85")
    cl = lg(64 * two(128) * NE * two(-320))
    qu = lg(8 * (two(128) + 1) ** 2 * 64 * NE * two(-320))
    out(f"    record terms at 2^128 calls: classical 2^{cl:.6f}, quantum 2^{qu:.6f}")
    ok &= f"{cl:.2f}" == "-166.15" and f"{qu:.2f}" == "-35.15"
    # content binding: 8 (Q + 1)^2 N <= Q 2^128 in integers
    for e, exp_q in ((16, 2 ** 109 - 3), (24, 2 ** 101 - 3)):
        Nn = 2 ** e
        cert = lambda q: 8 * (q + 1) ** 2 * Nn <= q * 2 ** 128
        lo, hi = 1, 2 ** 120
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if cert(mid):
                lo = mid
            else:
                hi = mid - 1
        good = lo == exp_q and cert(1) and not any(cert(lo + d) for d in range(1, 1000))
        one = (two(256 - 3 - e)).sqrt() - 1
        base = 109 if e == 16 else 101
        out(f"    content binding N = 2^{e}: last certified integer = 2^{base} - {2 ** base - lo}; bound reaches 1 at "
            f"2^{lg(one):.6f}; as printed: {good}")
        ok &= good
    # Rep_K and eps_TB
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        Kc = 14 * NA
        rep = lg(D(Kc * (Kc - 1) // 2)) - 256
        dR = lg(BUD[bud]["NT"] ** 2 * two(-257))
        lp = D(e) - 128 + lg(1 + two(-63))
        c = 13 * lp + lg(D(15) / 2) / 2 + D(27) / 2 * lg(D(14)) - 13 * lg(D(13))
        rounds = (D("-185.39") if bud == "I" else D("-169.39")) < rep < (D("-185.38") if bud == "I" else D("-169.38"))
        outw = rep <= (D("-185.3852") if bud == "I" else D("-169.3852"))
        out(f"    budget {bud}: log2 C(K,2) 2^-256 = {rep:.9f} (delta_R 2^{dR:.0f}); approx 2^{rep:.2f}, inside "
            f"(-.39, -.38): {rounds}; outward 4-decimal print an upper bound: {outw}; eps_TB per N_A {c:.12f}")
        ok &= rounds and outw and rep < dR and f"{c:.12f}" == ("-1243.252979590252" if bud == "I" else "-1139.252979590252")
        ok &= f"{rep:.9f}" == ("-185.385290156" if bud == "I" else "-169.385290156")
    printed = {("I", "RC"): ("-160.999999350", "-30.000000000"), ("II", "RC"): ("-136.999999997", "-22.000000000"),
               ("I", "BB"): ("-160.999999350", "-24.527598014"), ("II", "BB"): ("-136.999999997", "-16.530308199"),
               ("I", "comp"): ("-160.999999178", "-23.972236621"), ("II", "comp"): ("-136.999999997", "-15.974472112")}
    for bud in ("I", "II"):
        for key in ("RC", "BB", "comp"):
            v1 = lg(comps(bud, D(1))[key])
            v128 = lg(comps(bud, two(128))[key])
            mr, at = maxratio(bud, key)
            same = (f"{v1:.9f}", f"{v128:.9f}") == printed[(bud, key)]
            ok &= same and mr < -128
            out(f"    {bud:2} {key:4}: Q=1 2^{v1:.9f}, Q=2^128 2^{v128:.9f}, max log2(B/Q) {mr:.9f} at 2^{at:.2f}; "
                f"as printed: {same}")
    bf = lg(comps("II", two(128))["BFs"])
    c2 = lg(comps("II", two(128))["comp"]) - 128
    out(f"    Theorem F B_F(2^128 + 1,237) = 2^{bf:.9f}; budget II composed log2(B/Q) at 2^128 = {c2:.9f}")
    ok &= f"{bf:.9f}" == "-59.456893394" and f"{c2:.9f}" == "-143.974472112"
    # room for a binding allowance, and the crossover with the generic bound
    for bud in ("I", "II"):
        mr, at = maxratio(bud, "comp")
        fits = all(comps(bud, two(D(128) * i / 256))["comp"] + two(D(128) * i / 256) * two(-129)
                   <= two(D(128) * i / 256) * two(-128) for i in range(257))
        lo, hi = D(108), D(110)
        for _ in range(160):
            mid = (lo + hi) / 2
            Q = two(mid)
            if comps(bud, Q)["comp"] + 8 * (Q + 1) ** 2 * two(16) * two(-256) <= Q * two(-128):
                lo = mid
            else:
                hi = mid
        gapbits = lg(two(109) - 3) - lo
        gapint = two(109) - two(lo)
        out(f"    budget {bud}: max B_comb/(Q 2^-128) = 2^{mr + 128:.9f}; allowance Q 2^-129 fits on the grid: {fits}; "
            f"B_comb + generic binding bound within Q 2^-128 up to 2^{lo:.15f}: {float(gapbits):.3e} bit below "
            f"2^109 - 3, i.e. about 2^{lg(gapint):.2f} integers below 2^109")
        ok &= fits and gapbits > 0
    verdict("K7", ok, "every figure recomputed independently equals the printed digits")


# ---------------------------------------------------------------------------------------------------------- K8 text
def k8():
    out("K8  text (residual semantic-Fork, TD-conditional or stale wording)")
    rd = lambda f: open(os.path.join(HERE, f), encoding="utf-8").read()
    main, qrom, e2e = rd("PROOF-E2.md"), rd("PROOF-E2-QROM.md"), rd("PROOF-E2-E2E.md")
    items = [
        ("main 6, Theorem 2 still applies Theorem 1 per address with 'no Fork_alpha, given by L4' (no LP, no Fork_P)",
         "Theorem 1 in its per-address form (no Fork_alpha, given by L4) says the" in main),
        ("main 2.2 end: 'Since revision 14 each of them also assumes premise TD, or TV with CB, on every execution'",
         "Since revision 14 each of them also assumes premise TD, or TV with CB,\non every execution" in main),
        ("main 7: 'Every \"no theft\" below rests on Theorem 1 and so, since revision 14, on premise TD'",
         "rests on Theorem 1 and so, since revision 14, on premise TD or TV with CB" in main),
        ("main 4.3 remark: 'the bound eps_cl + Adv_fb on BAD and not\\nFork stands' (semantic)",
         "the bound eps_cl + Adv_fb on BAD and not\nFork stands" in main),
        ("main 4.2 item 6: 'T*(X) is fixed before it' left in the B_rec parenthesis",
         "and T*(X) is fixed before it.)" in main),
        ("main 5: display 'Pr[BAD and not Fork] <= (sqrt(eps_G)' kept beside the restated theorem",
         "  Pr[BAD and not Fork] <= (sqrt(eps_G) + 2 Q sqrt(eps_S))^2" in main),
        ("main: 'PROOF-E2-E2E.md (revision 8) is not edited by this revision; its displays still print the semantic Fork'",
         "`PROOF-E2-E2E.md` (revision 8) is not edited by this revision; its displays still print the semantic Fork" in main),
        ("QROM 5.2 (c): 'so this item, and Theorems 1-Q and 1-Q', are conditional on\\nTD'",
         "so this item, and Theorems 1-Q and 1-Q', are conditional on\n  TD" in qrom),
        ("QROM header: 9.7 recovery edits 'are not made by this revision' although 9.7 now has them",
         "Round 14's recovery edits for 9.7 (the mixed-weights paragraph, among others) are not made" in qrom
         and "Common weights (`PROOF-E2-E2E.md`" in qrom),
        ("E2E 3.1: 'BAD and not Fork are admissible' (admissible class lists no verdicts or header views)",
         "BAD and not Fork are admissible: BAD is decided by" in e2e),
        ("main 2.2: body* definition says 'published before tau' without 'strictly'",
         "that was **published** before tau and is **valid on** V(tau) below h" in main),
    ]
    for t, present in items:
        out(f"    {'present' if present else 'absent '}  {t}")
    low = [t.lower() for t in (main, qrom, e2e)]
    human = all("no human has reviewed" in t or "no human cryptographer" in t for t in low)
    out(f"    each note states that no human has reviewed it: {human}")
    verdict("K8", all(p for _, p in items) and human,
            "every listed residue is present (findings 1 to 6 of PROOF-E2-CHECK11.md); no human-review claim")


def main():
    k1_k4()
    k5()
    k6()
    k7()
    k8()
    out()
    out(f"{sum(RES)} of {len(RES)} checks pass")


if __name__ == "__main__":
    main()
