"""Fourth independent check of the E2 notes (PROOF-E2.md rev 7, PROOF-E2-QROM.md rev 5, PROOF-E2-E2E.md rev 1).

Run with: python3 -I proof_e2_check5.py   (standard library only, deterministic)
Recomputes the key figures from the printed formulas, written from scratch (no code shared with the authors' scripts).
"""
import itertools
import math
from fractions import Fraction

RESULTS = []


def check(name, ok):
    RESULTS.append(ok)
    print(("  PASS  " if ok else "  FAIL  ") + name)


def lg(x):
    return math.log2(x)


# ---------------------------------------------------------------------------------------------
print("C1  round-8 item 1: AC candidate key points, exhaustive toy written independently")
# Toy: N values, two chains f_0..f_L, g_0..g_L, pairing q(i, 0) = i (index i uses f_i and g_i), indices i < L.
# Release at i0 exposes f_j for j >= i0 and g_q for q <= i0. All 2L + 2 coordinates distinct (Good').
# Given the exposed values, hidden ones are uniform without replacement (Lemma L'(ii)). For every point (f, g) and
# every exposed assignment, compute Pr[(f, g) = (f_i, g_i) for some i < L with f_i or g_i hidden | tau, Good'].


def toy_masses(Nv, L, i0):
    coords = [("f", j) for j in range(L + 1)] + [("g", j) for j in range(L + 1)]
    exposed = [c for c in coords if (c[0] == "f" and i0 is not None and c[1] >= i0)
               or (c[0] == "g" and ((i0 is not None and c[1] <= i0) or c[1] == 0))]
    exposed = sorted(set(exposed + [("f", L)]))  # F = f_L and G = g_0 are public from creation
    hidden = [c for c in coords if c not in exposed]
    Z = len(coords)
    worst = Fraction(0)
    worst_case = {}
    # by symmetry of values, fix exposed values to 0..|E|-1
    ev = {c: k for k, c in enumerate(exposed)}
    rest = [v for v in range(Nv) if v not in ev.values()]
    assigns = list(itertools.permutations(rest, len(hidden)))
    for f in range(Nv):
        for g in range(Nv):
            hit = 0
            for a in assigns:
                val = dict(ev)
                val.update(zip(hidden, a))
                ok = False
                for i in range(L):
                    if (val[("f", i)], val[("g", i)]) == (f, g) and (("f", i) in hidden or ("g", i) in hidden):
                        ok = True
                        break
                hit += ok
            pr = Fraction(hit, len(assigns))
            fexp = f in [ev[c] for c in exposed if c[0] == "f"]
            gexp = g in [ev[c] for c in exposed if c[0] == "g"]
            case = "f exposed" if fexp else ("g exposed" if gexp else "neither")
            worst_case[case] = max(worst_case.get(case, Fraction(0)), pr)
            worst = max(worst, pr)
    # projected mass bound: p_Good' * Pr[.|tau,Good'] with p_Good' <= (N-Z+1)/N  ->  compare Pr[.|tau] to the
    # conditional form of (1 + L/N)/N, i.e. 1/(N-Z+1) + L/((N-Z+1)(N-Z+2))
    bound = Fraction(1, Nv - Z + 1) + Fraction(L, (Nv - Z + 1) * (Nv - Z + 2))
    coarse = Fraction(L, Nv - Z + 1)
    return worst, worst_case, bound, coarse


for (Nv, L, i0) in [(9, 2, 1), (9, 2, None), (10, 3, 2), (10, 3, 1)]:
    w, wc, bd, co = toy_masses(Nv, L, i0)
    cs = ", ".join(f"{k} {v}" for k, v in sorted(wc.items()))
    print(f"    N = {Nv}, L = {L}, release at i0 = {i0}: max conditional mass {w} (bound {bd}, coarse {co}); per case: {cs}")
    check(f"N = {Nv}, L = {L}, i0 = {i0}: every candidate key point within m(1 + L/N)/N and m L/N (conditional form)",
          w <= bd and w <= co)
    if i0 is not None and i0 >= 1:
        check(f"N = {Nv}, L = {L}, i0 = {i0}: the case revision 4 omitted (f hidden, g exposed) has positive mass",
              wc.get("g exposed", 0) > 0)

# ---------------------------------------------------------------------------------------------
print("C2  Theorem 1-Q' (AC, one chain, D40, n_v = 40) from the printed formula")
n = 320
m = 2
Lc = 1023
Ne = 943632
K = 3072
b = 320
BUD = {"I": (2.0 ** 32, 2.0 ** 36, 2.0 ** 40), "II": (2.0 ** 40, 2.0 ** 44, 2.0 ** 44)}


def B_ac1(Q, bud, cI=632.0):
    NA, NT, NI = BUD[bud]
    epsS = max(64 * m * Lc * 2.0 ** -n, NA * 2.0 ** -n)
    epsG = (Q * epsS + 8 * (Q + 1) ** 2 * m * 2.0 ** -n + 8 * (Q + 1) ** 2 * 64 * Ne * 2.0 ** -320
            + 8 * (Q + 1) ** 2 * NT * 2.0 ** -b + cI * (Q + NI + 1) ** 3 * 2.0 ** -512 + NT ** 2 * 2.0 ** -(b + 1))
    J = NA * 2 ** 24 * Lc + NA * K
    return (math.sqrt(epsG) + 2 * Q * math.sqrt(epsS)) ** 2 + NA ** 3 * 2.0 ** -257 + J ** 2 * 2.0 ** -(n + 1)


def crossover(f):
    lo, hi = 100.0, 200.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(2.0 ** mid) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def maxratio(f):
    return max(lg(f(2.0 ** (t / 16))) - t / 16 for t in range(0, 128 * 16 + 1))


want = {"I": (-24.5292, 140.2646), "II": (-16.5303, 136.2652)}
for bud in ("I", "II"):
    v = lg(B_ac1(2.0 ** 128, bud))
    x = crossover(lambda Q: B_ac1(Q, bud))
    print(f"    budget {bud}: bound at 2^128 2^{v:.4f}, crossover 2^{x:.4f}, max log2(B/Q) {maxratio(lambda Q: B_ac1(Q, bud)):.3f}")
    check(f"budget {bud}: AC one-chain row reproduced to 4 decimals", abs(v - want[bud][0]) < 5e-5 and abs(x - want[bud][1]) < 5e-5)

# ---------------------------------------------------------------------------------------------
print("C3  Lemma W composition (E2E 3.3), s = 320 and 256")
NW = {"I": 2.0 ** 32, "II": 2.0 ** 40}


def B_comb(Q, bud, s, tweak=False):
    nw = NW[bud]
    eps = (1 + nw ** 2 * 2.0 ** -129) * 2.0 ** -s if tweak else nw * 2.0 ** -s
    delta = nw ** 2 * 2.0 ** -(s + 129) if tweak else nw ** 2 * 2.0 ** -(s + 1)
    return (math.sqrt(B_ac1(Q, bud)) + 2 * Q * math.sqrt(eps)) ** 2 + delta


for bud, w in (("I", -24.1256), ("II", -16.1265)):
    v = lg(B_comb(2.0 ** 128, bud, 320))
    mr = maxratio(lambda Q: B_comb(Q, bud, 320))
    print(f"    s = 320, N_W = 2^{int(lg(NW[bud]))}: at 2^128 2^{v:.4f}, max log2(B/Q) {mr:.3f}")
    check(f"s = 320, budget {bud}: composed bound {w} reproduced and per-query criterion met", abs(v - w) < 5e-5 and mr <= -128)
for bud in ("I", "II"):
    v = lg(B_comb(2.0 ** 128, bud, 256))
    vt = lg(B_comb(2.0 ** 128, bud, 256, tweak=True))
    print(f"    s = 256, budget {bud}: at 2^128 2^{v:.2f} (untweaked), 2^{vt:.2f} (16-byte tweak)")
    check(f"s = 256, budget {bud}: not met with or without the tweak", v > 0 and vt > 0)
# seed term alone: 4 Q^2 N_W 2^-s <= Q 2^-128 at Q = 2^128  <=>  s >= 258 + log2 N_W
for bud in ("I", "II"):
    smin = 258 + lg(NW[bud])
    ok = 4 * 2.0 ** 256 * NW[bud] * 2.0 ** -smin <= 2.0 ** 0 + 1e-9 and 4 * 2.0 ** 256 * NW[bud] * 2.0 ** -(smin - 1) > 1
    check(f"seed criterion s >= 258 + log2 N_W = {smin:.0f} at budget {bud}", ok)

# ---------------------------------------------------------------------------------------------
print("C4  classical Theorem 1 at q = 2^128, budget II, D40: what '2^-152.0' in E2E 3.3 covers")
NA, NT, NI = BUD["II"]
q = 2.0 ** 128
nn = 320
eps_cl_terms = {
    "hiding m(q_s+2q_F+q_k+64q_c)2^-n": m * (q + 2 * q + q + 64 * q) * 2.0 ** -nn,
    "record 64 q_c N_e 2^-320": 64 * q * Ne * 2.0 ** -320,
    "tree q_T N_T' 2^-b": q * NT * 2.0 ** -b,
    "tree own N_T'^2 2^-(b+1)": NT ** 2 * 2.0 ** -(b + 1),
    "intent (q_I+N_I)^2 2^-513": (q + NI) ** 2 * 2.0 ** -513,
    "salt N_A^3 2^-257": NA ** 3 * 2.0 ** -257,
    "owner collisions (N_A K)^2 2^-(n+1)": (NA * K) ** 2 * 2.0 ** -(nn + 1),
}
for k, v in eps_cl_terms.items():
    print(f"    {k:38s} 2^{lg(v):8.2f}")
eps_cl = sum(eps_cl_terms.values())
seed = q * NW["II"] * 2.0 ** -320 + NW["II"] ** 2 * 2.0 ** -321
r_pre = q * NT * 2.0 ** -256
print(f"    eps_cl 2^{lg(eps_cl):.2f}; seed terms 2^{lg(seed):.2f}; sum 2^{lg(eps_cl + seed):.2f}")
print(f"    premise R, non-owner pre-evaluation of a root input, q_T N_T' 2^-256 = 2^{lg(r_pre):.2f} (per call 2^{lg(NT * 2.0 ** -256):.0f})")
check("'2^-152.0' is the seed terms only; the classical total at q = 2^128 is set by the salt constant (2^-137)",
      abs(lg(seed) + 152) < 0.01 and abs(lg(eps_cl + seed) + 137) < 0.1)
check("if R's pre-evaluation clause is kept as a term, it dominates the classical bound at q = 2^128 (2^-84) yet meets the per-query criterion",
      abs(lg(r_pre) + 84) < 0.01 and NT * 2.0 ** -256 <= 2.0 ** -128)

# ---------------------------------------------------------------------------------------------
print("C5  ML-DSA stock key generation (FIPS 204 Alg. 6: rho = first 32 bytes of H(xi || k || l)): exact Grover attack")


def grover(Q, Nt, bits=256):
    th = math.asin(math.sqrt(Nt) * 2.0 ** (-bits / 2))
    return min(1.0, math.sin((2 * Q + 1) * th) ** 2)


for e in (0, 20, 32, 40):
    Nt = 2.0 ** e
    first = None
    for t in range(0, 128 * 16 + 1):
        Q = 2.0 ** (t / 16)
        if grover(Q, Nt) > Q * 2.0 ** -128:
            first = t / 16
            break
    up = (256 - 3 - e) / 2
    print(f"    N_pk = 2^{e}: generic upper bound reaches one at 2^{up}; the Grover attack itself breaks B(Q) <= Q 2^-128 from Q = 2^{first}")
    check(f"N_pk = 2^{e}: a real attack (not only the upper bound) violates the per-query criterion", first is not None)
x40 = (320 - 3 - 32) / 2, (320 - 3 - 40) / 2
check("F2 (40-byte keygen seed) crossovers 2^142.5 / 2^138.5", x40 == (142.5, 138.5))

# ---------------------------------------------------------------------------------------------
print("C6  F3 (WOTS40) sizes, weight and worst-case hashing")


def rate_blocks(nbytes):
    return nbytes // 136 + 1


def wots(w, nbytes=40, h=2, okeys=True):
    lw = int(lg(w))
    len1 = nbytes * 8 // lw
    len2 = math.floor(lg(len1 * (w - 1)) / lw) + 1
    ln = len1 + len2
    sig = (1 if okeys else 0) + ln * nbytes + h * nbytes
    def cs(n):
        return len(str(n)) and (1 if n < 253 else 3)
    wit = 1 + cs(sig) + sig + 1 + 72 + 1 + 41
    vin = 41 + wit / 4
    pay = vin + 2 * 51 + 10.5
    # exact worst-case chain steps: max over checksum C of C + sum(w-1-digit_j(C))
    worst = 0
    for C in range(len1 * (w - 1) + 1):
        dig, x = [], C
        for _ in range(len2):
            dig.append(x % w)
            x //= w
        worst = max(worst, C + sum(w - 1 - d for d in dig))
    pk_in = 1 + 6 + 32 + 1 + ln * nbytes
    other = rate_blocks(pk_in) + h * rate_blocks(1 + 8 + 32 + 2 + 2 * nbytes) + rate_blocks(1 + 7 + 32 + 1 + 40 + 64) + 2
    return ln, sig, vin, pay, worst, worst + other


for w, h in ((16, 2), (16, 0), (256, 2)):
    ln, sig, vin, pay, worst, tot = wots(w, h=h, okeys=(h > 0))
    print(f"    w = {w}, h = {h}: {ln} chains, signature {sig} B, input {vin:.2f} vB, 1-in/2-out {pay:.2f} vB, "
          f"worst-case chain steps {worst}, Keccak-f about {tot}")
ln, sig, vin, pay, worst, tot = wots(16)
check("recommended F3: 83 chains, 3,401-byte signature, 921.00 vB per input, 1,033.50 vB per payment", (ln, sig, vin, pay) == (83, 3401, 921.0, 1033.5))
check("worst-case verification (exact chain-step maximum 1,230) is within the note's <= 1,276 Keccak-f", tot <= 1276)
chain_in = 1 + 9 + 32 + 1 + 2 + 1 + 40
check("chain input is 86 bytes, one Keccak-f block", chain_in == 86 and rate_blocks(chain_in) == 1)
Q = 2.0 ** 128
sk = 24 * (Q + 1) ** 2 * 2.0 ** -320
hid = (math.sqrt(24 * (Q + 1) ** 2 * 2.0 ** -320) + 2 * Q * math.sqrt(2.0 ** -320)) ** 2
print(f"    sketched Adv_fb at 2^128: 2^{lg(sk):.2f}; with a hiding term 2Q sqrt(2^-320) added in the O2H form: 2^{lg(hid):.2f}")
check("F3 sketch at 2^128 is 2^-59.42; a hiding term moves it by about one bit, criterion still met", abs(lg(sk) + 59.42) < 0.01 and lg(hid) < -57)

# ---------------------------------------------------------------------------------------------
print("C7  intent-collision constant (Zhandry 2015, arXiv 1312.1027 section 3.3: 24 C' (q + 1)^3 / N)")
Cp = 8 * math.pi ** 2 / 3
check("C' = pi^2 (2q)^3 / (3 q^3) = 8 pi^2 / 3 < 27 and 24 C' = 64 pi^2 < 632", Cp < 27 and 24 * Cp < 632 and abs(24 * Cp - 64 * math.pi ** 2) < 1e-9)
check("section 3.3 sum: 8 C' (geometric sum over k) + C' 8 (q+1)^3 * sum 1/2^(i-1) < 24 C'", 8 + 8 * 2 == 24)

# ---------------------------------------------------------------------------------------------
print("C8  ledger: Nakamoto's catch-up probability (white paper section 11), computed without cancellation")


def nakamoto(a, z):
    p, qq = 1 - a, a
    lam = z * qq / p
    tot = 0.0
    pk = math.exp(-lam)
    for k in range(0, z + 1):
        if k > 0:
            pk *= lam / k
        tot += pk * (qq / p) ** (z - k)
    k = z
    while True:
        k += 1
        pk *= lam / k
        tot += pk
        if pk < tot * 1e-18:
            break
    return tot


for a in (0.10, 0.25, 0.30):
    row = "  ".join(f"M_T={M}: 2^{lg(nakamoto(a, M + 1)):.1f}" for M in (3, 6, 20, 50, 100))
    print(f"    a = {a:.2f}: {row}")
first10 = next(M for M in range(1, 400) if nakamoto(0.10, M + 1) < 2.0 ** -128)
first25 = next(M for M in range(1, 1000) if nakamoto(0.25, M + 1) < 2.0 ** -128)
print(f"    smallest M_T with Nakamoto's estimate below 2^-128: {first10} (a = 0.10), {first25} (a = 0.25)")
check("table of E2E 5.3 reproduced (10 %, M_T = 3: 2^-8.2; M_T = 100: 2^-191.6)",
      abs(lg(nakamoto(0.1, 4)) + 8.2) < 0.05 and abs(lg(nakamoto(0.1, 101)) + 191.6) < 0.05)
check("the M_T = 100 tier is below 2^-128 against a 10 % attacker in this estimate, contrary to E2E 5.1's 'no bound below 2^-128 at E2's wait tiers'",
      nakamoto(0.1, 101) < 2.0 ** -128)
check("content binding: 8 (Q+1)^2 2^16 2^-256 reaches one at 2^118.5", abs((256 - 3 - 16) / 2 - 118.5) < 1e-12)

# ---------------------------------------------------------------------------------------------
print("C9  backup and derivation framing")
check("QW1-32: 4 + 320 + 28 = 32 x 11; QW1-44: 4 + 320 + 128 + 32 = 44 x 11", 4 + 320 + 28 == 32 * 11 and 4 + 320 + 128 + 32 == 44 * 11)
data_chars = math.ceil((1 + 40) * 8 / 5)
check("bech32m machine form: 'qw' + '1' + 66 data characters + 6 = 75 characters", 2 + 1 + data_chars + 6 == 75)
lens = {d: 1 + len(d) + 1 + 16 + 40 + lab for d, lab in
        (("QW1/e2addr", 9), ("QW1/fbpub", 13), ("QW1/fbsk", 16), ("QW1/mldsa", 13), ("QW1/backup", 0))}
check("derivation inputs are 68 to 82 bytes, one block each, none 34 bytes", min(lens.values()) == 68 and max(lens.values()) == 82
      and all(rate_blocks(v) == 1 for v in lens.values()))

print()
print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")
