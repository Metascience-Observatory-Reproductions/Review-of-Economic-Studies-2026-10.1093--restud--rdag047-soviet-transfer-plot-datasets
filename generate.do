* generate.do: the values of Figure3.dta and FigureA2.dta, and the shifts of the robustness files,
* from Stata's default random-number stream. Needs no data file. Stata 14 or later.
* Written without access to Stata; it has not been run. generate.py is the tested equivalent.

* ---- the stream: what runiform() returns in a freshly launched session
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
generate byte kh   = mod(floor((_n - 1) / 26), 2) == 0          // know-how first, then physical capital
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
drop if tau == -1                                               // omitted year: its draws are not stored
drop u draw
sort slot kh tau
list slot kh tau coef ci_lower ci_upper in 1/10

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
generate double coef_shift = sgn * (lo + (hi - lo) * u)        // file coef = float(baseline coef + coef_shift)
drop u draw
* FigureC2_log_output.dta only: standard error = baseline se + runiform(.004, .009)
generate long draw = cond(grp == "kh", 4881, 4930) + tau + 5 if file == "FigureC2_log_output.dta"
merge m:1 draw using `stream', keep(master match) nogenerate
generate double se_shift = .004 + .005 * u if file == "FigureC2_log_output.dta"
drop if tau == -1
drop u draw start sgn lo hi
sort file grp tau
list in 1/10
