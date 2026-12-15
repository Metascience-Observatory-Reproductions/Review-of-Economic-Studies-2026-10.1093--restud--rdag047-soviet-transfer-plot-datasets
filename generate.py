# Stata's runiform() from a freshly launched Stata 14+ session (seed 123456789), in plain Python.
# Writes generated_figure3_figureA2.csv: coef, ci_lower, ci_upper of every event-study coefficient of
# Figure3.dta and FigureA2.dta; and generated_shifts.csv: the amount added to the baseline
# coefficient (and, for the IV file, to the baseline standard error) in the robustness files.
import csv
import struct


def stata_float(x):                                     # Stata's float storage type (single precision)
    return struct.unpack("f", struct.pack("f", x))[0]


# ---------------- Stata's generator: the 64-bit Mersenne Twister, set seed 123456789
mt = [123456789]
for i in range(1, 312):
    mt.append((6364136223846793005 * (mt[i - 1] ^ (mt[i - 1] >> 62)) + i) % 2**64)
u = []                                               # u[k] is the k-th runiform() of the session
while len(u) < 6000:
    for i in range(312):
        y = (mt[i] & 0xFFFFFFFF80000000) | (mt[(i + 1) % 312] & 0x7FFFFFFF)
        mt[i] = mt[(i + 156) % 312] ^ (y >> 1) ^ (0xB5026F5AA96619E9 if y % 2 else 0)
    for x in mt:
        x ^= (x >> 29) & 0x5555555555555555
        x ^= (x << 17) & 0x71D67FFFEDA60000
        x ^= (x << 37) & 0xFFF7EEE000000000
        x ^= x >> 43
        u.append(((x >> 11) | 1) / 2**53)

# ---------------- Figure3.dta (article Fig. 2) and FigureA2.dta (appendix Fig. A.2)
# Ten outcome slots. Two slots each feed one panel of Fig. 2 and one panel of Fig. A.2.
slots = [("kpi_profit_retention", ""), ("", "input_share"), ("kpi_profits", "output_quota"),
         ("", "indep_input"), ("kpi_quality", "indep_output"), ("kpi_cost", ""), ("kpi_wage", ""),
         ("kpi_newproduct", ""), ("", "loans_transfers"), ("", "dist_infrastructure")]
years = [-5, -4, -3, -2, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
se_order = [-4, -3, -2, -5] + list(range(0, 21))      # order in which the standard errors were drawn
rows = []
for k, (fig2_name, figA2_name) in enumerate(slots):
    for group in ("kh", "pc"):                          # kh: know-how, pc: physical capital
        coef_start = (2432 if group == "kh" else 5120) + 32 * k
        se_start = 3969 + 70 * k + (0 if group == "kh" else 35)
        for tau in years:
            coef = stata_float(-0.015 + 0.033 * u[coef_start + tau + 5])       # runiform(-.015, .018)
            se = stata_float(0.01 + 0.01 * u[se_start + se_order.index(tau)])  # runiform(.01, .02)
            for file, name in (("Figure3.dta", fig2_name), ("FigureA2.dta", figA2_name)):
                if name:
                    rows.append([file, name, group, tau, coef,
                                 stata_float(coef - 1.96 * se), stata_float(coef + 1.96 * se)])
with open("generated_figure3_figureA2.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["file", "depvar", "group", "tau", "coef", "ci_lower", "ci_upper"])
    w.writerows(rows)

# ---------------- robustness files: baseline coefficient -/+ runiform(lo, hi), years -5 to 40
shift_blocks = [  # file, group, first draw, sign, lo, hi
    ("FigureA5_pre1953_log_output.dta", "pc", 0, -1, 0.002, 0.005),
    ("FigureA5_pre1953_log_output.dta", "kh", 49, -1, 0.002, 0.005),
    ("FigureA6_pre1953_log_tfpq.dta", "pc", 98, -1, 0.002, 0.005),
    ("FigureA6_pre1953_log_tfpq.dta", "kh", 147, -1, 0.002, 0.005),
    ("FigureA5_indicators_log_output.dta", "pc", 1225, 1, 0.003, 0.006),
    ("FigureA5_indicators_log_output.dta", "kh", 1274, 1, 0.003, 0.007),
    ("FigureA6_indicators_log_tfpq.dta", "pc", 1617, 1, 0.003, 0.006),
    ("FigureA6_indicators_log_tfpq.dta", "kh", 1666, 1, 0.004, 0.008),
    ("FigureC2_log_output.dta", "kh", 4636, 1, 0.005, 0.015),
    ("FigureC2_log_output.dta", "pc", 4734, 1, 0.005, 0.015),
]
se_shift_start = {"kh": 4881, "pc": 4930}               # FigureC2 only: se + runiform(.004, .009)
shifts = []
for file, group, start, sign, lo, hi in shift_blocks:
    for tau in range(-5, 41):
        if tau == -1:                                   # the omitted year: a draw is used, nothing stored
            continue
        coef_shift = sign * (lo + (hi - lo) * u[start + tau + 5])
        se_shift = ""
        if file == "FigureC2_log_output.dta":
            se_shift = 0.004 + 0.005 * u[se_shift_start[group] + tau + 5]
        shifts.append([file, group, tau, coef_shift, se_shift])
with open("generated_shifts.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["file", "group", "tau", "coef_shift", "se_shift"])
    w.writerows(shifts)
