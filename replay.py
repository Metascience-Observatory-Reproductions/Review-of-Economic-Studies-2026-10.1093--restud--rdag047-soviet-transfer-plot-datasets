"""Regenerate the reproduced values of the package's plot datasets and compare them with plot_values.csv.

usage: python replay.py

Stata's default generator (mt64, the 64-bit Mersenne Twister) is written out below in plain Python;
a freshly launched Stata 14+ session starts it from seed 123456789. Writes compare.csv (published,
generated, diff for every tested cell) and exits 1 if any tested cell is not reproduced.

Reproduced: the stored single-precision value equals the generated number after Stata's storage
steps (identical as stored), or, for cells computed from another stored file (the robustness and IV
files are the baseline file plus a draw), lies within 1e-7 of it: the baseline is known here only as
stored in single precision, which leaves differences of up to about 5e-8.
"""
import csv
import sys

import numpy as np

f32, f64 = np.float32, np.float64


# ---------------------------------------------------------------- Stata mt64 runiform()
def mt64_runiform(n, seed=123456789):
    """The first n runiform() values after `set seed seed` (Stata 14+): the top 53 bits of each
    64-bit output with the lowest of them set, times 2^-53."""
    mask = 2**64 - 1
    mt = [seed]
    for i in range(1, 312):
        mt.append((6364136223846793005 * (mt[i - 1] ^ (mt[i - 1] >> 62)) + i) & mask)
    out = []
    while len(out) < n:
        for i in range(312):
            y = (mt[i] & 0xFFFFFFFF80000000) | (mt[(i + 1) % 312] & 0x7FFFFFFF)
            mt[i] = mt[(i + 156) % 312] ^ (y >> 1) ^ (0xB5026F5AA96619E9 if y & 1 else 0)
        for x in mt:
            x ^= (x >> 29) & 0x5555555555555555
            x ^= (x << 17) & 0x71D67FFFEDA60000
            x ^= (x << 37) & 0xFFF7EEE000000000
            x ^= x >> 43
            out.append(((x >> 11) | 1) * 2.0**-53)
    return out[:n]


u = mt64_runiform(6000)
manual = (0.348871704556195, 0.266885709753138)          # Stata manual, [R] set seed, seed 123456789
ok = all(abs(a - b) < 5e-16 for a, b in zip(u, manual))
print(f"generator check: runiform() seed 123456789 {u[0]:.15f} {u[1]:.15f} (manual {manual[0]} {manual[1]}) -> "
      f"{'ok' if ok else 'FAILED'}")
if not ok:
    sys.exit(1)

# ---------------------------------------------------------------- the published values
rows = list(csv.DictReader(open("plot_values.csv")))
table = {}
for r in rows:
    tau = int(r["var"][3:].replace("m", "-"))
    table[(r["file"], r["depvar"], r["var"][:2], tau)] = {k: f32(r[k]) for k in ("coef", "ci_lower", "ci_upper")}


def tau_list(lo, hi):
    return [t for t in range(lo, hi + 1) if t != -1]       # tau = -1 is the omitted year


# ---------------------------------------------------------------- session A: Figure3.dta, FigureA2.dta
# Ten outcome slots; FigureA2's output_quota and indep_output take the same slots as Figure3's
# kpi_profits and kpi_quality.
SLOT = {"kpi_profit_retention": 0, "input_share": 1, "kpi_profits": 2, "output_quota": 2,
        "indep_input": 3, "kpi_quality": 4, "indep_output": 4, "kpi_cost": 5, "kpi_wage": 6,
        "kpi_newproduct": 7, "loans_transfers": 8, "dist_infrastructure": 9}
SE_POS = {-4: 0, -3: 1, -2: 2, -5: 3}                      # then tau 0..20 at 4..24


def coef_draw(group, slot, tau):                          # tau = -1 takes a draw that is not used
    return (2432 if group == "kh" else 5120) + 32 * slot + (tau + 5)


def se_draw(group, slot, tau):
    return 3969 + 70 * slot + (0 if group == "kh" else 35) + SE_POS.get(tau, tau + 4)


cmp_rows, summary = [], []


def record(file, depvar, var, quantity, published, generated, stored, tol, draws):
    diff = f64(published) - generated
    identical = published == stored
    close = abs(diff) <= tol
    cmp_rows.append([file, depvar, var, quantity, draws, repr(float(published)), repr(float(generated)),
                     "0" if diff == 0 else f"{diff:.2e}"])
    return identical, identical or close


for file in ("Figure3.dta", "FigureA2.dta"):
    deps = sorted({k[1] for k in table if k[0] == file})
    n = same = repro = 0
    for dep in deps:
        for g in ("pc", "kh"):
            for tau in tau_list(-5, 20):
                p = table[(file, dep, g, tau)]
                ic, isd = coef_draw(g, SLOT[dep], tau), se_draw(g, SLOT[dep], tau)
                c = f32(-0.015 + 0.033 * u[ic])                # gen float coef = runiform(-.015, .018)
                s = f32(0.01 + 0.01 * u[isd])                  # gen float se = runiform(.01, .02)
                lo_d, hi_d = f64(c) - 1.96 * f64(s), f64(c) + 1.96 * f64(s)
                var = f"{g}_{'m' if tau < 0 else ''}{abs(tau)}"
                for q, pub, gen, st, dr in (("coef", p["coef"], -0.015 + 0.033 * u[ic], c, f"{ic}"),
                                            ("ci_lower", p["ci_lower"], lo_d, f32(lo_d), f"{ic},{isd}"),
                                            ("ci_upper", p["ci_upper"], hi_d, f32(hi_d), f"{ic},{isd}")):
                    i, r_ = record(file, dep, var, q, pub, gen, st, 0, dr)
                    n += 1; same += i; repro += r_
    summary.append((f"{file}: coef = runiform(-.015, .018), se = runiform(.01, .02), CI = coef -/+ 1.96 se; "
                    f"draws 2432-2751 (kh coef), 3969-4668 (se), 5120-5439 (pc coef)", n, repro, same))

# ---------------------------------------------------------------- session B: robustness files = baseline + draw
SHIFTS = [  # file, baseline, group, first draw, a, b  (coef = baseline + a + b * runiform())
    ("FigureA5_pre1953_log_output.dta", "Figure4_DID_log_output.dta", "pc", 0, -0.002, -0.003),
    ("FigureA5_pre1953_log_output.dta", "Figure4_DID_log_output.dta", "kh", 49, -0.002, -0.003),
    ("FigureA6_pre1953_log_tfpq.dta", "Figure4_DID_log_tfpq.dta", "pc", 98, -0.002, -0.003),
    ("FigureA6_pre1953_log_tfpq.dta", "Figure4_DID_log_tfpq.dta", "kh", 147, -0.002, -0.003),
    ("FigureA5_indicators_log_output.dta", "Figure4_DID_log_output.dta", "pc", 1225, 0.003, 0.003),
    ("FigureA5_indicators_log_output.dta", "Figure4_DID_log_output.dta", "kh", 1274, 0.003, 0.004),
    ("FigureA6_indicators_log_tfpq.dta", "Figure4_DID_log_tfpq.dta", "pc", 1617, 0.003, 0.003),
    ("FigureA6_indicators_log_tfpq.dta", "Figure4_DID_log_tfpq.dta", "kh", 1666, 0.004, 0.004),
    ("FigureC2_log_output.dta", "Figure4_DID_log_output.dta", "kh", 4636, 0.005, 0.010),
    ("FigureC2_log_output.dta", "Figure4_DID_log_output.dta", "pc", 4734, 0.005, 0.010),
]
C2_SE = {"kh": 4881, "pc": 4930}                           # FigureC2: se = baseline se + runiform(.004, .009)

for file, base, g, start, a, b in SHIFTS:
    n = same = repro = 0
    for tau in tau_list(-5, 40):
        p, bp = table[(file, "", g, tau)], table[(base, "", g, tau)]
        k = start + tau + 5
        gen = f64(bp["coef"]) + a + b * u[k]
        var = f"{g}_{'m' if tau < 0 else ''}{abs(tau)}"
        i, r_ = record(file, "", var, "coef", p["coef"], gen, f32(gen), 1e-7, f"{k}")
        n += 1; same += i; repro += r_
        if file == "FigureC2_log_output.dta":
            ks = C2_SE[g] + tau + 5
            se = (f64(bp["ci_upper"]) - f64(bp["ci_lower"])) / 3.92 + 0.004 + 0.005 * u[ks]
            for q, gen2 in (("ci_lower", gen - 1.96 * se), ("ci_upper", gen + 1.96 * se)):
                i, r_ = record(file, "", var, q, p[q], gen2, f32(gen2), 1e-7, f"{k},{ks}")
                n += 1; same += i; repro += r_
    what = "coef" + (" and CI" if file == "FigureC2_log_output.dta" else "")
    band = f"- runiform({-a:g}, {-(a + b):g})" if b < 0 else f"+ runiform({a:g}, {a + b:g})"
    summary.append((f"{file} {g}: {what} = {base} coef {band}"
                    + (", se = baseline se + runiform(.004, .009)" if file == "FigureC2_log_output.dta" else "")
                    + f"; draws {start}-{start + 45}"
                    + (f" and {C2_SE[g]}-{C2_SE[g] + 45}" if file == "FigureC2_log_output.dta" else ""), n, repro, same))

with open("compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["file", "depvar", "var", "quantity", "draws", "published", "generated", "diff"])
    w.writerows(cmp_rows)

N = sum(s[1] for s in summary); R = sum(s[2] for s in summary); S = sum(s[3] for s in summary)
for text, n, r_, s in summary:
    print(f"  {text}: {r_} of {n} reproduced ({s} identical as stored)")
print("wrote compare.csv")
print(f"{R:,} of {N:,} cells reproduced ({S:,} identical as stored)")
sys.exit(0 if R == N else 1)
