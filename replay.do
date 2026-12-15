* replay.do: Figure3.dta and FigureA2.dta from a freshly launched Stata 14+ session.
* usage, in a fresh session (do not set the seed first):
*   do replay.do "<package>/original_replication/Intermediate Output/Datasets"
* Written without access to Stata; it has not been run.
args datasets
clear
set obs 6000
gen double u = runiform()                   // observation k+1 holds draw k of the session

* ---- regenerate the ten outcome slots, know-how (kh) and physical capital (pc), years -5 to 20
tempfile gen
tempname P
postfile `P' str25 depvar str6 var float(coef ci_lower ci_upper) using `gen'
local slots kpi_profit_retention input_share kpi_profits indep_input kpi_quality kpi_cost kpi_wage kpi_newproduct loans_transfers dist_infrastructure
local k = 0
foreach s of local slots {
    foreach g in kh pc {
        local cstart = cond("`g'" == "kh", 2432, 5120) + 32 * `k'
        local sstart = 3969 + 70 * `k' + cond("`g'" == "kh", 0, 35)
        forvalues tau = -5/20 {
            if `tau' == -1 continue
            local pos = cond(`tau' == -5, 3, `tau' + 4)          // se order: -4, -3, -2, -5, 0, 1, ...
            scalar cf  = float(-0.015 + 0.033 * u[`cstart' + `tau' + 6])
            scalar sef = float(0.01 + 0.01 * u[`sstart' + `pos' + 1])
            local name = "`g'_" + cond(`tau' < 0, "m", "") + string(abs(`tau'))
            post `P' ("`s'") ("`name'") (cf) (cf - 1.96 * sef) (cf + 1.96 * sef)
        }
    }
    local ++k
}
postclose `P'

* ---- compare with the package's files
foreach file in Figure3 FigureA2 {
    use `gen', clear
    if "`file'" == "Figure3" {
        keep if inlist(depvar, "kpi_profit_retention", "kpi_profits", "kpi_quality", "kpi_cost", "kpi_wage", "kpi_newproduct")
    }
    else {
        keep if inlist(depvar, "input_share", "kpi_profits", "indep_input", "kpi_quality", "loans_transfers", "dist_infrastructure")
        replace depvar = "output_quota" if depvar == "kpi_profits"
        replace depvar = "indep_output" if depvar == "kpi_quality"
    }
    tempfile g
    save `g'
    use "`datasets'/`file'.dta", clear
    keep depvar var coef ci_lower ci_upper
    rename (coef ci_lower ci_upper) (pub_coef pub_lower pub_upper)
    merge 1:1 depvar var using `g', keep(match) nogenerate
    count
    local n = r(N)
    count if pub_coef == coef & pub_lower == ci_lower & pub_upper == ci_upper
    display "`file'.dta: `r(N)' of `n' rows identical in coef, ci_lower and ci_upper"
}
