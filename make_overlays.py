"""Compare Figure3.dta and FigureA2.dta with the published Figure 2 (article) and Figure A.2 (online
appendix), panel by panel, and draw the file's values on six of the published panels.

usage: python make_overlays.py

Reads the article and appendix PDFs from sources/ (not redistributed here; download them from
https://doi.org/10.1093/restud/rdag047, article and "Supplementary data"), plot_values.csv and
compare.csv. The panels are raster images inside the PDFs; they are extracted at their own
resolution. For every coefficient of the file the script reads, in the published image, the
whisker of the matching colour (know-how: cranberry; physical capital: blue, drawn 0.2 years to the
right) at the file's event year: its two caps and its marker. Writes figure_comparison.csv and
overlays/figure_<N>_overlay.png.

Axis calibration comes only from the panels' own labelled ticks (constants below, measured on the
extracted images); the file's values are never fitted to the image.
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pymupdf

ARTICLE, APPENDIX = Path("sources/10.1093--restud--rdag047.pdf"), Path("sources/rdag047_supplementary_data.pdf")

# Tick positions in image pixels, measured on the extracted panel images (all six panels of a
# figure share one layout). Figure 2 panels are 761 x 554 px, Figure A.2 panels 2106 x 1532 px.
#   y: the ticks labelled .2 and -.1;  x: the ticks labelled -5 and 20.
CAL = {"2": dict(y02=31.5, ym01=468.5, xm5=90.0, x20=723.5, band=0, cap=4, gap=6, search=6),
       "A.2": dict(y02=88.0, ym01=1296.5, xm5=250.0, x20=2003.0, band=1, cap=12, gap=14, search=16)}

# panel -> (pdf, page, image xref, file, depvar); the xrefs follow the panel captions' positions
PANELS = [
    ("2", "A", "Profits", ARTICLE, 16, 3414, "Figure3.dta", "kpi_profits"),
    ("2", "B", "Product Quality", ARTICLE, 16, 3415, "Figure3.dta", "kpi_quality"),
    ("2", "C", "Cost Reduction", ARTICLE, 16, 3416, "Figure3.dta", "kpi_cost"),
    ("2", "D", "Total Wage Bill", ARTICLE, 16, 3417, "Figure3.dta", "kpi_wage"),
    ("2", "E", "New Products", ARTICLE, 16, 3418, "Figure3.dta", "kpi_newproduct"),
    ("2", "F", "Share Profit Retention", ARTICLE, 16, 3419, "Figure3.dta", "kpi_profit_retention"),
    ("A.2", "A", "Input Share", APPENDIX, 2, 3, "FigureA2.dta", "input_share"),
    ("A.2", "B", "Output Quotas", APPENDIX, 2, 7, "FigureA2.dta", "output_quota"),
    ("A.2", "C", "Share Independent Inputs Purchase", APPENDIX, 2, 4, "FigureA2.dta", "indep_input"),
    ("A.2", "D", "Share Independent Output Selling", APPENDIX, 2, 8, "FigureA2.dta", "indep_output"),
    ("A.2", "E", "Loans and Transfers", APPENDIX, 2, 5, "FigureA2.dta", "loans_transfers"),
    ("A.2", "F", "Distance Roads/Railroads", APPENDIX, 2, 6, "FigureA2.dta", "dist_infrastructure"),
]
OVERLAY = {("2", "A"), ("2", "B"), ("2", "F"), ("A.2", "A"), ("A.2", "B"), ("A.2", "D")}
TOL = 0.002                                                  # agreement tolerance, axis units


def image(pdf, xref):
    doc = pymupdf.open(pdf)
    pix = pymupdf.Pixmap(doc, xref)
    if pix.n - pix.alpha != 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
    return a.astype(int)


def masks(a):
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    red = (r > 150) & (r - g > 60) & (r - b > 20)
    blue = (b > 140) & (b - r > 60)
    return {"kh": red, "pc": blue}


def read_whisker(mask, x, ypred, cal):
    """Top cap, marker and bottom cap (pixel rows) of the whisker of this colour nearest column x
    (searched within about 0.23 years either side) that passes near row ypred, the file's coefficient.
    Only the column is searched; the rows are read off the image."""
    w, cw, gap = cal["band"], cal["cap"], cal["gap"]
    best = None
    for xi in range(int(round(x - cal["search"])), int(round(x + cal["search"])) + 1):
        col = mask[:, xi - w:xi + w + 1].any(1)
        rows = np.flatnonzero(col)
        if not len(rows) or np.min(np.abs(rows - ypred)) > 3 * cw:
            continue
        yi = rows[np.argmin(np.abs(rows - ypred))]
        top = bot = yi
        while top > 0 and col[max(0, top - gap):top].any():          # walk up, over small gaps
            top -= 1
        while bot < len(col) - 1 and col[bot + 1:bot + 1 + gap].any():
            bot += 1
        if best is None or bot - top > best[2] - best[1]:
            best = (xi, top, bot)
    if best is None:
        return None
    xi, top, bot = best
    wide = mask[:, xi - cw:xi + cw + 1].sum(1) >= cw
    def centre(rs):
        return float(np.mean(rs)) if len(rs) else np.nan
    cap_t = [r for r in range(top, min(top + cw, bot)) if wide[r]]
    cap_b = [r for r in range(max(bot - cw, top), bot + 1) if wide[r]]
    inner = [r for r in range(top + cw, bot - cw + 1) if wide[r]]
    runs, cur = [], []
    for r in inner:                                           # the marker: longest run of wide rows
        if cur and r - cur[-1] > 1:
            runs.append(cur); cur = []
        cur.append(r)
    if cur:
        runs.append(cur)
    mk = max(runs, key=len) if runs else []
    return centre(cap_t), (mk[0] + mk[-1]) / 2 if mk else np.nan, centre(cap_b)


def main():
    vals = defaultdict(dict)
    for r in csv.DictReader(open("plot_values.csv")):
        if r["file"] in ("Figure3.dta", "FigureA2.dta"):
            tau = int(r["var"][3:].replace("m", "-"))
            vals[(r["file"], r["depvar"])][(r["var"][:2], tau)] = (float(r["coef"]), float(r["ci_lower"]), float(r["ci_upper"]))
    repro = defaultdict(set)
    for r in csv.DictReader(open("compare.csv")):
        if r["file"] in ("Figure3.dta", "FigureA2.dta") and abs(float(r["diff"])) < 1e-6:
            repro[(r["file"], r["depvar"])].add((r["var"], r["quantity"]))
    Path("overlays").mkdir(exist_ok=True)
    out = []
    for fig, panel, title, pdf, page, xref, file, dep in PANELS:
        cal = CAL[fig]
        a = image(pdf, xref)
        m = masks(a)
        sy = (cal["ym01"] - cal["y02"]) / 0.3
        sx = (cal["x20"] - cal["xm5"]) / 25
        Y = lambda v: cal["y02"] + (0.2 - v) * sy
        V = lambda y: 0.2 - (y - cal["y02"]) / sy
        X = lambda t: cal["xm5"] + (t + 5) * sx
        res = {"coef": [], "ci": []}
        pts = []
        n_rep = 0
        for (g, tau), (c, lo, hi) in sorted(vals[(file, dep)].items()):
            if tau == -1:
                continue
            var = f"{g}_{'m' if tau < 0 else ''}{abs(tau)}"
            n_rep += sum((var, q) in repro[(file, dep)] for q in ("coef", "ci_lower", "ci_upper"))
            x = X(tau + (0.2 if g == "pc" else 0.0))
            got = read_whisker(m[g], x, Y(c), cal)
            if got is None:
                res["coef"].append(np.nan); res["ci"] += [np.nan, np.nan]
                continue
            t, mk, b = got
            res["coef"].append(V(mk) - c)
            res["ci"] += [V(t) - hi, V(b) - lo]
            pts.append((g, x, c, lo, hi))
        dc, di = np.array(res["coef"]), np.array(res["ci"])
        row = dict(figure=f"Fig. {fig}", panel=panel, title=title, file=file, depvar=dep,
                   coefficients=len(dc), coef_within_tol=int(np.sum(np.abs(dc) <= TOL)),
                   ci_ends=len(di), ci_ends_within_tol=int(np.sum(np.abs(di) <= TOL)),
                   max_abs_diff_coef=f"{np.nanmax(np.abs(dc)):.4f}", max_abs_diff_ci=f"{np.nanmax(np.abs(di)):.4f}",
                   reproduced_cells=n_rep, tolerance=TOL)
        out.append(row)
        print(f"Fig. {fig} panel {panel} ({dep}): {row['coef_within_tol']} of {len(dc)} markers and "
              f"{row['ci_ends_within_tol']} of {len(di)} interval ends within {TOL} of the file "
              f"(largest differences {row['max_abs_diff_coef']}, {row['max_abs_diff_ci']})")
        if (fig, panel) in OVERLAY:
            h, w = a.shape[:2]
            fig_, ax = plt.subplots(1, 2, figsize=(2 * w / 100 * (6 if w < 1000 else 2.2) / 6, h / 100 * (6 if w < 1000 else 2.2) / 6 + 0.6), dpi=150)
            for k in range(2):
                ax[k].imshow(a.astype(np.uint8)); ax[k].set_axis_off()
            for g, x, c, lo, hi in pts:
                col = "red"
                cw = cal["cap"] * 1.6
                ax[1].plot([x - cw, x + cw], [Y(hi)] * 2, color=col, lw=0.6)
                ax[1].plot([x - cw, x + cw], [Y(lo)] * 2, color=col, lw=0.6)
                ax[1].plot([x], [Y(c)], marker="o", ms=3.5 if w < 1000 else 3, mfc="none", mec=col, mew=0.6)
            ax[0].set_title(f"Fig. {fig}, panel {panel}: {title} (as published)", fontsize=7)
            ax[1].set_title(f"{file} ({dep}) drawn on top: {row['coef_within_tol']} of {len(dc)} markers, "
                            f"{row['ci_ends_within_tol']} of {len(di)} interval ends within ±{TOL}\n"
                            f"red: reproduced cells (coef ring, CI ends as dashes), all {n_rep} of {3 * len(dc)} cells", fontsize=6)
            fig_.tight_layout()
            name = f"overlays/figure_{fig.replace('.', '')}{panel}_overlay.png"
            fig_.savefig(name); plt.close(fig_)
    with open("figure_comparison.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader(); w.writerows(out)
    print("wrote figure_comparison.csv and", len(OVERLAY), "overlay images")


if __name__ == "__main__":
    main()
