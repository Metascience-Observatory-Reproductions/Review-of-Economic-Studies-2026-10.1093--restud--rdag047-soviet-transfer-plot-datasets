"""Compare the published appendix Figures A.5 and A.6 with the robustness plot datasets.

usage: python compare_a5_a6.py

Reads the appendix PDF from sources/ (not redistributed here) and plot_values.csv. For the eight
panels whose legend reads "Same Performance Indicators" or "Excluding Pre-1953 Agreements" it
measures the centre of each dark-blue robustness marker (drawn at year tau + 0.2) and converts it
to a coefficient with the panel's own axis: the black zero line, the .25 grid line, and the dashed
vertical lines at years -1 and 20. Writes figure_comparison_a5_a6.csv: for each panel, how far the
measured markers are from the robustness file and from the baseline file (Figure4_DID_*).
Panels are identified by their legend text, read by eye; the order below is the order of the
images on the page (left to right, top to bottom).
"""
import csv
from pathlib import Path

import numpy as np
import pymupdf

APPENDIX = Path("sources/rdag047_supplementary_data.pdf")
TOL = 0.001
# (page, image position on the page, robustness file, baseline file, group, panel legend)
PANELS = []
for page, fig, out in [(5, "A5", "log_output"), (6, "A6", "log_tfpq")]:
    for pos, var, grp, legend in [(0, "pre1953", "pc", "Excluding Pre-1953 Agreements"),
                                  (1, "pre1953", "kh", "Excluding Pre-1953 Agreements"),
                                  (4, "indicators", "pc", "Same Performance Indicators"),
                                  (5, "indicators", "kh", "Same Performance Indicators")]:
        PANELS.append((page, pos, f"Figure{fig}_{var}_{out}.dta", f"Figure4_DID_{out}.dta", grp, legend))


def tau(var):
    s = var.split("_")[1]
    return -int(s[1:]) if s.startswith("m") else int(s)


def values(file, grp):
    return {tau(r["var"]): float(r["coef"]) for r in csv.DictReader(open("plot_values.csv"))
            if r["file"] == file and r["var"].startswith(grp)}


def runs(idx, gap=3):
    idx = np.asarray(idx)
    return [g.mean() for g in np.split(idx, np.where(np.diff(idx) > gap)[0] + 1) if len(g)]


def panel_images(doc, page):
    pg = doc[page - 1]
    infos = sorted(pg.get_image_info(xrefs=True), key=lambda i: (round(i["bbox"][1] / 20), i["bbox"][0]))
    out = []
    for inf in infos:
        pix = pymupdf.Pixmap(doc, inf["xref"])
        if pix.n - pix.alpha != 3:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
        a = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[..., :3]
        out.append(a.astype(int))
    return out


def measure(im, rob, base):
    H, W, _ = im.shape
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    dark = (r < 60) & (g < 60) & (b < 60)
    y0 = runs(np.where(dark[:, int(W * .15):int(W * .95)].mean(1) > .6)[0])[0]          # zero line
    light = (r > 215) & (r < 245) & (g > 225) & (b > 225)
    y25 = max(y for y in runs(np.where(light[:, int(W * .5):int(W * .95)].mean(1) > .6)[0]) if y < y0 - 50)
    per_unit = (y0 - y25) / 0.25
    gray = (abs(r - g) < 14) & (abs(g - b) < 14) & (r > 90) & (r < 160)
    cols = runs(np.where(gray[int(H * .05):int(H * .85)].mean(0) > .3)[0])               # dashed lines
    x_m1, px = cols[0], (cols[-1] - cols[0]) / 21
    navy = (r < 60) & (g > 30) & (g < 100) & (b > 50) & (b < 130)
    rows = []
    for t in sorted(rob):
        xc = x_m1 + (t + 1 + 0.2) * px
        w = navy[:, int(round(xc - 9)):int(round(xc + 9)) + 1].sum(1)
        wide = np.where(w >= 12)[0]                       # the marker, not its thin whisker
        if not len(wide):
            continue
        run = max(np.split(wide, np.where(np.diff(wide) > 1)[0] + 1), key=len)
        y = (run * w[run]).sum() / w[run].sum()
        rows.append((t, (y0 - y) / per_unit, rob[t], base[t]))
    return np.array(rows), 1 / per_unit


def main():
    doc = pymupdf.open(APPENDIX)
    out = []
    for page, pos, robf, basef, grp, legend in PANELS:
        m, pixel = measure(panel_images(doc, page)[pos], values(robf, grp), values(basef, grp))
        d_rob, d_base = m[:, 1] - m[:, 2], m[:, 1] - m[:, 3]
        shift = m[:, 2] - m[:, 3]
        row = dict(figure="Fig. A.5" if page == 5 else "Fig. A.6", image_on_page=pos + 1, legend=legend,
                   group="physical capital" if grp == "pc" else "know-how", file=robf, baseline_file=basef,
                   markers=len(m), within_tol_of_file=int((np.abs(d_rob) <= TOL).sum()),
                   max_abs_diff_file=round(float(np.abs(d_rob).max()), 5),
                   within_tol_of_baseline=int((np.abs(d_base) <= TOL).sum()),
                   file_shift_min=round(float(shift.min()), 5), file_shift_max=round(float(shift.max()), 5),
                   measured_shift_min=round(float(d_base.min()), 5), measured_shift_max=round(float(d_base.max()), 5),
                   pixel=round(pixel, 5), tolerance=TOL)
        out.append(row)
        print(f"{row['figure']} image {pos + 1} ({legend}, {row['group']}), {robf}: {row['within_tol_of_file']} of "
              f"{len(m)} markers within {TOL} of the file (max {row['max_abs_diff_file']}); "
              f"{row['within_tol_of_baseline']} within {TOL} of the baseline")
    with open("figure_comparison_a5_a6.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print("wrote figure_comparison_a5_a6.csv")


if __name__ == "__main__":
    main()
