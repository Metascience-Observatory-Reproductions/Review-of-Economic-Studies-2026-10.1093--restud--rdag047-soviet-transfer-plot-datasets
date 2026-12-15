"""Copy the plot datasets this repository tests from the replication package into plot_values.csv.

usage: python make_data.py <package folder>

<package folder> is the unzipped Zenodo record 10.5281/zenodo.19175275 (Replication_Package_260506.zip),
the folder that holds original_replication/. The package is CC BY 4.0. Each value is written as the
shortest decimal that reads back as the same single-precision float, so np.float32(text) gives the
stored value exactly. Needs pandas.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

FILES = ["Figure3.dta", "FigureA2.dta",
         "Figure4_DID_log_output.dta", "Figure4_DID_log_tfpq.dta",
         "FigureA5_pre1953_log_output.dta", "FigureA6_pre1953_log_tfpq.dta",
         "FigureA5_indicators_log_output.dta", "FigureA6_indicators_log_tfpq.dta",
         "FigureC2_log_output.dta"]


def f32(x):
    return np.format_float_positional(np.float32(x), unique=True, trim="-")


def main(pkg):
    folder = Path(pkg) / "original_replication" / "Intermediate Output" / "Datasets"
    rows = []
    for name in FILES:
        d = pd.read_stata(folder / name, convert_categoricals=False)
        for _, r in d.iterrows():
            rows.append({"file": name, "depvar": r.get("depvar", ""), "var": r["var"],
                         "coef": f32(r["coef"]), "ci_lower": f32(r["ci_lower"]), "ci_upper": f32(r["ci_upper"])})
    pd.DataFrame(rows).to_csv("plot_values.csv", index=False)
    print(f"wrote plot_values.csv: {len(rows)} rows from {len(FILES)} files")


if __name__ == "__main__":
    main(sys.argv[1])
