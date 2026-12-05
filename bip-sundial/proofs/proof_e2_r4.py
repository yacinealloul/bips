"""proof_e2_r4.py: checks for the final revision (PROOF-E2.md revision 4, PROOF-E2-QROM.md revision 2).

Run: python3 -I proof_e2_r4.py      (standard library only; output kept in proof_e2_r4.out)

  R1  Record-hash domain (check-3 finding 2). byte(n) can say up to 255 members. The proofs now
      count member fields only for well-formed inputs: exact length 1 + n (n_v + 16 + 3 + 36) + 64
      with 1 <= n <= 64. Checks that these lengths are distinct (so "well-formed" is decided by the
      length and the first byte), and reprints the effect of the rejected alternative (255 fields).
  R2  Bounds of Theorem 1-Q under SP (every address fixed at setup) and of Theorem 1-Q' under AC
      (addresses created adaptively; PROOF-E2-QROM.md section 9), both chain variants, both value
      profiles, both tree widths, both population budgets, constants included.
  R3  The convention behind "met" (check-3 finding 9): for every row, the bound at Q = 2^128 and
      max over 1 <= Q <= 2^128 of log2(bound / Q); "met" means that maximum is <= -128 and every
      constant is <= 2^-128.
  R4  Toy for the AC masked run (Lemma L'): candidate epoch keys, a creation event, releases. Mask
      every candidate key from setup (counter over candidate identities): the view's law depends only
      on exposed values. Control: masking only the chosen keys from creation on leaks them.
  R5  Toy for the AC tree step: candidate leaf inputs are masked before creation. Then, at creation,
      the candidate leaf values are uniform and independent of the earlier view and of the branch
      table, so the chosen leaf value may be drawn at setup (the root input is then a setup input).
      Control: without the leaf mask, the chosen leaf value is fixed by the earlier view.
  R6  Classical Theorem 1 with addresses created after the adversary starts (PROOF-E2.md 4.2 item 3): the
      key term of the single-chain variant becomes m L q_k 2^-n; the hiding group at q = 2^128.
"""
import itertools
import math
from fractions import Fraction

RESULTS = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(ok)
    return ok


def lg(x):
    return math.log2(x) if x > 0 else float("-inf")


# ---------------------------------------------------------------- R1
def r1():
    print("R1  record-hash inputs: well-formed lengths and the 255-field alternative")
    ok = True
    for nv in (32, 40):
        member = nv + 16 + 3 + 36
        lens = [1 + n * member + 64 for n in range(1, 65)]
        ok &= len(set(lens)) == 64
        print(f"    n_v = {nv}: member field {member} bytes; well-formed lengths {lens[0]} .. {lens[-1]} bytes, "
              f"64 distinct values")
    check("well-formed record-hash inputs (1 <= n <= 64, exact length) are decided by byte(n) and the length", ok)
    # effect of the rejected alternative (count 255 fields): same closed forms as proof_e2_check3.py C3
    for n, f64, f255 in ((256, 64, 255), (320, 64, 255)):
        own64 = cross(lambda Q: qdep_sp(Q, n, 2, 2.0 ** 44, fields=f64))
        own255 = cross(lambda Q: qdep_sp(Q, n, 2, 2.0 ** 44, fields=f255))
        print(f"    n_v = {n // 8}: E2's own terms reach 1 at 2^{own64:.2f} with the domain restriction; "
              f"2^{own255:.2f} if 255 fields were counted instead")


# ---------------------------------------------------------------- bounds
N_E = 144 * 6553
K_ADDR = 3072
L_MAX = 1023
BUDGETS = {"I": (2.0 ** 32, 2.0 ** 36, 2.0 ** 40), "II": (2.0 ** 40, 2.0 ** 44, 2.0 ** 44)}   # N_A, N_T', N_I


def cross(fn, lo=20.0, hi=300.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(2.0 ** mid) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def eps_S_sp(n, m, fields=64):
    return fields * m * 2.0 ** -n


def eps_S_ac(n, m, NA, b, chains):
    """Largest per-call hidden-set mass under AC (PROOF-E2-QROM.md section 9, Corollary P')."""
    top = m * 2.0 ** -n
    chain = m * 2.0 ** -n
    if chains == 2:
        key = m * (2.0 ** -n + L_MAX * 2.0 ** -(2 * n))
        tree = NA * 2.0 ** -(2 * n)                   # candidate leaf inputs: F and G hidden before creation
    else:
        key = m * L_MAX * 2.0 ** -n
        tree = NA * 2.0 ** -n                         # one chain: only G hidden before creation
    rec = 64 * m * L_MAX * 2.0 ** -n
    return max(top, chain, key, tree, rec)


def eps_G(Q, n, m, NI, eS, NT=0.0, b=256, inner=0.0):
    t = dict(inner=inner,                     # AC only: B_treeown, bounded inside the masked run
             classical=Q * eS,
             chain=8 * (Q + 1) ** 2 * m * 2.0 ** -n,
             record=8 * (Q + 1) ** 2 * 64 * N_E * 2.0 ** -320,
             tree=8 * (Q + 1) ** 2 * NT * 2.0 ** -b,
             intent=216 * (Q + NI + 2) ** 3 * 2.0 ** -512)
    return sum(t.values())


def qdep(Q, n, m, NI, eS, NT=0.0, b=256, inner=0.0):
    return (math.sqrt(eps_G(Q, n, m, NI, eS, NT, b, inner)) + 2 * Q * math.sqrt(eS)) ** 2


def qdep_sp(Q, n, m, NI, NT=0.0, b=256, fields=64):
    return qdep(Q, n, m, NI, eps_S_sp(n, m, fields), NT, b)


def consts(n, NA, NT, b, m, ac):
    c = dict(B_salt=NA ** 3 * 2.0 ** -257 if m == 2 else 0.0,
             B_coll=(NA * K_ADDR) ** 2 * 2.0 ** -(n + 1))
    if not ac:
        c["B_treeown"] = NT ** 2 * 2.0 ** -(b + 1)     # SP: a setup event, outside the square
    return c


def r2_r3():
    print("R2  bounds: SP (addresses fixed at setup) and AC (addresses created adaptively); log2 values")
    print("    Pr <= (sqrt(eps_G) + 2 Q sqrt(eps_S))^2 + constants + Adv_fb^Q")
    print("    SP: eps_S = 64 m 2^-n.  AC: eps_S = max(64 m L 2^-n, N_A 2^-2n (two chains) or N_A 2^-n (one chain)),"
          " L = 1023")
    print("    eps_G = Q eps_S + 8 (Q+1)^2 (m 2^-n + 64 N_e 2^-320 + N_T' 2^-b) + 216 (Q + N_I + 2)^3 2^-512")
    print("    constants: N_A^3 2^-257, (N_A K)^2 2^-(n+1), N_T'^2 2^-(b+1) (SP: outside the square; AC: B_treeown inside eps_G)")
    rows = []
    m = 2
    for model in ("SP", "AC"):
        for chains in (2, 1):
            for n in (256, 320):
                for bud, (NA, NT, NI) in BUDGETS.items():
                    eS = eps_S_sp(n, m) if model == "SP" else eps_S_ac(n, m, NA, 256, chains)
                    own = cross(lambda Q: qdep(Q, n, m, NI, eS))
                    hid = cross(lambda Q: (2 * Q * math.sqrt(eS)) ** 2)
                    for b in (256, 320):
                        if model == "AC":
                            eS = eps_S_ac(n, m, NA, b, chains)
                        c = consts(n, NA, NT, b, m, model == "AC")
                        inner = NT ** 2 * 2.0 ** -(b + 1) if model == "AC" else 0.0
                        cmax = max(list(c.values()) + [inner])
                        csum = sum(c.values())
                        tot = cross(lambda Q: qdep(Q, n, m, NI, eS, NT, b, inner))

                        def full(Q):
                            return qdep(Q, n, m, NI, eS, NT, b, inner) + csum

                        def own_full(Q):
                            return qdep(Q, n, m, NI, eS) + c["B_salt"] + c["B_coll"]

                        at128 = full(2.0 ** 128)
                        own128 = own_full(2.0 ** 128)
                        worst = max(lg(full(2.0 ** k)) - k for k in [x / 4 for x in range(0, 513)])
                        worst_own = max(lg(own_full(2.0 ** k)) - k for k in [x / 4 for x in range(0, 513)])
                        rows.append(dict(model=model, chains=chains, n=n, bud=bud, b=b, own=own, hid=hid, tot=tot,
                                         cmax=cmax, at128=at128, own128=own128, worst=worst, worst_own=worst_own,
                                         eS=eS))
    for r in rows:
        print(f"    {r['model']} {r['chains']} chain{'s' if r['chains'] == 2 else ' '} n_v = {r['n'] // 8} "
              f"budget {r['bud']:2s} b = {r['b']}: eps_S 2^{lg(r['eS']):.1f}; hiding alone 2^{r['hid']:.2f}; "
              f"E2 own 2^{r['own']:.2f}; with tree 2^{r['tot']:.2f}; max constant 2^{lg(r['cmax']):.1f}")
    print()
    print("R3  what 'met' means: max over 1 <= Q <= 2^128 of log2(bound / Q) must be <= -128 (equivalently,")
    print("    success at most Q / 2^128 for every Q up to 2^128), and every constant <= 2^-128")
    for r in rows:
        if r["chains"] != 2 and r["model"] == "SP":
            continue
        met_own = r["worst_own"] <= -128 and r["cmax"] <= 2.0 ** -128
        met_tot = r["worst"] <= -128 and r["cmax"] <= 2.0 ** -128
        print(f"    {r['model']} {r['chains']}ch n_v = {r['n'] // 8} budget {r['bud']:2s} b = {r['b']}: "
              f"own: max log2(bound/Q) {r['worst_own']:7.2f}, at Q = 2^128 2^{lg(r['own128']):7.2f} "
              f"-> {'met' if met_own else 'NOT met'}; with tree: {r['worst']:7.2f}, at 2^128 2^{lg(r['at128']):7.2f} "
              f"-> {'met' if met_tot else 'NOT met'}")
    # the equivalence used in the text: crossover >= 2^128 <=> max log2(bound/Q) <= -128 (rows here)
    agree = all((r["tot"] >= 128) == (r["worst"] <= -128) for r in rows)
    check("for every row, 'order one at >= 2^128' and 'bound <= Q 2^-128 for all Q <= 2^128' agree", agree)

    def sel(**kw):
        return [r for r in rows if all(r[k] == v for k, v in kw.items())]

    check("SP, two chains, n_v = 40: E2's own terms met at both budgets (2^145.57)",
          all(r["worst_own"] <= -128 and abs(r["own"] - 145.57) < 0.01 for r in sel(model="SP", chains=2, n=320)))
    check("SP, n_v = 40, D40 (b = 320): total met, 2^140.50 (I) and 2^136.50 (II)",
          abs(sel(model="SP", chains=2, n=320, bud="I", b=320)[0]["tot"] - 140.50) < 0.01
          and abs(sel(model="SP", chains=2, n=320, bud="II", b=320)[0]["tot"] - 136.50) < 0.01)
    check("AC, two chains, n_v = 40: E2's own terms still met (>= 2^145.5), hiding alone about 2^150.5",
          all(r["own"] >= 145.5 and abs(r["hid"] - 150.5) < 0.05 for r in sel(model="AC", chains=2, n=320)))
    check("AC, two chains, n_v = 40, D40: total unchanged from SP (2^140.50 / 2^136.50), constants <= 2^-128",
          all(abs(r["tot"] - {"I": 140.50, "II": 136.50}[r["bud"]]) < 0.01 and r["cmax"] <= 2.0 ** -128
              for r in sel(model="AC", chains=2, n=320, b=320)))
    check("AC, single chain, n_v = 40, budget II: E2's own terms about 2^139 (tree-call mass N_A 2^-n), still >= 2^128",
          129 < sel(model="AC", chains=1, n=320, bud="II", b=320)[0]["own"] < 140)
    check("AC, n_v = 32: E2's own terms below 2^128 (about 2^118.4 with two chains)",
          all(r["own"] < 128 for r in sel(model="AC", n=256)))
    check("b = 256 (formats O, D32): total below 2^128 in every model (inherited tree term)",
          all(r["tot"] < 128 for r in rows if r["b"] == 256))
    return rows


# ---------------------------------------------------------------- toys
def canon(entries):
    seen, out = {}, []
    for e in entries:
        if e not in seen:
            seen[e] = len(seen)
        out.append(seen[e])
    return tuple(out)


def r4():
    print("R4  toy for Lemma L' (AC): candidate keys masked from setup, creation, releases")
    # one address; absolute epochs e' in {0, 1}; chain indices i in {0, 1}; candidate identity (e', i) with
    # e' - i >= 0: (0,0), (1,0), (1,1). The owner creates with e_0 = 0 (a choice that reads no hidden value):
    # real keys are (0,0) and (1,1). Record for epoch 1 published after creation. Release at i = 1 exposes
    # every identity with i = 1; release at i = 0 exposes the rest.
    V = 4
    idents = [(0, 0), (1, 0), (1, 1)]
    real = {(0, 0), (1, 1)}
    pts = [(k, e) for k in range(V) for e in (0, 1)] + \
          [((k1, e1), (k2, e2)) for k1 in range(V) for k2 in range(V) for e1 in (0, 1) for e2 in (0, 1)]
    phases = [("pre-creation", set(), False), ("created", set(), True),
              ("release i=1", {(1, 1)}, True), ("release i=0", {(0, 0), (1, 0), (1, 1)}, True)]

    def fields(x):
        return [x] if isinstance(x[0], int) else list(x)

    def matched(x, U, pool):
        return {idn for f in fields(x) for idn in pool if f == (U[idn], idn[0])}

    def entry_all(x, U, exposed, created):
        ins = matched(x, U, idents)
        s = len(ins & exposed)
        return ("H", x) if s == len(ins) else ("W", x, s)

    def entry_switch(x, U, exposed, created):
        if not created:
            return ("H", x)
        ins = matched(x, U, real)
        s = len(ins & exposed)
        return ("H", x) if s == len(ins) else ("W", x, s)

    res = {}
    for name, rule in (("mask every candidate from setup", entry_all), ("mask chosen keys from creation", entry_switch)):
        nbad, ngroups = 0, 0
        for p in range(len(phases)):
            groups = {}
            for vals in itertools.permutations(range(V), 3):
                U = dict(zip(idents, vals))
                Xo = (U[(1, 1)], 1)                       # the owner's record input for epoch 1
                reads = []
                for q in range(p + 1):
                    _, exposed, created = phases[q]
                    if created and q == 1:
                        reads.append(("H", Xo))           # commitment c = H(X_o), published at creation
                    reads += [rule(x, U, exposed, created) for x in pts]
                exposed_now = phases[p][1]
                key = tuple(sorted((idn, U[idn]) for idn in exposed_now))
                groups.setdefault(key, set()).add(canon(reads))
            bad = sum(1 for v in groups.values() if len(v) > 1)
            nbad += bad
            ngroups += len(groups)
        res[name] = (nbad, ngroups)
        print(f"    {name}: {nbad} of {ngroups} (phase, exposed values) groups have a view that depends on a hidden key")
    check("AC mask (every candidate key masked from setup): view depends only on exposed values",
          res["mask every candidate from setup"][0] == 0)
    check("control: masking only the chosen keys from creation on leaks them",
          res["mask chosen keys from creation"][0] > 0)


def r5():
    print("R5  toy for the AC tree step: candidate leaf inputs masked before creation")
    # Values in Z_V. Two candidate leaf inputs c0, c1; branch inputs r(u) = branch(u, B) for u in Z_V. Before
    # creation the adversary reads both leaf candidates and every r(u). Masked run: leaf candidates answer R
    # (their F and G are hidden); branch inputs answer H. The owner chooses c* = c0 (no hidden value read).
    # Claim: (H(c0), H(c1)) is uniform and independent of (pre-creation view, branch table), so the chosen leaf
    # value can be drawn at setup and the owner root input r(H(c*)) treated as a setup input.
    V = 3
    for masked_leaf in (True, False):
        joint, total = {}, 0
        for hc in itertools.product(range(V), repeat=2):
            for hr in itertools.product(range(V), repeat=V):
                for rl in itertools.product(range(V), repeat=2):
                    view = (tuple(rl) if masked_leaf else tuple(hc)) + tuple(hr)
                    k = (view, hc)
                    joint[k] = joint.get(k, 0) + 1
                    total += 1
        pv, pt = {}, {}
        for (v, t), c in joint.items():
            pv[v] = pv.get(v, 0) + c
            pt[t] = pt.get(t, 0) + c
        indep = all(Fraction(joint.get((v, t), 0), total) == Fraction(pv[v], total) * Fraction(pt[t], total)
                    for v in pv for t in pt)
        unif = len(pt) == V ** 2 and all(Fraction(c, total) == Fraction(1, V ** 2) for c in pt.values())
        tag = "with the leaf mask" if masked_leaf else "without the leaf mask"
        print(f"    {tag}: candidate leaf values uniform {unif}; independent of view and branch table {indep}")
        if masked_leaf:
            check("with the mask, candidate leaf values are fresh at creation (exact)", unif and indep)
        else:
            check("control: without the leaf mask the chosen leaf value is fixed by the earlier view", not indep)


def r6():
    print("R6  classical hiding group m (q_s + 2 q_F + c q_k + 64 q_c) 2^-n at q = 2^128, m = 2")
    q = 2.0 ** 128
    out = {}
    for n in (256, 320):
        for tag, c in (("SP or two chains", 1), ("one chain, created later", L_MAX)):
            v = 2 * (1 + 2 + c + 64) * q * 2.0 ** -n
            out[(n, c)] = lg(v)
            print(f"    n_v = {n // 8}, {tag}: 2^{lg(v):.1f}")
    check("classical, n_v = 32: -120.9 becomes -116.9 with the single-chain key term times L; n_v = 40 stays below 2^-180",
          abs(out[(256, 1)] + 120.9) < 0.05 and abs(out[(256, L_MAX)] + 116.9) < 0.05 and out[(320, L_MAX)] < -180)


if __name__ == "__main__":
    r1()
    r2_r3()
    r4()
    r5()
    r6()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
