"""proof_e2_qrom.py: checks for PROOF-E2-QROM.md (the replacement quantum proof of Theorem 1-Q).

Run: python3 -I proof_e2_qrom.py      (standard library only; output kept in proof_e2_qrom.out)

Toy model of the record oracle Hc. A point is a tuple of member fields. Owner keys are (slot, value)
pairs; a point "contains" a key when its field in that slot equals the key's value (the slot stands
for the (sigma, e) that names at most m owner keys). Keys open at classical times.

Two masked oracles are compared, both equal to H outside the hidden set S (a point containing a key
that is still hidden):
  OLD  (PROOF-E2.md revision 2, Q2): answer R(x) while x is in S, H(x) afterwards.
  NEW  (PROOF-E2-QROM.md, section 4): answer W(x, s) where s = number of OPEN owner keys in x, and
       W(x, r(x)) = H(x) for r(x) = number of owner keys in x; W(x, s), s < r(x), fresh values.

  T1  The reviewer's classical counterexample, exact over every table (Fractions): query the column
      of a before and after a's opening, guess b as a column whose answer did not change, then query a
      point that is in S iff the guess is right. OLD: hit probability above the a-priori bound; NEW:
      exactly the a-priori bound.
  T2  Exhaustive equality-pattern test (three keys, two of them in one slot as with m = 2, a
      published owner commitment, four phases): an adversary that queries every point in every
      phase sees i.i.d. uniform table entries, so its view's law is fixed by which reads hit the same
      entry. NEW: that pattern depends only on the open keys, for every assignment. OLD: it does not.
      Also checks that NEW equals H outside S (the hypothesis of Lemma H).
  T3  Exact density-matrix test with superposition queries and adaptive unitaries (Lemma L, the
      per-call mass bound, and the averaged Lemma H inequality), averaged exactly over every table
      and every hidden key.
  T4  The one-call simulation used in Lemma S: the oracle of F_b(x) = u_{b(x)}(x) built from ONE call
      to a standard oracle for b, checked on every basis input for every b.
  B   Bounds of Theorem 1-Q (this file's statement) for n_v = 32 and 40, salt multiplicity m = 2
      (16-byte salt) and m = 1 (salt = all of B, an option), tree widths b = 256 and 320, at the two
      population budgets of PROOF-E2.md revision 3; constants included; 128-bit verdicts.
"""
import cmath
import itertools
import math
import random
from fractions import Fraction

RESULTS = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(ok)
    return ok


# ---------------------------------------------------------------- toy oracle rules
def keys_in(x, keys):
    """keys: dict name -> (slot, value). Returns the set of key names contained in point x."""
    return {k for k, (slot, val) in keys.items() if x[slot] == val}


def entry_old(x, keys, open_set):
    hidden = keys_in(x, keys) - open_set
    return ("R", x) if hidden else ("H", x)


def entry_new(x, keys, open_set):
    inside = keys_in(x, keys)
    s = len(inside & open_set)
    return ("H", x) if s == len(inside) else ("W", x, s)


def in_S(x, keys, open_set):
    return bool(keys_in(x, keys) - open_set)


def canon(entries):
    """Partition pattern of a read sequence: entry ids relabelled by first occurrence."""
    seen, out = {}, []
    for e in entries:
        if e not in seen:
            seen[e] = len(seen)
        out.append(seen[e])
    return tuple(out)


# ---------------------------------------------------------------- T1
def t1():
    print("T1  reviewer's counterexample, exact over all tables")
    ok = True
    for K, l in ((3, 1), (3, 2), (4, 2)):
        res = {}
        for rule_name, rule in (("OLD", entry_old), ("NEW", entry_new)):
            hits, total = Fraction(0), 0
            for a in range(K):
                for b in range(K):
                    keys = {"a": (0, a), "b": (1, b)}
                    before = [rule((a, y), keys, set()) for y in range(K)]
                    after = [rule((a, y), keys, {"a"}) for y in range(K)]
                    distinct = sorted(set(before + after), key=repr)
                    idx = {e: i for i, e in enumerate(distinct)}
                    nhit = 0
                    for vals in itertools.product(range(2 ** l), repeat=len(distinct)):
                        unchanged = [y for y in range(K)
                                     if vals[idx[before[y]]] == vals[idx[after[y]]]]
                        guess = unchanged[0] if unchanged else 0
                        probe = ((a + 1) % K, guess)
                        nhit += in_S(probe, keys, {"a"})
                    hits += Fraction(nhit, (2 ** l) ** len(distinct))
                    total += 1
            res[rule_name] = hits / total
        prior = Fraction(1, K)
        print(f"    K = {K}, {l}-bit outputs: Pr[final query in S] OLD = {res['OLD']} "
              f"({float(res['OLD']):.4f}), NEW = {res['NEW']}, a-priori bound max_x Pr[x in S] = {prior}")
        ok &= res["OLD"] > prior and res["NEW"] == prior
    check("OLD rule leaks b (hit probability above the bound); NEW rule meets it exactly", ok)
    return ok


# ---------------------------------------------------------------- T2
def t2():
    print("T2  equality patterns, three keys (two share a slot), owner commitment, four phases")
    K = 4
    pts = list(itertools.product(range(K), repeat=2))
    phases = [set(), {"a"}, {"a", "b"}, {"a", "b", "c"}]
    ok_new, bad_old, groups_total, offS_ok = True, 0, 0, True
    for rule_name, rule in (("OLD", entry_old), ("NEW", entry_new)):
        for p in range(len(phases)):
            groups = {}
            for a, b, c in itertools.product(range(K), repeat=3):
                if b == c:
                    continue                      # distinct key triples (outside E_coll)
                keys = {"a": (0, a), "b": (1, b), "c": (1, c)}
                reads = [("H", (a, b))]           # owner commitment c_o = H(X_o), X_o = (a, b)
                for q in range(p + 1):
                    reads += [rule(x, keys, phases[q]) for x in pts]
                    if rule_name == "NEW":
                        for x in pts:
                            if not in_S(x, keys, phases[q]) and rule(x, keys, phases[q]) != ("H", x):
                                offS_ok = False
                opened = tuple((k, dict(a=a, b=b, c=c)[k]) for k in sorted(phases[p]))
                groups.setdefault(opened, set()).add(canon(reads))
            nbad = sum(1 for v in groups.values() if len(v) > 1)
            if rule_name == "NEW":
                ok_new &= nbad == 0
                groups_total += len(groups)
            else:
                bad_old += nbad
            print(f"    {rule_name} phase {p} (open {sorted(phases[p])}): {len(groups)} groups of equal "
                  f"open values, {nbad} with a view pattern that depends on hidden keys")
    check("NEW: the view law depends only on open keys, in every phase and every assignment", ok_new)
    check("NEW equals H at every point outside S (hypothesis of Lemma H)", offS_ok)
    check("OLD: some view pattern depends on a hidden key (counterexample reproduced)", bad_old > 0)


# ---------------------------------------------------------------- T3 (statevectors)
def rand_unitary(d, rng):
    cols = []
    for _ in range(d):
        v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(d)]
        for u in cols:
            ip = sum(u[i].conjugate() * v[i] for i in range(d))
            v = [v[i] - ip * u[i] for i in range(d)]
        nrm = math.sqrt(sum(abs(z) ** 2 for z in v))
        cols.append([z / nrm for z in v])
    return [[cols[j][i] for j in range(d)] for i in range(d)]   # columns orthonormal


def matvec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v)) if v[j] != 0) for i in range(len(M))]


def t3():
    print("T3  exact density matrices: superposition calls, adaptive unitaries, all tables, all keys")
    K = 2
    pts = list(itertools.product(range(K), repeat=2))          # x index = 2 x1 + x2
    D = 4 * 2 * 2                                               # x (4) * y (1 bit) * w (1 bit)
    rng = random.Random(20261205)
    U0 = [rand_unitary(D, rng) for _ in range(3)]               # before a opens
    U1 = {a: [rand_unitary(D, rng) for _ in range(3)] for a in range(K)}   # after, may depend on a
    Ufin = {a: rand_unitary(D, rng) for a in range(K)}
    ncalls = 6
    phase_of = [0, 0, 0, 1, 1, 1]

    def idx(xi, y, w):
        return (xi * 2 + y) * 2 + w

    def run(oracle_by_call, a):
        psi = [0j] * D
        psi[0] = 1
        states = []
        for k in range(ncalls):
            U = U0[k] if k < 3 else U1[a][k - 3]
            psi = matvec(U, psi)
            states.append(psi)
            f = oracle_by_call[k]
            new = [0j] * D
            for xi in range(4):
                for y in range(2):
                    for w in range(2):
                        new[idx(xi, y ^ f[xi], w)] += psi[idx(xi, y, w)]
            psi = new
        return matvec(Ufin[a], psi), states

    def zero_rho():
        return [[0j] * D for _ in range(D)]

    out = {}
    for rule_name, rule in (("OLD", entry_old), ("NEW", entry_new)):
        rho = {}                          # (a, b, k) -> averaged density matrix before call k (G-run)
        mass = {}                         # (a, b, k) -> E ||Pi_k phi_k||^2
        pfinal_H, pfinal_G = {}, {}       # (a, b) -> averaged final basis distribution
        pin = {}                          # (a, b, k) -> averaged input distribution p_k(x)
        for a in range(K):
            for b in range(K):
                keys = {"a": (0, a), "b": (1, b)}
                opens = [set(), {"a"}]
                Gent = [[rule(x, keys, opens[phase_of[k]]) for x in pts] for k in range(ncalls)]
                Hent = [("H", x) for x in pts]
                distinct = sorted(set(sum(Gent, []) + Hent), key=repr)
                pos = {e: i for i, e in enumerate(distinct)}
                ntab = 2 ** len(distinct)
                for k in range(ncalls):
                    rho[(a, b, k)] = zero_rho()
                    mass[(a, b, k)] = 0.0
                    pin[(a, b, k)] = [0.0] * 4
                pfinal_H[(a, b)] = [0.0] * D
                pfinal_G[(a, b)] = [0.0] * D
                for vals in itertools.product((0, 1), repeat=len(distinct)):
                    G = [[vals[pos[e]] for e in Gent[k]] for k in range(ncalls)]
                    Hf = [vals[pos[e]] for e in Hent]
                    finG, stG = run(G, a)
                    finH, _ = run([Hf] * ncalls, a)
                    for k in range(ncalls):
                        st = stG[k]
                        r = rho[(a, b, k)]
                        for i in range(D):
                            if st[i] == 0:
                                continue
                            for j in range(D):
                                r[i][j] += st[i] * st[j].conjugate() / ntab
                        Sk = [in_S(x, keys, opens[phase_of[k]]) for x in pts]
                        for xi in range(4):
                            px = sum(abs(st[idx(xi, y, w)]) ** 2 for y in range(2) for w in range(2))
                            pin[(a, b, k)][xi] += px / ntab
                            if Sk[xi]:
                                mass[(a, b, k)] += px / ntab
                    for i in range(D):
                        pfinal_G[(a, b)][i] += abs(finG[i]) ** 2 / ntab
                        pfinal_H[(a, b)][i] += abs(finH[i]) ** 2 / ntab
        # (i) Lemma L: phase 0 state independent of (a, b); phase 1 state given a independent of b
        dev = 0.0
        for k in range(ncalls):
            if phase_of[k] == 0:
                ref = rho[(0, 0, k)]
                comps = [rho[(a, b, k)] for a in range(K) for b in range(K)]
            else:
                comps = []
                for a in range(K):
                    ref_a = rho[(a, 0, k)]
                    comps += [(ref_a, rho[(a, b, k)]) for b in range(K)]
            if phase_of[k] == 0:
                for M in comps:
                    dev = max(dev, max(abs(M[i][j] - ref[i][j]) for i in range(D) for j in range(D)))
            else:
                for R0, M in comps:
                    dev = max(dev, max(abs(M[i][j] - R0[i][j]) for i in range(D) for j in range(D)))
        # (ii) per-call mass: average over hidden keys against max_x Pr[x in S_k | open values]
        worst_ratio, exact_dev = 0.0, 0.0
        for k in range(ncalls):
            if phase_of[k] == 0:
                groups = {None: [(a, b) for a in range(K) for b in range(K)]}
            else:
                groups = {a: [(a, b) for b in range(K)] for a in range(K)}
            for g, members in groups.items():
                avg_mass = sum(mass[(a, b, k)] for a, b in members) / len(members)
                prS = []
                for xi, x in enumerate(pts):
                    cnt = 0
                    for a, b in members:
                        keys = {"a": (0, a), "b": (1, b)}
                        cnt += in_S(x, keys, [set(), {"a"}][phase_of[k]])
                    prS.append(cnt / len(members))
                bound = max(prS)
                worst_ratio = max(worst_ratio, avg_mass / bound)
                # with independence, E mass = sum_x p(x) Pr[x in S] with p taken from any member
                a0, b0 = members[0]
                pred = sum(pin[(a0, b0, k)][xi] * prS[xi] for xi in range(4))
                exact_dev = max(exact_dev, abs(avg_mass - pred))
        # (iii) Lemma H, averaged form, for every basis event, per opened value a
        slack = float("inf")
        for a in range(K):
            members = [(a, b) for b in range(K)]
            hyb = 2 * sum(math.sqrt(sum(mass[(a2, b2, k)] for a2, b2 in members) / len(members))
                          for k in range(ncalls))
            for i in range(D):
                pH = sum(pfinal_H[m][i] for m in members) / len(members)
                pG = sum(pfinal_G[m][i] for m in members) / len(members)
                slack = min(slack, math.sqrt(pG) + hyb - math.sqrt(pH))
        out[rule_name] = (dev, worst_ratio, exact_dev, slack)
        print(f"    {rule_name}: max |rho(b) - rho(b')| = {dev:.2e}; max E-mass / bound = {worst_ratio:.4f}; "
              f"|E-mass - sum_x p(x) Pr[x in S]| = {exact_dev:.2e}; min Lemma H slack = {slack:.4f}")
    dn, rn, en, sn = out["NEW"]
    do = out["OLD"][0]
    check("NEW: G-run state independent of hidden keys (Lemma L), to 1e-12", dn < 1e-12)
    check("NEW: per-call mass equals sum_x p(x) Pr[x in S_k] and is <= max_x Pr[x in S_k]",
          en < 1e-12 and rn <= 1 + 1e-12)
    check("Lemma H (averaged form) holds for every basis event, both rules", sn >= -1e-12 and out["OLD"][3] >= -1e-12)
    check("OLD: G-run state depends on a hidden key (difference > 1e-6)", do > 1e-6)


# ---------------------------------------------------------------- T4
def t4():
    print("T4  one call to b simulates the oracle of F_b(x) = u_{b(x)}(x) (Lemma S, no factor two)")
    nD, l = 3, 2
    Y = 2 ** l
    rng = random.Random(7)
    ok, calls_used = True, set()

    def idx(x, y, z):
        return (x * Y + y) * 2 + z

    def had_y(v):
        out = [0j] * len(v)
        for x in range(nD):
            for z in range(2):
                for y in range(Y):
                    amp = v[idx(x, y, z)]
                    if amp == 0:
                        continue
                    for k in range(Y):
                        sign = -1 if bin(y & k).count("1") % 2 else 1
                        out[idx(x, k, z)] += amp * sign / math.sqrt(Y)
        return out

    def had_z(v):
        out = [0j] * len(v)
        for x in range(nD):
            for y in range(Y):
                a0, a1 = v[idx(x, y, 0)], v[idx(x, y, 1)]
                out[idx(x, y, 0)] = (a0 + a1) / math.sqrt(2)
                out[idx(x, y, 1)] = (a0 - a1) / math.sqrt(2)
        return out

    def cz(v, d):
        out = list(v)
        for x in range(nD):
            for k in range(Y):
                c = bin(k & d[x]).count("1") % 2
                if c:
                    out[idx(x, k, 1)] = -out[idx(x, k, 1)]
        return out

    for trial in range(40):
        u0 = [rng.randrange(Y) for _ in range(nD)]
        u1 = [rng.randrange(Y) for _ in range(nD)]
        d = [u0[x] ^ u1[x] for x in range(nD)]
        for bvec in itertools.product((0, 1), repeat=nD):
            ncall = 0

            def Ob(v):
                out = [0j] * len(v)
                for x in range(nD):
                    for y in range(Y):
                        for z in range(2):
                            out[idx(x, y, z ^ bvec[x])] += v[idx(x, y, z)]
                return out

            for x in range(nD):
                for y in range(Y):
                    v = [0j] * (nD * Y * 2)
                    v[idx(x, y, 0)] = 1
                    # y ^= u0(x)
                    w = [0j] * len(v)
                    for xx in range(nD):
                        for yy in range(Y):
                            for z in range(2):
                                w[idx(xx, yy ^ u0[xx], z)] += v[idx(xx, yy, z)]
                    w = had_y(w)
                    w = had_z(w)          # z: |0> -> |+>
                    w = cz(w, d)          # |+> -> |-> where c = k . d(x) = 1
                    w = Ob(w)             # the single call to b
                    ncall += 1
                    w = cz(w, d)
                    w = had_z(w)
                    w = had_y(w)
                    F = u1[x] if bvec[x] else u0[x]
                    target = idx(x, y ^ F, 0)
                    err = max(abs(w[i] - (1 if i == target else 0)) for i in range(len(w)))
                    ok &= err < 1e-12
            calls_used.add(ncall // (nD * Y))
    check(f"one b-call per F-call reproduces F_b exactly (40 random (u0, u1), all 8 b, all inputs); "
          f"calls per F-call: {sorted(calls_used)}", ok and calls_used == {1})


# ---------------------------------------------------------------- B (bounds)
def lg(x):
    return math.log2(x) if x > 0 else float("-inf")


N_E = 144 * 6553          # records per epoch at P = 144 (R_max = 262,144 bytes, 40-byte commitments)
K_ADDR = 3072             # hidden values per address, K = 2L + Lambda L + 3 (PROOF-E2.md rev 3, 4.2)
BUDGETS = {"I": (2.0 ** 32, 2.0 ** 36, 2.0 ** 40), "II": (2.0 ** 40, 2.0 ** 44, 2.0 ** 44)}   # N_A, N_T', N_I


def eps_S(n, m):
    return 64 * m * 2.0 ** -n


def eps_G(Q, n, m, NI, NT=0.0, b=256, two_call=False):
    qq = (2 * Q + 1) if two_call else (Q + 1)
    t = dict(blind=64 * m * Q * 2.0 ** -n,
             chain=8 * qq ** 2 * m * 2.0 ** -n,
             record=8 * qq ** 2 * 64 * N_E * 2.0 ** -320,
             tree=8 * qq ** 2 * NT * 2.0 ** -b,
             intent=216 * (Q + NI + 2) ** 3 * 2.0 ** -512)
    return sum(t.values()), t


def qdep(Q, n, m, NI, NT=0.0, b=256, two_call=False):
    g, _ = eps_G(Q, n, m, NI, NT, b, two_call)
    return (math.sqrt(g) + 2 * Q * math.sqrt(eps_S(n, m))) ** 2


def consts(n, NA, NT, b, m):
    return dict(B_salt=(NA ** 3 * 2.0 ** -257 if m == 2 else 0.0),
                B_coll=(NA * K_ADDR) ** 2 * 2.0 ** -(n + 1),
                B_treeown=NT ** 2 * 2.0 ** -(b + 1))


def cross(fn, lo=40.0, hi=300.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(2.0 ** mid) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def bounds():
    print("B   bounds of Theorem 1-Q (PROOF-E2-QROM.md); log2 values")
    print("    Pr[BAD and not Fork] <= ( sqrt(eps_G) + 2 Q sqrt(eps_S) )^2 + Adv_fb^Q + B_salt + B_coll + B_treeown")
    print("    eps_S = 64 m 2^-n")
    print("    eps_G = 64 m Q 2^-n + 8 (Q+1)^2 ( m 2^-n + 64 N_e 2^-320 + N_T' 2^-b ) + 216 (Q + N_I + 2)^3 2^-512")
    print("    constants: B_salt = N_A^3 2^-257 (m = 2 only), B_coll = (N_A K)^2 2^-(n+1), B_treeown = N_T'^2 2^-(b+1)")
    print(f"    N_e = {N_E} = 2^{lg(N_E):.2f}; K = {K_ADDR}; budgets I (N_A, N_T', N_I) = (2^32, 2^36, 2^40), "
          "II = (2^40, 2^44, 2^44)")
    rows = []
    for n in (256, 320):
        for m in (2, 1):
            if n == 256 and m == 1:
                continue      # a full-width salt does not fit one SHA-256 compression at n_v = 32
            NI = 2.0 ** 44
            own = cross(lambda Q: qdep(Q, n, m, NI))
            own2 = cross(lambda Q: qdep(Q, n, m, NI, two_call=True))
            alone = dict(
                hiding=cross(lambda Q: (2 * Q * math.sqrt(eps_S(n, m))) ** 2),
                chain=cross(lambda Q: eps_G(Q, n, m, NI)[1]["chain"]),
                record=cross(lambda Q: eps_G(Q, n, m, NI)[1]["record"]),
                intent=cross(lambda Q: eps_G(Q, n, m, NI)[1]["intent"]))
            tag = f"n = {n} (n_v = {n // 8}), m = {m}" + ("  [salt = all of B]" if m == 1 else "  [16-byte salt]")
            print(f"  {tag}: eps_S = 2^{lg(eps_S(n, m)):.1f}")
            print(f"    query-dependent E2 terms reach 1 at Q = 2^{own:.2f} (hiding alone 2^{alone['hiding']:.2f}, "
                  f"chain 2nd preimage 2^{alone['chain']:.2f}, records 2^{alone['record']:.2f}, "
                  f"intent collisions 2^{alone['intent']:.2f}); two-call Lemma S: 2^{own2:.2f}")
            for bud, (NA, NT, NI) in BUDGETS.items():
                for b in (256, 320):
                    c = consts(n, NA, NT, b, m)
                    floor_own = c["B_salt"] + c["B_coll"]
                    tot = cross(lambda Q: qdep(Q, n, m, NI, NT, b))
                    v64 = qdep(2.0 ** 64, n, m, NI) + floor_own
                    v128 = qdep(2.0 ** 128, n, m, NI) + floor_own
                    t64 = qdep(2.0 ** 64, n, m, NI, NT, b) + sum(c.values())
                    t128 = qdep(2.0 ** 128, n, m, NI, NT, b) + sum(c.values())
                    cs = ", ".join(f"{k} 2^{lg(v):.1f}" if v > 0 else f"{k} 0" for k, v in c.items())
                    print(f"    budget {bud}, b = {b}: E2 own at Q = 2^64: 2^{lg(v64):.1f}, at 2^128: 2^{lg(v128):.1f};"
                          f" with tree: 2^{lg(t64):.1f}, 2^{lg(t128):.1f}; total order one at 2^{tot:.2f}; [{cs}]")
                    rows.append((n, m, bud, b, own, tot, max(c.values())))
    print()
    print("    128-bit verdicts (order one at >= 2^128 and every constant <= 2^-128):")
    for n, m, bud, b, own, tot, cmax in rows:
        own_ok = own >= 128 and cmax <= 2.0 ** -128
        tot_ok = tot >= 128 and cmax <= 2.0 ** -128
        print(f"      n_v = {n // 8}, m = {m}, budget {bud}, b = {b}: E2's own terms 2^{own:.2f} "
              f"{'MET' if own_ok else 'NOT met'}; with the tree term 2^{tot:.2f} {'MET' if tot_ok else 'NOT met'}")
    check("n_v = 40: E2's own terms >= 2^128 with every constant <= 2^-128, both budgets",
          all(r[4] >= 128 and r[6] <= 2.0 ** -128 for r in rows if r[0] == 320))
    check("n_v = 40, b = 320 (format D40): total including the tree term >= 2^128, both budgets",
          all(r[5] >= 128 for r in rows if r[0] == 320 and r[3] == 320))
    check("b = 256 (formats O, D32): total below 2^128 at both budgets (inherited tree term)",
          all(r[5] < 128 for r in rows if r[3] == 256))
    check("n_v = 32: E2's own terms below 2^128 (not met)", all(r[4] < 128 for r in rows if r[0] == 256))


if __name__ == "__main__":
    t1()
    t2()
    t3()
    t4()
    bounds()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
