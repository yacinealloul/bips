"""proof_e2_bounds.py: every number and parameter condition used in PROOF-E2.md (revision 2).

Run: python3 -I proof_e2_bounds.py   (output saved as proof_e2_bounds.out)

All logarithms base 2. Bounds are evaluated with exact rational arithmetic where it matters and
reported as log2. Nothing here is measured on hardware; time figures assume a per-call cost.

Two value profiles (PROOF-E2.md 1.2): n_v = 32 bytes (tagged SHA-256 chain steps, one compression each)
and n_v = 40 bytes (SHAKE256 chain steps, one Keccak-f[1600] each). n = 8 n_v is the size in bits of every
hidden value: chain values, address secrets and epoch keys.
"""
from fractions import Fraction
from math import log2

# ------------------------------------------------------------------ parameters (section 1)
P_SET = (6, 12, 36, 144)
TIERS = {0: (3, 80_000), 1: (6, 290_000), 2: (20, 13_800_000), 3: (50, 12_800_000_000), 4: (100, 21 * 10 ** 14)}
S_MAX = 1024
L_OF = {1: 1023, 4: 255}
R_MAX = 262_144
REC = 40                  # commitment bytes
N_MAX = 64
RETENTION = 288
SALT = 16
M_SHARE = 2               # max owner addresses sharing a salt, outside the salt event
PROFILES = (32, 40)
N_A_LOG, N_I_LOG, N_T_LOG = 40, 40, 32   # owner addresses, owner intents, owner P2MR tree nodes


def lg(x):
    return log2(x) if x > 0 else float("-inf")


fails = []


def need(label, ok):
    print(("  ok    " if ok else "  FAIL  ") + label)
    if not ok:
        fails.append(label)


def cross(fn, lo=40.0, hi=260.0):
    """Smallest log2 Q at which fn(Q) reaches 1 (fn increasing)."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(2.0 ** mid) >= 1:
            hi = mid
        else:
            lo = mid
    return hi


print("1. Parameter conditions")
for nv in PROFILES:
    inp = nv + SALT + 4
    if nv == 32:
        need(f"n_v = 32: chain step input {inp} bytes <= 55: one SHA-256 compression after the tag midstate", inp <= 55)
    else:
        sh_in = 1 + 5 + inp
        need(f"n_v = 40: chain step SHAKE256 input 1 + 5 + {inp} = {sh_in} bytes < 136 (rate): one Keccak-f per step",
             sh_in < 136)
for Lam, L in L_OF.items():
    worst = max((L - i) + (Lam * i + j + 1) for i in range(L) for j in range(Lam))
    need(f"Lambda = {Lam}, L = {L}: largest chain work per input = {worst} <= S_max = {S_MAX}", worst <= S_MAX)
valid = []
for P in P_SET:
    for T, (M, V) in TIERS.items():
        if M <= P - 3:
            valid.append((P, T))
need(f"tiers allowed (M_T <= P - 3): {len(valid)} pairs {sorted(valid)}", len(valid) == 11)
for P in P_SET:
    need(f"P = {P}: oldest record the epoch rule allows = 2P - 1 = {2 * P - 1} <= {RETENTION} (retention never binds)",
         2 * P - 1 <= RETENTION)
recs_per_block = R_MAX // REC
need(f"records per block <= {recs_per_block} < 2^16 (2-byte ordinal)", recs_per_block < 2 ** 16)
need("heights and e_0 fit in 3 bytes for the next 10^7 blocks", 2 ** 24 > 900_000 + 10 ** 7)
N_E = {P: P * recs_per_block for P in P_SET}
for P in P_SET:
    print(f"    N_e(P = {P}) = {N_E[P]:,} records per epoch (2^{lg(N_E[P]):.2f})")
NE = N_E[144]
print(f"    record targets per Hc query <= 64 N_e = 2^{lg(64 * NE):.2f}")
for P in P_SET:
    Ms = [TIERS[T][0] for PP, T in valid if PP == P]
    need(f"same-P groups at P = {P}: window P - max M_T = {P - max(Ms)} >= 3 for every tier mix", P - max(Ms) >= 3)

print("\n2. Witness size and vB (per-input vB = 41 + witness / 4; witness = count, len, element, len, control block 33)")


def wit(elem):
    return 1 + 1 + elem + 1 + 33


E2_PER_INPUT_B100 = 74.32      # vault_fix_costs.out: E2 single chain, 32-byte value, 1 input, batch 100
E2_PAY_B100 = 170.82           # same, 1 input 2 outputs
BASE_WIT = wit(41)
for nv in PROFILES:
    for name, nvals, lad in (("two chains", 2, 0), ("two chains, ladder", 2, 6), ("single chain", 1, 0),
                             ("single chain, ladder", 1, 6)):
        elem = nvals * nv + 3 + 1 + 3 + 2 + lad
        w = wit(elem)
        print(f"    n_v = {nv}, {name:21s}: element {elem:3d} B, witness {w:3d} B, {41 + w / 4:6.2f} vB")
    for name, nvals in (("two chains", 2), ("single chain", 1)):
        d = (wit(nvals * nv + 9) - BASE_WIT) / 4
        print(f"    n_v = {nv}, {name:12s} at batch 100: 1 input {E2_PER_INPUT_B100 + d:6.2f} vB "
              f"({100 * ((E2_PER_INPUT_B100 + d) / 57.5 - 1):+.1f} % vs P2TR 57.5); 1 in 2 out "
              f"{E2_PAY_B100 + d:6.2f} vB ({100 * ((E2_PAY_B100 + d) / 154 - 1):+.1f} % vs 154.0)")

print("\n3. Validation work (E2-D)")
for nv in PROFILES:
    w = wit(2 * nv + 9)
    inputs = 4_000_000 // (4 * 41 + w)
    calls = inputs * (S_MAX + 4)
    unit = "SHA-256 compressions" if nv == 32 else "Keccak-f[1600] permutations (+ ~4 SHA-256 for the tree)"
    print(f"    n_v = {nv}: at most {inputs:,} hash-path inputs per block; {inputs:,} x ({S_MAX} chain + ~4) = "
          f"{calls / 1e6:.1f} M {unit}")
    for ns in ((50, 100, 200) if nv == 32 else (100, 200, 400)):
        print(f"      {calls * ns * 1e-9:.2f} s at {ns} ns per call (assumed, not measured)")
print("    plus per input one SHAKE256 key and per group one SHAKE256 record (a few Keccak-f each)")

print("\n4. Address lifetime of the hash path (epochs L, absolute from e_0)")
for P in P_SET:
    for Lam, L in L_OF.items():
        days = L * P / 144
        print(f"    P = {P:3d}, Lambda = {Lam}: {L} epochs = {L * P:,} blocks = {days:,.0f} days")
print("    (vault_record_fixes.md 3.2 had S_max = 2,048, which doubles every lifetime: 85 days at P = 6)")

print("\n5. Classical ROM bound of Theorem 1 (log2 of each term); q = total oracle evaluations")
for nv in PROFILES:
    n = 8 * nv
    for qlog in (64, 90, 128):
        q = 2 ** qlog
        cF = 1 / (1 - Fraction(q + 2 ** N_A_LOG * S_MAX, 2 ** n))
        t_hide = (2 * M_SHARE * cF + M_SHARE + N_MAX * M_SHARE + M_SHARE) * Fraction(q, 2 ** n)
        t_rec = Fraction(N_MAX * q * NE, 2 ** (8 * REC))
        t_int = Fraction(q * 2 ** N_I_LOG, 2 ** 512) + Fraction(q * q, 2 ** 513)
        t_tree = Fraction(q * 2 ** N_T_LOG, 2 ** 256)
        t_salt = Fraction(2 ** (3 * N_A_LOG), 2 ** 257)
        print(f"    n = {n}, q = 2^{qlog}: hiding {lg(t_hide):7.1f}  records {lg(t_rec):7.1f}  intents {lg(t_int):7.1f}  "
              f"salts {lg(t_salt):7.1f}  | inherited P2MR tree {lg(t_tree):7.1f}")
    print(f"    n = {n}: hiding coefficient 2m c_F + m + 64m + m = 136 (c_F - 1 = 2^{lg(float(cF - 1)):.0f} at q = 2^128); "
          f"the hiding group reaches 1 at q = 2^{n - lg(136):.1f}")

print("\n6. QROM bound of Theorem 1-Q (log2); Q = total quantum oracle calls, including validation")
print("    Pr <= ( sqrt(eps_G) + 2 Q sqrt(eps_S) )^2 + Adv_fb^Q + Pr[E_salt] + Pr[E_coll]")
print("    eps_S = 64 m 2^-n;  eps_G = 2 m Q 2^-n + 8 (Q+1)^2 ( m 2^-n + 64 N_e 2^-320 + N_T 2^-256 ) + C_Z (Q+1)^3 2^-512")
CZ = 2 ** 10                    # stand-in for Zhandry's collision constant; any C_Z <= 2^28 changes no figure below
res = {}
for nv in PROFILES:
    n = 8 * nv
    epsS = N_MAX * M_SHARE * 2.0 ** -n

    def parts(Q, n=n, epsS=epsS):
        hide = 2 * Q * epsS ** 0.5
        blind = 2 * M_SHARE * Q * 2.0 ** -n
        chainpre = 8 * (Q + 1) ** 2 * M_SHARE * 2.0 ** -n
        rec = 8 * (Q + 1) ** 2 * N_MAX * NE * 2.0 ** -320
        coll = CZ * (Q + 1) ** 3 * 2.0 ** -512
        tree = 8 * (Q + 1) ** 2 * 2 ** N_T_LOG * 2.0 ** -256
        return hide, blind, chainpre, rec, coll, tree

    def e2(Q, parts=parts):
        hide, blind, chainpre, rec, coll, tree = parts(Q)
        return ((blind + chainpre + rec + coll) ** 0.5 + hide) ** 2

    def full(Q, parts=parts):
        hide, blind, chainpre, rec, coll, tree = parts(Q)
        return ((blind + chainpre + rec + coll + tree) ** 0.5 + hide) ** 2

    print(f"  n = {n}: eps_S = 2^{lg(epsS):.1f}")
    for qlog in (64, 100, 120, 128, 140):
        Q = 2.0 ** qlog
        hide, blind, chainpre, rec, coll, tree = parts(Q)
        print(f"    Q = 2^{qlog}: hiding {lg(hide):7.1f}  chain 2nd preimage {lg(chainpre):7.1f}  records {lg(rec):7.1f}  "
              f"collision {lg(coll):7.1f}  E2 total {lg(e2(Q)):7.1f}  | inherited tree {lg(tree):6.1f}")
    c_e2 = cross(e2)
    c_hide = cross(lambda Q: parts(Q)[0] ** 2)
    c_pre = cross(lambda Q: parts(Q)[2])
    c_rec = cross(lambda Q: parts(Q)[3])
    c_full = cross(full)
    res[n] = c_e2
    print(f"    E2 terms reach 1 at Q = 2^{c_e2:.2f}  (hiding alone 2^{c_hide:.2f}, chain second preimage alone "
          f"2^{c_pre:.2f}, records alone 2^{c_rec:.2f}); with the inherited tree term at 2^{N_T_LOG} nodes: 2^{c_full:.2f}")
    print(f"    best known attack on E2's own terms: one Grover preimage of an n-bit chain value, about "
          f"2^{n / 2:.0f} iterations; record search about 2^{(320 - lg(64 * NE)) / 2:.1f}")
need(f"n = 256 profile: certified 2^{res[256]:.2f} < 2^128 (128-bit target NOT met)", res[256] < 128)
need(f"n = 320 profile: certified 2^{res[320]:.2f} >= 2^128 (128-bit target met for E2's own terms)", res[320] >= 128)
q_tree = 0.5 * (256 - N_T_LOG - 3)
print(f"    inherited P2MR term alone reaches 1 at Q = 2^{q_tree:.1f} with 2^{N_T_LOG} tree nodes; it is below 2^128 for "
      f"every N_T >= 1 (8 Q^2 2^-256 = 1 at Q = 2^126.5); 48-byte programs would be needed")
q_rec32 = 0.5 * (256 - lg(64 * NE) - 3)
print(f"    record term with 32-byte commitments would reach 1 at 2^{q_rec32:.1f}; 40-byte: 2^{0.5 * (320 - lg(64 * NE) - 3):.1f}")

print("\n    Revision 1 formula, for comparison: ( sqrt(eps_G) + 4 (Q+1) sqrt(eps_S) )^2 without the chain-preimage term")
old = cross(lambda Q: ((2 * M_SHARE * Q * 2.0 ** -256 + 8 * (Q + 1) ** 2 * NE * 2.0 ** -320) ** 0.5
                       + 4 * (Q + 1) * (N_MAX * M_SHARE * 2.0 ** -256) ** 0.5) ** 2)
old_fix = cross(lambda Q: ((2 * M_SHARE * Q * 2.0 ** -256 + 8 * (Q + 1) ** 2 * (64 * NE * 2.0 ** -320
                            + M_SHARE * 2.0 ** -256)) ** 0.5 + 4 * (Q + 1) * (N_MAX * M_SHARE * 2.0 ** -256) ** 0.5) ** 2)
print(f"    reached 1 at 2^{old:.2f}; with the checker's two corrections and the AHU constant: 2^{old_fix:.2f}")

print("\n    Constant events (not scaling with Q)")
for nv in PROFILES:
    n = 8 * nv
    per = max(2 * L + Lam * L + 2 for Lam, L in L_OF.items())
    ecoll = Fraction((2 ** N_A_LOG * per) ** 2, 2 ** (n + 1))
    print(f"    n = {n}: E_salt <= N_A^3 2^-257 = 2^{3 * N_A_LOG - 257}; E_coll <= (N_A (2L + Lambda L + 2))^2 2^-(n+1) "
          f"= 2^{lg(ecoll):.1f} (N_A = 2^{N_A_LOG}, 2L + Lambda L + 2 <= {per})")

print("\n7. Excluded event: catch-up probability (gambler's ruin, idealised, ties counted for the attacker)")
print("    fork must replace at least M_T + 1 blocks of the release-time view; estimate (a / (1 - a))^(M_T + 1)")
print("    assumes the header rule of W2 (real difficulty); an eclipse with cheap headers would not be priced")
print("    " + "M_T".rjust(5) + "".join(f"   a = {a:<5}" for a in (0.10, 0.25, 0.30, 0.40, 0.45)))
for T, (M, V) in TIERS.items():
    row = "".join(f"   {((a / (1 - a)) ** (M + 1)):9.2e}" for a in (0.10, 0.25, 0.30, 0.40, 0.45))
    print(f"    {M:5d}{row}")

print("\n8. Liveness windows (blocks the spend has to be mined in, after the earliest release)")
for P, T in sorted(valid):
    M = TIERS[T][0]
    print(f"    P = {P:3d}, M_T = {M:3d}: window W = P - M_T = {P - M:3d} blocks; inclusion delay C <= {P - M} needed; "
          f"latency from the start of the record's epoch to the earliest spend = P + M_T = {P + M}")
print("    groups (one P by V7): W = P - max M_T over the members")

print("\nALL CONDITIONS HOLD" if not fails else f"\n{len(fails)} CONDITIONS FAIL")
