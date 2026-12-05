"""proof_e2_check.py: independent checks behind PROOF-E2-CHECK.md (written by the checker, not the author).

Run: python3 -I proof_e2_check.py

X1  Toy attack: after one release of epoch e, a single preimage of the released g value at the next
    position gives a complete, independent spend path for epoch e + 1, which is still open at release
    time. No reorg, no intent guess. Truncated 16-bit chain values so brute force finishes.
    Shows the classical E_K second clause is needed and that Theorem 1-Q lacks the matching Grover term.
X2  Single-chain variant: the key input g is not tweaked. Hit rate of untweaked key queries against
    N hidden values versus the tweaked two-chain input (f known, g hidden). Toy 12-bit values.
X3  Bounds recomputed independently, with the checker's corrections (missing QROM chain-preimage term,
    factor 64 on the record term, single-chain eps_S).
X4  Mixed-P groups: for which allowed (P, M_T) pairs the members' spend windows intersect (liveness).
X5  Recompute every number the note states (costs, windows, catch-up, N_e, crossing points).
"""
import hashlib
from math import log2

ok_all = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    ok_all.append(ok)
    return ok


# ---------------------------------------------------------------- X1
NB = 2  # bytes of a toy chain value (16 bits)


def th(tag, msg):
    t = hashlib.sha256(tag).digest()
    return hashlib.sha256(t + t + msg).digest()[:NB]


def sh(dom, msg, n):
    h = hashlib.shake_256()
    h.update(bytes([len(dom)]) + dom + msg)
    return h.digest(n)


def be(x, n):
    return x.to_bytes(n, "big")


def x1():
    L, P, M, e0 = 8, 6, 3, 1
    salt = sh(b"toy", b"salt", 16)
    sec = sh(b"toy", b"sec", 32)
    f = [sh(b"SE2/f", sec + salt, NB)]
    for i in range(L):
        f.append(th(b"SE2/f", f[i] + salt + be(i, 4)))
    N = L
    g = [None] * (N + 1)
    g[N] = sh(b"SE2/g", sec + salt, NB)
    for q in range(N, 0, -1):
        g[q - 1] = th(b"SE2/g", g[q] + salt + be(q, 4))
    F, G = f[L], g[0]

    def verify(i, fw, gw):
        y = fw
        for k in range(i, L):
            y = th(b"SE2/f", y + salt + be(k, 4))
        x = gw
        for st in range(i + 1):
            x = th(b"SE2/g", x + salt + be(i + 1 - st, 4))
        return y == F and x == G

    # owner releases epoch index i0 (absolute e = e0 + i0) at tip (e+1)P + M - 1, during epoch e + 1
    i0 = 2
    e = e0 + i0
    tip = (e + 1) * P + M - 1
    rel_f, rel_g = f[i0], g[i0 + 1]
    assert verify(i0, rel_f, rel_g)
    # attacker: f for index i0+1 is one forward step; g at position i0+2: any preimage of g[i0+1]
    fa = th(b"SE2/f", rel_f + salt + be(i0, 4))
    target = rel_g
    pres = []
    tries = 1 << (8 * NB)
    for c in range(tries):
        cand = c.to_bytes(NB, "big")
        if th(b"SE2/g", cand + salt + be(i0 + 2, 4)) == target:
            pres.append(cand)
    diff = [x for x in pres if x != g[i0 + 2]]
    pre = diff[0] if diff else (pres[0] if pres else None)
    got = pre is not None and verify(i0 + 1, fa, pre)
    other = pre is not None and pre != g[i0 + 2]
    print(f"    preimages of the released g at position {i0 + 2}: {len(pres)} (the owner's value and {len(diff)} others)")
    epoch_open = (e + 1) * P <= tip <= (e + 2) * P - 1
    check(f"X1: one preimage (exhaustive over 2^{8 * NB} toy values) of the released g at the next position "
          f"verifies for epoch index {i0 + 1}; epoch e+1 is open at the release tip {tip} "
          f"(epoch e+1 = heights {(e + 1) * P}..{(e + 2) * P - 1}); the attacker keys its own record there "
          f"and spends in epoch e+2 with no reorg (preimage differs from the owner's: {other})",
          got and epoch_open)


# ---------------------------------------------------------------- X2
def x2():
    import random
    rnd = random.Random(7)
    n = 12
    N_hidden = 64
    q = 256
    trials = 400

    def h(tag, msg):
        return int.from_bytes(hashlib.sha256(tag + msg).digest()[:4], "big") >> (32 - n)

    win_un = win_tw = 0
    for t in range(trials):
        tag = b"K%d" % t
        hidden = [rnd.getrandbits(n) for _ in range(N_hidden)]          # hidden g values, n bits
        hset = set(hidden)
        known_f = [rnd.getrandbits(32) for _ in range(N_hidden)]          # two-chain: f known, distinct
        # untweaked key input g alone: a guessed g that equals ANY hidden g is an owner key input
        if any(rnd.getrandbits(n) in hset for _ in range(q)):
            win_un += 1
        # two-chain key input f || g: f names one address, so one hidden g per query
        hit = False
        for _ in range(q):
            k = rnd.randrange(N_hidden)
            if rnd.getrandbits(n) == hidden[k]:
                hit = True
                break
        win_tw += hit
    r_un, r_tw = win_un / trials, win_tw / trials
    check(f"X2: Pr[some key query lands on an owner key input]: single chain (untweaked g) {r_un:.3f} "
          f"(about 1 - exp(-q N 2^-n) = {1 - (1 - N_hidden * 2 ** -n) ** q:.3f}); two chains (f fixes the "
          f"address) {r_tw:.3f} (q 2^-n = {q * 2 ** -n:.3f}): the single-chain E_k term carries N_A Lambda L",
          r_un > 5 * r_tw)


# ---------------------------------------------------------------- X3
def x3():
    m = 2
    NE = 144 * (262_144 // 40)
    NA, NI, NT = 2 ** 40, 2 ** 40, 2 ** 32
    eps_S = 64 * m * 2.0 ** -256

    def qrom(Q, extra_chain=True, rec_factor=1, epsS=eps_S):
        hide = 4 * (Q + 1) * epsS ** 0.5
        g = 2 * m * Q * 2.0 ** -256 + 8 * (Q + 1) ** 2 * (rec_factor * NE * 2.0 ** -320 + NI * 2.0 ** -512)
        if extra_chain:
            g += 8 * (Q + 1) ** 2 * m * 2.0 ** -256
        return (g ** 0.5 + hide) ** 2

    def cross(fn):
        lo, hi = 60.0, 200.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if fn(2.0 ** mid) >= 1:
                hi = mid
            else:
                lo = mid
        return lo

    a = cross(lambda Q: qrom(Q, extra_chain=False))
    b = cross(lambda Q: qrom(Q, extra_chain=True))
    c = cross(lambda Q: qrom(Q, extra_chain=True, rec_factor=64))
    chain_only = cross(lambda Q: 8 * (Q + 1) ** 2 * m * 2.0 ** -256)
    single = cross(lambda Q: qrom(Q, epsS=max(eps_S, NA * 1023 * 2.0 ** -256)))
    rec64 = 0.5 * (320 - log2(64 * NE) - 3)
    print(f"    note's E2 terms reach 1 at Q = 2^{a:.2f}; with the chain-preimage term 8(Q+1)^2 m 2^-256: 2^{b:.2f}; "
          f"plus factor 64 on records: 2^{c:.2f}")
    print(f"    chain-preimage term alone reaches 1 at Q = 2^{chain_only:.2f} (Grover: one tweak, m targets)")
    print(f"    single-chain variant as specified (eps_S >= N_A * N * 2^-256, N_A = 2^40, N = 1023): 2^{single:.2f}")
    print(f"    record term with factor 64: reaches 1 at 2^{rec64:.2f} (note: 2^148.6)")
    cl_rec64 = log2(64 * 2 ** 128 * NE) - 320
    print(f"    classical record term with factor 64 at q = 2^128: 2^{cl_rec64:.1f} (note: 2^-172.2)")
    check("X3: corrections move the E2 crossing by < 0.2 bit for two chains; the single-chain variant drops "
          "below 2^102 unless its key input is tweaked", abs(a - b) < 0.2 and single < 102)


# ---------------------------------------------------------------- X4
def x4():
    allowed = [(6, 3), (12, 3), (12, 6), (36, 3), (36, 6), (36, 20), (144, 3), (144, 6), (144, 20), (144, 50), (144, 100)]
    H = 144 * 36
    pairs = never = 0
    worst_frac = 0.0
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
            worst_frac = max(worst_frac, good / H)
            if good:
                assert abs(good / H - a[0] / b[0]) < 1e-9     # only records in the last small epoch of the big one
    print(f"    {pairs} mixed-P (P, M_T) pairs: {never} never have a common spend window; the others only for "
          f"records in the last P_small blocks of a P_big epoch (fraction P_small / P_big <= {worst_frac:.2f})")
    check("X4: mixed-P groups have a common window only for a fraction P_small / P_big of record heights, and "
          "never for most tier pairs (Theorem 2 covers one address only)", never > pairs // 2 and worst_frac <= 0.5)


# ---------------------------------------------------------------- X5
def x5():
    res = []
    wit = lambda el: 1 + 1 + el + 1 + 33
    res.append((41 + wit(73) / 4, 68.25))
    res.append((41 + wit(79) / 4, 69.75))
    res.append((41 + wit(41) / 4, 60.25))
    res.append((4_000_000 // (164 + wit(73)), 14_652))
    res.append((144 * (262_144 // 40), 943_632))
    res.append((round(log2(135) + 128 - 256, 1), -120.9))
    res.append((round(128 + log2(943_632) - 320, 1), -172.2))
    res.append((round(0.5 * (256 - 32 - 3), 1), 110.5))
    res.append((round(0.5 * (320 - log2(943_632) - 3), 1), 148.6))
    res.append((round(-0.5 * log2(16 * 64 * 2 * 2.0 ** -256), 1), 122.5))
    for a, M, v in ((0.30, 6, 2.7e-3), (0.45, 20, 1.5e-2), (0.45, 100, 1.6e-9)):
        res.append((float(f"{(a / (1 - a)) ** (M + 1):.1e}"), v))
    res.append((round(1023 * 6 / 144), 43))
    bad = [(x, y) for x, y in res if abs(x - y) > 1e-9 * max(1, abs(y)) and not (isinstance(y, float) and abs(x - y) <= 0.051 * abs(y))]
    check(f"X5: {len(res)} stated numbers recomputed; mismatches: {bad}", not bad)


def main():
    print("X1. Next-epoch preimage attack (toy)")
    x1()
    print("X2. Untweaked key input of the single-chain variant (toy)")
    x2()
    print("X3. Bounds with corrections")
    x3()
    print("X4. Mixed-P group windows")
    x4()
    print("X5. Numbers in the note")
    x5()
    print(f"\n{sum(ok_all)} of {len(ok_all)} checks pass")


if __name__ == "__main__":
    main()
