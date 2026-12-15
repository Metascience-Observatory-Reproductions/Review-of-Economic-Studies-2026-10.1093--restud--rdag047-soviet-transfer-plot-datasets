# Reproducing data in "Technology Transfer and Early Industrial Development: Evidence from the Sino-Soviet Alliance" with a random number generator

**Summary**

- In the paper's replication package, the plot datasets of the article's Figure 2 (key performance
  indicators and profit retention, six panels) and the appendix's Figure A.2 (independent
  decision-making and government support, six panels) reproduce from Stata's default generator in
  a freshly launched session (seed 123456789): every coefficient is `runiform(-.015, .018)` and
  every 95% interval is the coefficient ± 1.96 × `runiform(.01, .02)`. **1,800 of 1,800 cells**
  (600 coefficients, 1,200 interval ends) are identical to the stored values.
- Five robustness and IV datasets (appendix Figures A.5, A.6 and C.2) equal the baseline event-study
  coefficients plus or minus a `runiform()` draw from the same stream: **630 of 630 cells** within
  1 × 10⁻⁷.
- The published Figure 2 and Figure A.2 show these values: in each of the 12 panels, 48–49 of 50
  markers and 97–98 of 100 interval ends lie within 0.002 of the file (read off the raster image).
- The article presents the panels as estimates from plant-level data of the Steel Association
  Reports. The package's readme describes a synthetic replication calibrated to the confidential
  results; no do-file in the package calls `runiform()`.
- Fig. 2 panel A (Profits) and Fig. A.2 panel B (Output Quotas) are the same 50 coefficients and
  intervals, as are Fig. 2 panel B (Product Quality) and Fig. A.2 panel D (Share Independent Output
  Selling).

**Paper.** Giorcelli M., Li B. "Technology Transfer and Early Industrial Development: Evidence from
the Sino-Soviet Alliance." *Review of Economic Studies* 2026 (advance access 21 May 2026).
[doi:10.1093/restud/rdag047](https://doi.org/10.1093/restud/rdag047) · Replication package:
[doi:10.5281/zenodo.19175275](https://doi.org/10.5281/zenodo.19175275). Not in Europe PMC.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the replication package from Zenodo,
   [doi:10.5281/zenodo.19175275](https://doi.org/10.5281/zenodo.19175275) (CC BY 4.0), and unzip it.
   The values are the columns `coef`, `ci_lower` and `ci_upper` of these files in
   `original_replication/Intermediate Output/Datasets/`: `Figure3.dta` (300 rows, the six panels of
   the article's Figure 2, column `depvar` naming the panel), `FigureA2.dta` (312 rows, the six
   panels of appendix Figure A.2), `FigureA5_pre1953_log_output.dta`,
   `FigureA5_indicators_log_output.dta`, `FigureA6_pre1953_log_tfpq.dta`,
   `FigureA6_indicators_log_tfpq.dta`, `FigureC2_log_output.dta` (90–91 rows each), and their
   baselines `Figure4_DID_log_output.dta` and `Figure4_DID_log_tfpq.dta`. Row names are in `var`:
   `kh_m5` is know-how, 5 years before the transfer; `pc_20` is physical capital, 20 years after.
   `plot_values.csv` in this repository is a copy of all 1,245 rows of those nine files, written by
   `make_data.py`; each value is the shortest decimal that reads back as the stored float.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Review-of-Economic-Studies-2026-10.1093--restud--rdag047-soviet-transfer-plot-datasets.git
   cd Review-of-Economic-Studies-2026-10.1093--restud--rdag047-soviet-transfer-plot-datasets
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay needs only NumPy. It uses no Stata: `replay.py` contains Stata's generator, the 64-bit
   Mersenne Twister (MT19937-64), in plain Python, and first checks it against the two values the
   Stata manual prints for seed 123456789 ([R] set seed).
4. **Run the replay.**
   ```
   python replay.py
   ```
   ```
   generator check: runiform() seed 123456789 0.348871704556195 0.266885709753138 (manual 0.348871704556195 0.266885709753138) -> ok
     Figure3.dta: coef = runiform(-.015, .018), se = runiform(.01, .02), CI = coef -/+ 1.96 se; draws 2432-2751 (kh coef), 3969-4668 (se), 5120-5439 (pc coef): 900 of 900 reproduced (900 identical as stored)
     FigureA2.dta: coef = runiform(-.015, .018), se = runiform(.01, .02), CI = coef -/+ 1.96 se; draws 2432-2751 (kh coef), 3969-4668 (se), 5120-5439 (pc coef): 900 of 900 reproduced (900 identical as stored)
     FigureA5_pre1953_log_output.dta pc: coef = Figure4_DID_log_output.dta coef - runiform(0.002, 0.005); draws 0-45: 45 of 45 reproduced (45 identical as stored)
     FigureA5_pre1953_log_output.dta kh: coef = Figure4_DID_log_output.dta coef - runiform(0.002, 0.005); draws 49-94: 45 of 45 reproduced (45 identical as stored)
     FigureA6_pre1953_log_tfpq.dta pc: coef = Figure4_DID_log_tfpq.dta coef - runiform(0.002, 0.005); draws 98-143: 45 of 45 reproduced (45 identical as stored)
     FigureA6_pre1953_log_tfpq.dta kh: coef = Figure4_DID_log_tfpq.dta coef - runiform(0.002, 0.005); draws 147-192: 45 of 45 reproduced (33 identical as stored)
     FigureA5_indicators_log_output.dta pc: coef = Figure4_DID_log_output.dta coef + runiform(0.003, 0.006); draws 1225-1270: 45 of 45 reproduced (45 identical as stored)
     FigureA5_indicators_log_output.dta kh: coef = Figure4_DID_log_output.dta coef + runiform(0.003, 0.007); draws 1274-1319: 45 of 45 reproduced (45 identical as stored)
     FigureA6_indicators_log_tfpq.dta pc: coef = Figure4_DID_log_tfpq.dta coef + runiform(0.003, 0.006); draws 1617-1662: 45 of 45 reproduced (45 identical as stored)
     FigureA6_indicators_log_tfpq.dta kh: coef = Figure4_DID_log_tfpq.dta coef + runiform(0.004, 0.008); draws 1666-1711: 45 of 45 reproduced (33 identical as stored)
     FigureC2_log_output.dta kh: coef and CI = Figure4_DID_log_output.dta coef + runiform(0.005, 0.015), se = baseline se + runiform(.004, .009); draws 4636-4681 and 4881-4926: 135 of 135 reproduced (96 identical as stored)
     FigureC2_log_output.dta pc: coef and CI = Figure4_DID_log_output.dta coef + runiform(0.005, 0.015), se = baseline se + runiform(.004, .009); draws 4734-4779 and 4930-4975: 135 of 135 reproduced (99 identical as stored)
   wrote compare.csv
   2,430 of 2,430 cells reproduced (2,331 identical as stored)
   ```
   Success is the last line, `2,430 of 2,430 cells reproduced`, and exit status 0. It writes
   `compare.csv`: published, generated and diff for every cell, with the draws used.
5. **Check it by hand, without this repository's code.** Paste into Python (NumPy only for the
   float conversion). It regenerates the know-how coefficients and intervals of Fig. 2 panel A
   (Profits) for years −5 to −2:
   ```python
   import numpy as np
   M, mt = 2**64 - 1, [123456789]                      # Stata 14+ at launch: mt64, seed 123456789
   for i in range(1, 312):
       mt.append((6364136223846793005 * (mt[-1] ^ (mt[-1] >> 62)) + i) & M)
   def runiform():
       while True:
           for i in range(312):
               y = (mt[i] & 0xFFFFFFFF80000000) | (mt[(i + 1) % 312] & 0x7FFFFFFF)
               mt[i] = mt[(i + 156) % 312] ^ (y >> 1) ^ (0xB5026F5AA96619E9 if y & 1 else 0)
           for x in mt:
               x ^= (x >> 29) & 0x5555555555555555; x ^= (x << 17) & 0x71D67FFFEDA60000
               x ^= (x << 37) & 0xFFF7EEE000000000; x ^= x >> 43
               yield ((x >> 11) | 1) * 2.0**-53
   g = runiform(); u = [next(g) for _ in range(5000)]
   for tau, j in [(-5, 3), (-4, 0), (-3, 1), (-2, 2)]:          # Fig. 2 panel A, know-how
       coef = np.float32(-0.015 + 0.033 * u[2496 + tau + 5])     # draws 2496-2499
       se = np.float32(0.01 + 0.01 * u[4109 + j])                # draws 4109-4112
       print(tau, f"coef {coef:.6f}  CI {np.float32(coef - 1.96 * np.float64(se)):.6f} to {np.float32(coef + 1.96 * np.float64(se)):.6f}")
   ```
   ```
   -5 coef 0.016992  CI -0.007409 to 0.041394
   -4 coef 0.002831  CI -0.033231 to 0.038893
   -3 coef 0.010197  CI -0.017918 to 0.038313
   -2 coef -0.008553  CI -0.028398 to 0.011292
   ```

   | `Figure3.dta`, `depvar` `kpi_profits` | `coef` | `ci_lower` | `ci_upper` |
   |---|---|---|---|
   | `kh_m5` | 0.016992357 | −0.0074088005 | 0.041393515 |
   | `kh_m4` | 0.0028309324 | −0.033231128 | 0.03889299 |
   | `kh_m3` | 0.010197244 | −0.01791823 | 0.038312715 |
   | `kh_m2` | −0.008552852 | −0.028398039 | 0.011292334 |

6. **Stata.** `replay.do` regenerates `Figure3.dta` and `FigureA2.dta` in Stata 14 or later and
   counts identical rows: in a fresh session, `do replay.do "<package>/original_replication/Intermediate Output/Datasets"`.
   **It was written without access to Stata and has not been run.**

## Dataset

The package's `readme.pdf` (22 April 2026) describes the `Manuscript/` folder as holding "original
do-files and intermediate output for reference and manuscript replication", and
`Manuscript/Intermediate Output/` as "Pre-processed plot datasets (Datasets/), figure do-files
(Dofiles/), and figure output (Results/)".
`Intermediate Output/Dofiles/Figure3_graphs.do` and `FigureA2_graphs.do` draw the published panels
from `Figure3.dta` and `FigureA2.dta`. The original do-files `Figure3.do` and `FigureA2.do` estimate
the coefficients with `bootstrap, reps(1000) seed(18): reghdfe` and save them with `regsave`.

What the paper says the values are (Figure 2, notes): "Data are provided at the plant level from
the Steel Association Reports from 1949 to 2000." and "Standard errors are block-bootstrapped at
the industrial cluster level with 1,000 replications." Figure A.2's notes say the same. Section 4.1
uses them: "Regressing a dummy for pursuing each of these five indicators on the Physical Capital
and Know-How regressors interacted with year dummies does not indicate systematic differences
between plants that received or did not receive transfers (Figure 2, Panels A–E)."

The data availability statement: "The data and code underlying this article are available on
Zenodo at https://doi.org/10.5281/zenodo.19175275". The readme says the package also holds a
synthetic replication, "Calibrated to reproduce the regression coefficients, significance
patterns, and sample structure of the original confidential data", and that the synthetic do-files
produce "the intermediate plot datasets in Manuscript/Intermediate Output/Datasets/". No do-file in
the package calls `runiform()` or `rnormal()`; the Python scripts that build the synthetic data use
NumPy (seed 18).

## Finding

In Stata the recipe is (a reconstruction; the package has no such code):

```stata
gen float coef = runiform(-.015, .018)
gen float se   = runiform(.01, .02)
gen float ci_lower = coef - 1.96 * se
gen float ci_upper = coef + 1.96 * se
```

`generate.do` (below, without its header) gives every value's stream position; it needs no data file. **Written without Stata; not run.** `generate.py` is the tested equivalent.

```stata
clear
set seed 123456789                           // the seed Stata has at launch
set obs 6000
generate double u = runiform()
generate long draw = _n - 1                  // draws numbered from 0
tempfile stream
save `stream'

* ---- Figure3.dta and FigureA2.dta: 10 outcome slots x 2 groups x years -5 to 20
* slot 0 kpi_profit_retention   1 input_share      2 kpi_profits = output_quota   3 indep_input
*      4 kpi_quality = indep_output   5 kpi_cost   6 kpi_wage   7 kpi_newproduct
*      8 loans_transfers        9 dist_infrastructure
clear
set obs 520
generate byte slot = floor((_n - 1) / 52)
generate byte kh   = mod(floor((_n - 1) / 26), 2) == 0
generate int  tau  = mod(_n - 1, 26) - 5
generate long draw = cond(kh, 2432, 5120) + 32 * slot + tau + 5
merge m:1 draw using `stream', keep(match) nogenerate
generate float coef = -.015 + .033 * u                          // runiform(-.015, .018)
drop u draw
* standard errors: 35 draws per group, in year order -4, -3, -2, -5, 0, 1, ..., 20
generate long draw = 3969 + 70 * slot + cond(kh, 0, 35) + cond(tau == -5, 3, tau + 4)
merge m:1 draw using `stream', keep(match) nogenerate
generate float se = .01 + .01 * u                               // runiform(.01, .02)
generate float ci_lower = coef - 1.96 * se
generate float ci_upper = coef + 1.96 * se
drop if tau == -1    // omitted year
drop u draw

* ---- robustness and IV files: baseline coefficient + sgn * runiform(lo, hi), years -5 to 40
clear
input str36 file str2 grp long start int sgn double(lo hi)
"FigureA5_pre1953_log_output.dta"    "pc"    0 -1 .002 .005
"FigureA5_pre1953_log_output.dta"    "kh"   49 -1 .002 .005
"FigureA6_pre1953_log_tfpq.dta"      "pc"   98 -1 .002 .005
"FigureA6_pre1953_log_tfpq.dta"      "kh"  147 -1 .002 .005
"FigureA5_indicators_log_output.dta" "pc" 1225  1 .003 .006
"FigureA5_indicators_log_output.dta" "kh" 1274  1 .003 .007
"FigureA6_indicators_log_tfpq.dta"   "pc" 1617  1 .003 .006
"FigureA6_indicators_log_tfpq.dta"   "kh" 1666  1 .004 .008
"FigureC2_log_output.dta"            "kh" 4636  1 .005 .015
"FigureC2_log_output.dta"            "pc" 4734  1 .005 .015
end
expand 46
bysort file grp: generate int tau = _n - 6
generate long draw = start + tau + 5
merge m:1 draw using `stream', keep(match) nogenerate
generate double coef_shift = sgn * (lo + (hi - lo) * u)
drop u draw
* FigureC2 only: se = baseline se + runiform(.004, .009)
generate long draw = cond(grp == "kh", 4881, 4930) + tau + 5 if file == "FigureC2_log_output.dta"
merge m:1 draw using `stream', keep(master match) nogenerate
generate double se_shift = .004 + .005 * u if file == "FigureC2_log_output.dta"
drop if tau == -1
drop u draw start sgn lo hi
```

The same random numbers in plain Python (`generate.py`, the complete program; standard library
only). It writes the coefficients and intervals of both files and the shifts of the robustness files:

```python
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
```

- **Ranges.** Coefficients are uniform on [−0.015, 0.018]; standard errors on [0.01, 0.02], so
  every interval is symmetric with half-width 0.0196 to 0.0392. Robustness shifts: −0.005 to
  −0.002 (pre-1953 agreements excluded), +0.003 to +0.008 (same indicators), +0.005 to +0.015 (IV).
- **Stream positions.** All blocks are draws of one launch-seed stream, numbered from 0. Coefficient
  blocks take 32 draws per outcome (26 used); standard-error blocks 35 per group (25 used). The
  robustness blocks take 46 draws (years −5 to 40) spaced 49 apart.
- **Derived values.** The interval is formed from the coefficient and standard error after each is
  stored as a float. The robustness shifts are added to the baseline coefficient as stored.
- The paper does not say that any of these values were simulated.

Run and check it as in *How to reproduce*.

## Published vs generated values

From `compare.csv` (generated values unrounded, here to 9 decimals):

<table>
<tr><th rowspan="2">file</th><th rowspan="2"><code>depvar</code></th><th rowspan="2"><code>var</code></th><th colspan="2"><code>coef</code></th><th colspan="2"><code>ci_lower</code></th><th colspan="2"><code>ci_upper</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Figure3</td><td>kpi_profits</td><td>kh_m5</td><td>0.016992357</td><td>0.016992357</td><td>-0.007408801</td><td>-0.007408801</td><td>0.041393515</td><td>0.041393514</td></tr>
<tr><td>Figure3</td><td>kpi_profits</td><td>kh_20</td><td>0.008681979</td><td>0.008681979</td><td>-0.025638822</td><td>-0.025638823</td><td>0.043002781</td><td>0.043002781</td></tr>
<tr><td>Figure3</td><td>kpi_profits</td><td>pc_m5</td><td>-0.000729619</td><td>-0.000729619</td><td>-0.022195965</td><td>-0.022195965</td><td>0.020736728</td><td>0.020736727</td></tr>
<tr><td>Figure3</td><td>kpi_profit_retention</td><td>pc_20</td><td>0.016484967</td><td>0.016484967</td><td>-0.005608820</td><td>-0.005608820</td><td>0.038578752</td><td>0.038578753</td></tr>
<tr><td>FigureA2</td><td>output_quota</td><td>kh_m5</td><td>0.016992357</td><td>0.016992357</td><td>-0.007408801</td><td>-0.007408801</td><td>0.041393515</td><td>0.041393514</td></tr>
<tr><td>FigureA2</td><td>dist_infrastructure</td><td>pc_20</td><td>0.003326935</td><td>0.003326935</td><td>-0.017018590</td><td>-0.017018591</td><td>0.023672462</td><td>0.023672461</td></tr>
<tr><td>FigureC2_log_output</td><td>(none)</td><td>kh_0</td><td>0.030439770</td><td>0.030439771</td><td>-0.017898198</td><td>-0.017898198</td><td>0.078777738</td><td>0.078777739</td></tr>
<tr><td>FigureC2_log_output</td><td>(none)</td><td>pc_40</td><td>0.019122897</td><td>0.019122897</td><td>-0.073650248</td><td>-0.073650245</td><td>0.111896038</td><td>0.111896039</td></tr>
</table>

Robustness coefficients (`compare.csv`, draw used, published − generated):

| file | `var` | draw | published | generated | diff |
|---|---|---|---|---|---|
| `FigureA5_pre1953_log_output` | `pc_m5` | 0 | −0.006171405 | −0.006171405 | −1.68e-10 |
| `FigureA5_pre1953_log_output` | `kh_40` | 94 | 0.394596606 | 0.394596619 | −1.30e-08 |
| `FigureA6_pre1953_log_tfpq` | `kh_0` | 152 | 0.008177927 | 0.008177880 | 4.66e-08 |
| `FigureA5_indicators_log_output` | `pc_m5` | 1225 | 0.001573237 | 0.001573237 | 4.30e-11 |
| `FigureA6_indicators_log_tfpq` | `kh_40` | 1711 | 0.385246724 | 0.385246722 | 2.36e-09 |

A float holds about 7 significant digits. `compare.csv` has all 2,430 cells.

## Figure 2 and Figure A.2 compared with the plot datasets

`make_overlays.py` extracts the 12 panel images from the article and appendix PDFs, calibrates each
axis on two labelled ticks (y: .2 and −.1; x: −5 and 20) and, at each of the file's 50 coefficients
per panel (know-how at year τ, physical capital at τ + 0.2, as in `Figure3_graphs.do`), reads the
whisker's caps and marker of the matching colour. One pixel is about 0.0007 (Fig. 2) and 0.00025
(Fig. A.2) on the y axis; the tolerance is 0.002.

| panel | file, `depvar` | markers within 0.002 | interval ends within 0.002 |
|---|---|---|---|
| Fig. 2 A Profits | `Figure3` `kpi_profits` | 49 of 50 | 98 of 100 |
| Fig. 2 B Product Quality | `Figure3` `kpi_quality` | 49 of 50 | 98 of 100 |
| Fig. 2 C Cost Reduction | `Figure3` `kpi_cost` | 49 of 50 | 98 of 100 |
| Fig. 2 D Total Wage Bill | `Figure3` `kpi_wage` | 49 of 50 | 97 of 100 |
| Fig. 2 E New Products | `Figure3` `kpi_newproduct` | 49 of 50 | 97 of 100 |
| Fig. 2 F Share Profit Retention | `Figure3` `kpi_profit_retention` | 48 of 50 | 97 of 100 |
| Fig. A.2 A Input Share | `FigureA2` `input_share` | 49 of 50 | 98 of 100 |
| Fig. A.2 B Output Quotas | `FigureA2` `output_quota` | 49 of 50 | 98 of 100 |
| Fig. A.2 C Share Independent Inputs Purchase | `FigureA2` `indep_input` | 49 of 50 | 98 of 100 |
| Fig. A.2 D Share Independent Output Selling | `FigureA2` `indep_output` | 49 of 50 | 98 of 100 |
| Fig. A.2 E Loans and Transfers | `FigureA2` `loans_transfers` | 49 of 50 | 98 of 100 |
| Fig. A.2 F Distance Roads/Railroads | `FigureA2` `dist_infrastructure` | 49 of 50 | 98 of 100 |

- Every panel plots the file's values. In all 12 panels the know-how marker at τ = 0, and in most
  one or both of its interval ends, cannot be read: the published figures draw the physical-capital
  whisker at year 0 rather than 0.2 (as `Figure3_graphs.do` would), on top of it. The other misses
  (Fig. 2 D, E, F: know-how at τ = −2, 1 or 19) are whiskers that overlap the other group's; on the
  overlays they sit on the published marks.
- Fig. 2 A and Fig. A.2 B, and Fig. 2 B and Fig. A.2 D, plot identical values.

## Figures A.5 and A.6 compared with the robustness datasets

`compare_a5_a6.py` measures the centre of the 45 dark-blue robustness markers in each of eight
appendix panels, using the panel's own axis. One pixel is about 0.0005; the tolerance is 0.001; the
file's shifts from the baseline are 0.002 to 0.008 in size.

| figure, image on the page | legend | group | file | markers within 0.001 of the file | largest difference | within 0.001 of the baseline |
|---|---|---|---|---|---|---|
| Fig. A.5, image 1 | Excluding Pre-1953 Agreements | physical capital | `FigureA5_pre1953_log_output` | 45 of 45 | 0.00029 | 0 of 45 |
| Fig. A.5, image 2 | Excluding Pre-1953 Agreements | know-how | `FigureA5_pre1953_log_output` | 45 of 45 | 0.00028 | 0 of 45 |
| Fig. A.5, image 5 | Same Performance Indicators | physical capital | `FigureA5_indicators_log_output` | 45 of 45 | 0.00032 | 0 of 45 |
| Fig. A.5, image 6 | Same Performance Indicators | know-how | `FigureA5_indicators_log_output` | 45 of 45 | 0.00031 | 0 of 45 |
| Fig. A.6, image 1 | Excluding Pre-1953 Agreements | physical capital | `FigureA6_pre1953_log_tfpq` | 45 of 45 | 0.00016 | 0 of 45 |
| Fig. A.6, image 2 | Excluding Pre-1953 Agreements | know-how | `FigureA6_pre1953_log_tfpq` | 45 of 45 | 0.00032 | 0 of 45 |
| Fig. A.6, image 5 | Same Performance Indicators | physical capital | `FigureA6_indicators_log_tfpq` | 45 of 45 | 0.00019 | 0 of 45 |
| Fig. A.6, image 6 | Same Performance Indicators | know-how | `FigureA6_indicators_log_tfpq` | 45 of 45 | 0.00023 | 0 of 45 |

- All 360 markers lie within 0.0004 of the robustness file and none within 0.001 of the baseline:
  the published panels plot the shifted values.
- Panels are identified by legend. On both pages the first two images carry the legend "Excluding
  Pre-1953 Agreements", while the caption lists "Same Indicators" first.
- Interval ends, the "Excluding Manchuria" panels and Figure C.2 are not compared.

## Figure overlays

Left: the panel as published. Right: the file's values drawn on it, a red ring at each coefficient
and red dashes at the interval ends (every cell is reproduced by `replay.py`, so all are red).

![Fig. 2, panel A: published, and with the Figure3.dta values drawn on top](overlays/figure_2A_overlay.png)

Fig. 2 of Giorcelli et al. 2026 (CC BY 4.0), with the Figure3.dta values drawn on top.

![Fig. 2, panel B: published, and with the Figure3.dta values drawn on top](overlays/figure_2B_overlay.png)

Fig. 2 of Giorcelli et al. 2026 (CC BY 4.0), with the Figure3.dta values drawn on top.

![Fig. 2, panel F: published, and with the Figure3.dta values drawn on top](overlays/figure_2F_overlay.png)

Fig. 2 of Giorcelli et al. 2026 (CC BY 4.0), with the Figure3.dta values drawn on top.

![Fig. A.2, panel A: published, and with the FigureA2.dta values drawn on top](overlays/figure_A2A_overlay.png)

Fig. A.2 of Giorcelli et al. 2026 (CC BY 4.0), with the FigureA2.dta values drawn on top.

![Fig. A.2, panel B: published, and with the FigureA2.dta values drawn on top](overlays/figure_A2B_overlay.png)

Fig. A.2 of Giorcelli et al. 2026 (CC BY 4.0), with the FigureA2.dta values drawn on top.

![Fig. A.2, panel D: published, and with the FigureA2.dta values drawn on top](overlays/figure_A2D_overlay.png)

Fig. A.2 of Giorcelli et al. 2026 (CC BY 4.0), with the FigureA2.dta values drawn on top.

## Supporting observations (`python checks.py`)

1. In both files every interval is symmetric about its coefficient (largest asymmetry 4.6 × 10⁻⁹),
   coefficients run from −0.01498 to 0.01789 and half-widths from 0.01961 to 0.03916, inside the
   recipe's bounds.
2. `Figure3.dta` `kpi_profits` and `FigureA2.dta` `output_quota` are identical in 50 of 50 rows, as
   are `kpi_quality` and `indep_output`; no other pair of outcomes across the two files shares its
   `kh_0` row.
3. Robustness minus baseline coefficient: −0.00496 to −0.00200 (pre-1953, both files), +0.00302 to
   +0.00783 (same indicators), +0.00512 to +0.01499 (IV), at every year including the five
   pre-transfer years.
4. The figure comparison above, panel by panel.

## Possible explanations

- **Placeholders.** The plots could have been drawn from placeholder numbers while the confidential
  estimates were unavailable, and the placeholders left in.
- **Synthetic plot data.** The readme describes a synthetic replication calibrated to the confidential
  results, and says the synthetic do-files produce these datasets. The values could be stand-ins made
  for the package; the synthetic do-files we read save other files (`pre_trend_data.dta`,
  `piece_*.dta`), and stand-ins would not explain why the published figures show the same values.
- **Robustness files.** The shifted files could be approximations built from the baseline for the
  package. The published Figures A.5 and A.6 plot these datasets' values (see above); Figure C.2 has not been compared here.

## Not explained

- How a value drawn by Stata entered the published figures, and where the regression estimates
  that `Figure3.do` and `FigureA2.do` describe are.
- Draws outside the blocks `replay.py` lists are not matched (for example 193–1224, 1712–2431,
  2752–3968, 4976–5119), nor are the 6 unused draws of each 32-draw coefficient block, the 10 of
  each 70-draw standard-error block and the 3 between robustness blocks.
- The IV coefficient draws 4636–4658 are also the physical-capital standard-error draws of
  `dist_infrastructure` (3969 + 70 × 9 + 35 = 4634 onward), so the IV file and Figure A.2 come from
  different sessions with the same start, or one session reused.
- Not reproduced by any recipe we tried: `Figure2.dta` (pre-trends, article Fig. 3; 3 decimals,
  4 points per series); the no-Manchuria files; `FigureA3_*`, `FigureA4_*`, `FigureA7_*`,
  `FigureA8_*`, `FigureC1_*`; `FigureC2_log_tfpq`; the baselines `Figure4_*`; the know-how intervals
  of the pre-1953 and same-indicator files. `plot_values.csv` holds only the reproduced files and
  their baselines.

## Open checks

- Run `replay.do` and `generate.do` in Stata 14 or later.
- Compare the published Figure C.2 with its dataset.
- Ask the authors how the plot datasets of Figures 2, A.2, A.5, A.6 and C.2 were made, whether the
  published figures were drawn from them, and where the bootstrap estimates are.

## Technical notes

- **`runiform()`.** Stata 14+ uses MT19937-64 (`init_genrand64(seed)`) and returns the top 53 bits
  of each 64-bit output, with the lowest of them set, times 2⁻⁵³. Stata sets the seed to 123456789
  at launch. `runiform(a, b)` is a + (b − a) × `runiform()` in double precision; `gen` stores a float.
- **Standard-error order.** Within each 35-draw block the draws go to years −4, −3, −2, −5, then
  0 to 20.
- **Tolerance.** Figure3/FigureA2 cells must be identical to the float the recipe stores. The
  robustness cells are compared within 1 × 10⁻⁷, because the baseline is known only as a float (the
  know-how baseline in `Figure4_DID_log_tfpq.dta` has 3 to 6 decimals); 33 of 45 are identical.

## Status

- Found with `rngdetect` version 0.6.1 (screen of the Giorcelli replication packages, 2026-12-15).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the replication package or the paper.

## Related reproductions

- [Journal-of-Political-Economy-2022-PMC10725242-10.1086--719277-twi-balance-sheet-ratios](https://github.com/Metascience-Observatory-Reproductions/Journal-of-Political-Economy-2022-PMC10725242-10.1086--719277-twi-balance-sheet-ratios):
  Bianchi N., Giorcelli M. "The Dynamics and Spillovers of Management Interventions: Evidence from
  the Training Within Industry Program." *Journal of Political Economy* 2022; 130(6): 1630–1675.
  Shared author: Michela Giorcelli. Variables in that replication package also reproduce from
  Stata's launch-seed stream (seed 123456789).

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Files

| file | contents |
|---|---|
| `README.md` | this file |
| `plot_values.csv` | all rows of the nine package files tested: `file`, `depvar`, `var`, `coef`, `ci_lower`, `ci_upper` |
| `make_data.py` | writes `plot_values.csv` from the package (pandas) |
| `replay.py` | regenerates every tested cell and writes `compare.csv` (NumPy) |
| `generate.py` | the program under *Finding* (standard library only) |
| `replay.do` | Figure3/FigureA2 in Stata 14+, compared with the package; written without Stata, not run |
| `generate.do` | the Stata program under *Finding*; written without Stata, not run |
| `checks.py` | supporting observations 1–4 |
| `compare.csv` | written by `replay.py`: published, generated and diff for each cell |
| `make_overlays.py` | reads the article and appendix PDFs from `sources/`, writes `figure_comparison.csv` and `overlays/` |
| `figure_comparison.csv` | per-panel agreement of Fig. 2 and Fig. A.2 with the files |
| `compare_a5_a6.py` | reads the appendix PDF from `sources/`, writes `figure_comparison_a5_a6.csv` |
| `figure_comparison_a5_a6.csv` | per-panel agreement of Fig. A.5 and Fig. A.6 with the robustness files |
| `overlays/` | six of the 12 compared panels, published and with the file's values on top |
| `requirements.txt` | numpy; pandas, pymupdf and matplotlib for the helper scripts |
| `sources/` | the article and appendix PDFs, not committed |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python generate.py
python make_data.py <unzipped package folder>
python make_overlays.py
python compare_a5_a6.py
```

**Funding stated** (Acknowledgments). "Li thanks the National Natural Science Foundation of China (Project No. 72342020) for financial support."
