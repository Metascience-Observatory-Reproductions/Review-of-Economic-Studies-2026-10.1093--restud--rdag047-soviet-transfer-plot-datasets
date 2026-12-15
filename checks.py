"""Checks on plot_values.csv that need no random-number generator.

usage: python checks.py

1. Figure3.dta and FigureA2.dta: every interval is symmetric about its coefficient, every
   coefficient lies in [-0.015, 0.018] and every half-width in [0.0196, 0.0392], i.e. 1.96 x [0.01, 0.02].
2. Two outcomes of Figure3.dta (Figure 2 of the article) are identical, row for row, to two outcomes
   of FigureA2.dta (Figure A.2 of the appendix): profits = output quotas, product quality =
   independent output selling.
3. The robustness files: coefficient minus the baseline file's coefficient lies in a narrow band
   (the band the replay's runiform() call uses).
4. The published Fig. 2 and Fig. A.2 against Figure3.dta and FigureA2.dta, as measured by
   make_overlays.py (read from figure_comparison.csv).
"""
import csv
import sys
from collections import defaultdict

import numpy as np

rows = list(csv.DictReader(open("plot_values.csv")))
T = defaultdict(dict)
for r in rows:
    T[(r["file"], r["depvar"])][r["var"]] = tuple(float(r[k]) for k in ("coef", "ci_lower", "ci_upper"))
ok = True

# 1
for file in ("Figure3.dta", "FigureA2.dta"):
    c, lo, hi = np.array([v for (f, d), s in T.items() if f == file for k, v in s.items() if k[3:] != "m1"]).T
    asym = np.abs((hi - c) - (c - lo)).max()
    hw = (hi - lo) / 2
    good = asym < 1e-8 and c.min() >= -0.015 and c.max() <= 0.018 and hw.min() >= 0.0196 - 1e-8 and hw.max() <= 0.0392 + 1e-8
    ok &= bool(good)
    print(f"1. {file}: {len(c)} coefficients; largest asymmetry of an interval {asym:.1e}; coefficients "
          f"{c.min():.5f} to {c.max():.5f}; half-widths {hw.min():.5f} to {hw.max():.5f} -> {'ok' if good else 'FAILED'}")

# 2
for a, b in (("kpi_profits", "output_quota"), ("kpi_quality", "indep_output")):
    A, B = T[("Figure3.dta", a)], T[("FigureA2.dta", b)]
    keys = sorted(set(A) - {"kh_m1", "pc_m1"})
    same = sum(A[k] == B[k] for k in keys)
    ok &= same == len(keys)
    print(f"2. Figure3.dta {a} vs FigureA2.dta {b}: {same} of {len(keys)} rows identical in coef, ci_lower and ci_upper")
other = [(a, b) for a in sorted({d for f, d in T if f == "Figure3.dta"})
         for b in sorted({d for f, d in T if f == "FigureA2.dta"})
         if T[("Figure3.dta", a)]["kh_0"] == T[("FigureA2.dta", b)]["kh_0"]]
print(f"   pairs of outcomes across the two files that share their kh_0 row: {other}")

# 3
for file, base in (("FigureA5_pre1953_log_output.dta", "Figure4_DID_log_output.dta"),
                   ("FigureA6_pre1953_log_tfpq.dta", "Figure4_DID_log_tfpq.dta"),
                   ("FigureA5_indicators_log_output.dta", "Figure4_DID_log_output.dta"),
                   ("FigureA6_indicators_log_tfpq.dta", "Figure4_DID_log_tfpq.dta"),
                   ("FigureC2_log_output.dta", "Figure4_DID_log_output.dta")):
    for g in ("pc", "kh"):
        d = np.array([T[(file, "")][k][0] - T[(base, "")][k][0] for k in T[(file, "")] if k[:2] == g and k != g + "_m1"])
        print(f"3. {file} {g} minus {base}: {len(d)} coefficients, difference {d.min():+.5f} to {d.max():+.5f}")

# 4
for r in csv.DictReader(open("figure_comparison.csv")):
    print(f"4. {r['figure']} panel {r['panel']} ({r['title']}, {r['file']} {r['depvar']}): {r['coef_within_tol']} of "
          f"{r['coefficients']} markers and {r['ci_ends_within_tol']} of {r['ci_ends']} interval ends within "
          f"{r['tolerance']} of the file")

print("all checks passed" if ok else "a check FAILED")
sys.exit(0 if ok else 1)
