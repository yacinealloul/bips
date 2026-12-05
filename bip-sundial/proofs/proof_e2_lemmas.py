"""proof_e2_lemmas.py: brute-force toy versions of the lemmas of PROOF-E2.md.

Run: python3 -I proof_e2_lemmas.py

Hash outputs are truncated to a few bits so that the probabilities in the lemmas can be measured by
counting. Every check compares a measured rate or an exhaustive result with the stated bound.

  K1  Key schedule (Lemma K, combinatorial part): from any set of releases, the (epoch, level) pairs
      reachable by hashing are exactly the closed form: two chains [i_min, i_max] with the level cap,
      single chain every position <= q_max. Exhaustive over all release sets for small L, Lambda.
  K2  Tweaked chains, multi-target (Lemma K, probability part): with distinct tweaks, an adversary
      that attacks N chains at once succeeds at about q * 2^-n, not q * N * 2^-n. Without tweaks the
      N factor appears. Measured on n = 12 bit toy hashes.
  T   Timing lemma (Lemma T): every spend that uses a key made computable only by a later release, or a
      ladder level above the released one, lies at a height the release tip already covered by at
      least M_T + 1 blocks. Exhaustive over P <= 12, M_T <= P - 1, releases e < e2.
  C   Record search (Lemma C): after the key is known, hitting one of N_e existing 40-byte records with
      a new intent succeeds at about q * N_e * 2^-n per query. Measured on n = 14 bit toy records.
  RET Retention (Lemma Ret): the epoch window never allows a record older than 2P - 1 <= 287 blocks,
      so the 288-block retention rule never removes a spend the epoch rule allows.
  RUIN Catch-up probability of section 6: Monte Carlo of the attacker's race against the closed form.

Added in the revision (PROOF-E2.md section 13):
  K3  Key tweak (finding 2): an untweaked single-chain key input g lets one query test every hidden g at
      once (rate about q N 2^-n); with sigma || e in the input a query names one address (about q 2^-n).
  PRE Chain second preimage (finding 1): after a release of epoch index i, a search for another preimage
      of the released g at the next tweak succeeds at about q m 2^-n, and every value found verifies for
      epoch index i + 1 (still open at the release). Toy 12-bit chain values.
  HYB Lemma H (adaptive hybrid) on a 64-dimensional statevector: a hidden set that shrinks at two
      release times; checks ||psi_H - psi_G|| <= 2 sum_k ||Pi_k phi_k|| in every instance, and the
      exact average of ||Pi_k phi_k||^2 over the hidden points against max_x Pr[x in S_k].
  SRCH Lemma S (staged marked search): Grover's algorithm, the best generic search, against the bound
      8 (Q + 1)^2 lambda, with half of the domain opened half-way through.
  GRP Group windows (finding 10): same-P groups always have a window of P - max M_T >= 3 blocks; for
      mixed-P pairs, how many never have one.
"""
import hashlib
import itertools
import random


def h(tag, msg, bits):
    d = hashlib.sha256(tag + msg).digest()
    return int.from_bytes(d[:4], "big") >> (32 - bits)


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    return ok


# ---------------------------------------------------------------- K1
def k1():
    """Positions are abstract here: reachability in the chain graph, which is what hashing gives
    (f_{i+1} = Ff(f_i), g_{q-1} = Fg(g_q)), assuming no inversion."""
    ok = True
    n_sets = 0
    for L in (3, 4, 5):
        for Lam in (1, 2, 3):
            pairs = [(i, j) for i in range(L) for j in range(Lam)]
            for k in (1, 2, 3):
                for rel in itertools.combinations(pairs, k):
                    n_sets += 1
                    fknown = set()
                    gknown = set()
                    for i, j in rel:
                        fknown |= set(range(i, L + 1))
                        gknown |= set(range(0, Lam * i + j + 2))
                    reach2 = {(i, j) for i, j in pairs if i in fknown and Lam * i + j + 1 in gknown}
                    imin = min(i for i, _ in rel)
                    qmax = max(Lam * i + j + 1 for i, j in rel)
                    closed2 = {(i, j) for i, j in pairs if i >= imin and Lam * i + j + 1 <= qmax}
                    reach1 = {(i, j) for i, j in pairs if Lam * i + j + 1 in gknown}
                    closed1 = {(i, j) for i, j in pairs if Lam * i + j + 1 <= qmax}
                    ok &= reach2 == closed2 and reach1 == closed1
                    if k == 1:
                        (i0, j0), = rel
                        # two chains, one release: only epoch i0, levels <= j0 (independence)
                        ok &= reach2 == {(i0, j) for j in range(j0 + 1)}
    return check(f"K1: {n_sets} release sets: reachable keys equal the closed forms; one release of the "
                 f"two-chain schedule reaches only its own epoch at levels <= the released one", ok)


# ---------------------------------------------------------------- K2
def k2():
    n = 12
    N = 64
    q = 256
    trials = 400
    rnd = random.Random(1)
    res = {}
    for tweak in (True, False):
        wins = 0
        for t in range(trials):
            salts = [rnd.getrandbits(32).to_bytes(4, "big") for _ in range(N)]
            # released value y_k = F(x_k, tweak_k) for hidden x_k
            targets = []
            for k in range(N):
                xk = rnd.getrandbits(32).to_bytes(4, "big")
                tw = salts[k] if tweak else b""
                targets.append(h(b"T%d" % t + tw, xk, n))
            tset = set(targets) if not tweak else None
            won = False
            for _ in range(q):
                x = rnd.getrandbits(32).to_bytes(4, "big")
                if tweak:
                    k = rnd.randrange(N)               # a query names one tweak
                    if h(b"T%d" % t + salts[k], x, n) == targets[k]:
                        won = True
                        break
                else:
                    if h(b"T%d" % t, x, n) in tset:     # one query tests all targets
                        won = True
                        break
            wins += won
        res[tweak] = wins / trials
    b_tw = q * 2 ** -n
    b_un = q * N * 2 ** -n
    ok1 = res[True] <= 2 * b_tw + 0.02
    ok2 = res[False] > 5 * b_tw
    check(f"K2: {N} chains, {q} queries, n = {n}: tweaked success {res[True]:.3f} (bound q 2^-n = {b_tw:.3f})", ok1)
    return check(f"K2: untweaked success {res[False]:.3f} (about 1 - exp(-q N 2^-n) = "
                 f"{1 - (1 - N * 2 ** -n) ** q:.3f}): the tweak removes the N factor", ok2) and ok1


# ---------------------------------------------------------------- T
def lemma_t():
    bad = 0
    n = 0
    for P in range(2, 13):
        for M in range(0, P):
            for e in range(0, 6):
                for e2 in range(e, 9):
                    # release of e2 happens at tip >= (e2+1)P + M - 1, so heights <= (e2+1)P - 1 are covered
                    # by at least M + 1 blocks of the release-time view
                    covered_top = (e2 + 1) * P - 1
                    for s in range(0, 12 * P):
                        if not (s // P == e + 1 and s - (e + 1) * P >= M):
                            continue
                        n += 1
                        if e2 > e and s > covered_top:
                            bad += 1          # a spend for epoch e after the release of a later epoch
                    for hr in range(e * P, (e + 1) * P):
                        n += 1
                        if hr > covered_top:
                            bad += 1          # a record of epoch e above the covered heights
                    # depth of the covered region at the earliest release
                    tip = (e2 + 1) * P + M - 1
                    if tip - covered_top + 1 < M + 1:
                        bad += 1
    # the D = 2 counterexample: some spend of epoch e lies above the covered heights of release e + 1
    P, M, e = 4, 1, 3
    cx = [s for s in range(0, 60) if e + 1 <= s // P <= e + 2 and s - (e + 1) * P >= M and s > (e + 2) * P - 1]
    ok = check(f"T: {n:,} (P, M, e, e2, height) cases: every spend or record of an epoch e <= e2 lies at a "
               f"height that the release of e2 covers by >= M + 1 blocks; {bad} exceptions", bad == 0)
    return check(f"T: with a two-epoch window the lemma fails (spend heights {cx} of epoch {e} are above "
                 f"the cover of epoch {e + 1}'s release)", ok and len(cx) > 0)


# ---------------------------------------------------------------- C
def lemma_c():
    n = 14
    rnd = random.Random(2)
    out = []
    for Ne in (1, 16, 64):
        trials = 300
        q = 128
        wins = 0
        for t in range(trials):
            targets = {rnd.getrandbits(n) for _ in range(Ne)}   # junk placed before the key was known
            key = rnd.getrandbits(32).to_bytes(4, "big")
            for _ in range(q):
                intent = rnd.getrandbits(48).to_bytes(6, "big")
                if h(b"rec%d" % t, key + intent, n) in targets:
                    wins += 1
                    break
        rate = wins / trials
        bound = min(1.0, q * Ne * 2 ** -n)
        out.append(rate <= bound + 0.03)
        print(f"    N_e = {Ne:3d}: success {rate:.3f}, bound q N_e 2^-n = {bound:.3f}")
    return check("C: measured success within q N_e 2^-n for every N_e", all(out))


# ---------------------------------------------------------------- RET
def lemma_ret():
    worst = 0
    for P in (6, 12, 36, 144):
        for M in range(0, P - 2):
            for hr in range(0, 3 * P):
                e = hr // P
                for s in range((e + 1) * P + M, (e + 2) * P):
                    worst = max(worst, s - hr)
    return check(f"RET: largest record age the epoch rule allows = {worst} <= 288 (retention never binds)",
                 worst <= 288 and worst == 2 * 144 - 1)


# ---------------------------------------------------------------- RUIN
def ruin():
    rnd = random.Random(3)
    ok = True
    for a in (0.25, 0.35):
        for z in (2, 4):
            trials = 20000
            wins = 0
            for _ in range(trials):
                d = z                                    # attacker must gain z net blocks
                steps = 0
                while d > 0 and d < 60 and steps < 4000:
                    d += -1 if rnd.random() < a else 1
                    steps += 1
                wins += d <= 0
            rate = wins / trials
            closed = (a / (1 - a)) ** z
            ok &= abs(rate - closed) < 4 * (closed * (1 - closed) / trials) ** 0.5 + 0.002
            print(f"    a = {a}, net gain z = {z}: simulated {rate:.4f}, (a/(1-a))^z = {closed:.4f}")
    return check("RUIN: gambler's-ruin closed form matches simulation", ok)



# ---------------------------------------------------------------- K3
def k3():
    n, N, q, trials = 12, 64, 256, 400
    rnd = random.Random(11)
    res = {}
    for tweak in (True, False):
        wins = 0
        for t in range(trials):
            tw = [rnd.getrandbits(32).to_bytes(4, "big") for _ in range(N)]     # sigma || e per address
            hidden = [rnd.getrandbits(32).to_bytes(4, "big") for _ in range(N)]  # hidden g at q(i, 0)
            if tweak:
                keyin = {tw[k] + hidden[k] for k in range(N)}
            else:
                keyin = set(hidden)
            won = False
            for _ in range(q):
                x = (rnd.getrandbits(n) << 20).to_bytes(4, "big")              # guess of an n-bit value
                if tweak:
                    k = rnd.randrange(N)
                    cand = tw[k] + x
                else:
                    cand = x
                # hidden values are n-bit in this toy: compare on the top n bits
                if tweak:
                    won = (int.from_bytes(hidden[k], "big") >> (32 - n)) == (int.from_bytes(x, "big") >> (32 - n))
                else:
                    won = any((int.from_bytes(hv, "big") >> (32 - n)) == (int.from_bytes(x, "big") >> (32 - n))
                              for hv in hidden)
                if won:
                    break
            wins += won
        res[tweak] = wins / trials
    b_tw, b_un = q * 2 ** -n, 1 - (1 - N * 2 ** -n) ** q
    return check(f"K3: single-chain key input, {N} addresses, {q} queries, n = {n}: untweaked {res[False]:.3f} "
                 f"(about {b_un:.3f}), tweaked by sigma || e {res[True]:.3f} (bound q 2^-n = {b_tw:.3f})",
                 res[True] <= 2 * b_tw + 0.02 and res[False] > 5 * b_tw)


# ---------------------------------------------------------------- PRE
def pre():
    n = 12
    rnd = random.Random(5)
    L, i0 = 8, 2

    def stp(tag, x, salt, pos):
        return h(tag + salt + pos.to_bytes(4, "big"), x.to_bytes(4, "big"), n)

    trials, q = 300, 512
    wins = verified = 0
    for t in range(trials):
        salt = rnd.getrandbits(32).to_bytes(4, "big")
        f = [rnd.getrandbits(n)]
        for i in range(L):
            f.append(stp(b"f", f[i], salt, i))
        g = [None] * (L + 1)
        g[L] = rnd.getrandbits(n)
        for pos in range(L, 0, -1):
            g[pos - 1] = stp(b"g", g[pos], salt, pos)
        # release of epoch index i0 (Lambda = 1): (f_i0, g_{i0+1}); target: another preimage at position i0+2
        target, own = g[i0 + 1], g[i0 + 2]
        found = None
        for _ in range(q):
            x = rnd.getrandbits(n)
            if x != own and stp(b"g", x, salt, i0 + 2) == target:
                found = x
                break
        if found is None:
            continue
        wins += 1
        # verify epoch index i0 + 1 with f forward from the release and the found g
        fv = stp(b"f", f[i0], salt, i0)
        y = fv
        for k in range(i0 + 1, L):
            y = stp(b"f", y, salt, k)
        x = found
        for pos in range(i0 + 2, 0, -1):
            x = stp(b"g", x, salt, pos)
        verified += (y == f[L] and x == g[0])
    rate, bound = wins / trials, q * 2 ** -n
    return check(f"PRE: another preimage of the released g at the next tweak: success {rate:.3f} with {q} queries "
                 f"(q m 2^-n = {bound:.3f}, m = 1); {verified} of {wins} found values verify for epoch index "
                 f"{i0 + 1}, which is still open at the release (the QROM term 8 (Q+1)^2 m 2^-n is needed)",
                 wins > 0 and verified == wins and rate <= bound + 0.05)


# ---------------------------------------------------------------- HYB
def _unitary(rnd, d):
    cols = []
    for _ in range(d):
        v = [complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(d)]
        for c in cols:
            ip = sum(c[r].conjugate() * v[r] for r in range(d))
            v = [v[r] - ip * c[r] for r in range(d)]
        nv = sum(abs(z) ** 2 for z in v) ** 0.5
        cols.append([z / nv for z in v])
    return [[cols[c][r] for c in range(d)] for r in range(d)]       # matrix with these columns


def _mv(U, v):
    return [sum(a * b for a, b in zip(row, v)) for row in U]


def hyb():
    nX, nY, Q = 16, 4, 6
    d = nX * nY
    rnd = random.Random(8)
    U = [_unitary(rnd, d) for _ in range(Q + 1)]
    W = [rnd.randrange(nY) for _ in range(nX)]          # the G-run oracle before release (uniform)
    k1, k2 = 2, 4                                         # releases: x1 leaves S before query k1, x2 before k2
    patch = (1, 2)                                        # true outputs at the hidden points

    def oracle(v, F):
        out = [0j] * d
        for x in range(nX):
            for y in range(nY):
                out[x * nY + (y ^ F[x])] = v[x * nY + y]
        return out

    def run(Fs, S=None):
        v = [0j] * d
        v[0] = 1
        nb = []
        for k in range(Q):
            v = _mv(U[k], v)
            if S is not None:
                nb.append(sum(abs(v[x * nY + y]) ** 2 for x in S[k] for y in range(nY)) ** 0.5)
            v = oracle(v, Fs[k])
        return _mv(U[Q], v), nb

    worst_gap = 0.0
    ok_ineq = True
    tot = [0.0] * Q
    pairs = 0
    for x1 in range(nX):
        for x2 in range(nX):
            if x1 == x2:
                continue
            pairs += 1
            Hf = list(W)
            Hf[x1], Hf[x2] = patch                        # the real oracle: W outside, patched at hidden points
            S = [({x1, x2} if k < k1 else {x2} if k < k2 else set()) for k in range(Q)]
            Gs = []
            for k in range(Q):
                Gk = list(W)                              # G_k = R = W on S_k, H outside S_k
                for x in range(nX):
                    if x not in S[k]:
                        Gk[x] = Hf[x]
                Gs.append(Gk)
            psiH, _ = run([Hf] * Q)
            psiG, nb = run(Gs, S)
            dist = sum(abs(a - b) ** 2 for a, b in zip(psiH, psiG)) ** 0.5
            bound = 2 * sum(nb)
            ok_ineq &= dist <= bound + 1e-9
            # event: the final x register holds a hidden point
            pH = sum(abs(psiH[x * nY + y]) ** 2 for x in (x1, x2) for y in range(nY))
            pG = sum(abs(psiG[x * nY + y]) ** 2 for x in (x1, x2) for y in range(nY))
            ok_ineq &= abs(pH ** 0.5 - pG ** 0.5) <= dist + 1e-9
            worst_gap = max(worst_gap, dist / bound if bound else 0)
            for k in range(Q):
                tot[k] += nb[k] ** 2
    avg = [t / pairs for t in tot]
    eps = [(2 / nX if k < k1 else 1 / (nX - 1) if k < k2 else 0.0) for k in range(Q)]
    ok_avg = all(a <= e + 1e-9 for a, e in zip(avg, eps))
    print("    average ||Pi_k phi_k||^2 per query: " + ", ".join(f"{a:.4f}" for a in avg)
          + "  (max_x Pr[x in S_k]: " + ", ".join(f"{e:.4f}" for e in eps) + ")")
    print(f"    {pairs} hidden-point pairs; largest ||psi_H - psi_G|| / (2 sum ||Pi_k phi_k||) = {worst_gap:.3f}")
    return check("HYB: Lemma H holds in every instance, and in the G-run the per-query hit probability is at most "
                 "max_x Pr[x in S_k] for a set that shrinks at two release times", ok_ineq and ok_avg)


# ---------------------------------------------------------------- SRCH
def srch():
    nd, ny, tsize, Qmax, trials = 1024, 4096, 4, 30, 150
    lam = tsize / ny
    rnd = random.Random(9)
    succ = [0.0] * (Qmax + 1)
    for _ in range(trials):
        F = [rnd.randrange(ny) for _ in range(nd)]
        R = [rnd.randrange(ny) for _ in range(nd)]
        T = set(rnd.sample(range(ny), tsize))
        opened = Qmax // 2                                 # the second half of the domain opens here
        amp = [nd ** -0.5] * nd
        for k in range(Qmax + 1):
            succ[k] += sum(amp[x] ** 2 for x in range(nd) if F[x] in T and (x < nd // 2 or k >= opened))
            if k == Qmax:
                break
            for x in range(nd):
                val = F[x] if (x < nd // 2 or k >= opened) else R[x]
                if val in T:
                    amp[x] = -amp[x]
            mean = sum(amp) / nd
            amp = [2 * mean - a for a in amp]
    worst = max(succ[k] / trials / (8 * (k + 1) ** 2 * lam) for k in range(Qmax + 1))
    best = max(succ[k] / trials for k in range(Qmax + 1))
    print(f"    lambda = 2^{__import__('math').log2(lam):.0f}; best Grover success {best:.3f}; largest ratio "
          f"success / (8 (Q+1)^2 lambda) = {worst:.3f}")
    return check("SRCH: staged Grover search stays below 8 (Q+1)^2 lambda at every Q", worst <= 1.0)


# ---------------------------------------------------------------- GRP
def grp():
    allowed = [(6, 3), (12, 3), (12, 6), (36, 3), (36, 6), (36, 20), (144, 3), (144, 6), (144, 20), (144, 50),
               (144, 100)]
    ok = True
    for P in (6, 12, 36, 144):
        Ms = [M for PP, M in allowed if PP == P]
        for hr in range(5 * P, 6 * P):
            e = hr // P
            w = [s for s in range((e + 1) * P, (e + 2) * P) if all(s - (e + 1) * P >= M for M in Ms)]
            ok &= len(w) == P - max(Ms) and len(w) >= 3
    pairs = never = 0
    H = 144 * 36
    for a in allowed:
        for b in allowed:
            if a[0] >= b[0]:
                continue
            pairs += 1
            good = 0
            for hr in range(H, 2 * H):
                w1 = set(range((hr // a[0] + 1) * a[0] + a[1], (hr // a[0] + 2) * a[0]))
                w2 = set(range((hr // b[0] + 1) * b[0] + b[1], (hr // b[0] + 2) * b[0]))
                good += bool(w1 & w2)
            never += good == 0
    print(f"    mixed-P pairs: {never} of {pairs} never have a common spend window (hence V7 requires one P)")
    return check("GRP: every same-P group, any tiers, has a window of exactly P - max M_T >= 3 blocks", ok)

def main():
    r = [k1(), k2(), lemma_t(), lemma_c(), lemma_ret(), ruin(), k3(), pre(), hyb(), srch(), grp()]
    print(f"\n{sum(r)} of {len(r)} lemma checks pass")
    print("ALL CHECKS PASS" if all(r) else "SOME CHECKS FAIL")


if __name__ == "__main__":
    main()
