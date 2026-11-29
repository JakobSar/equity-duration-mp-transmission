"""Euro-area vs. US net payout duration (figure for paper_deck.tex, Section 4).

Euro area : own estimates, usable firm-years (data/intermediate/EQDuration_Netpayout.parquet)
US        : Goncalves (2021) firm-level estimates, updated file from the author
            (literature/Goncalves_2021 Dur Portfolios + Dur Estimates/FirmLevel Dur.csv)

Timing: Goncalves' FF.YEAR = t means the estimate is public in June t and uses
fiscal year t-1 data, so US fiscal year = FF.YEAR - 1.

Run from the slides/ folder:  python fig_npd_ea_vs_us.py
Writes graphs/npd_ea_vs_us_beamer.png and graphs/npd_ea_vs_us_stats.csv
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import font_manager

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
EA_FILE = ROOT / "data" / "intermediate" / "EQDuration_Netpayout.parquet"
US_FILE = ROOT / "literature" / "Goncalves_2021 Dur Portfolios + Dur Estimates" / "FirmLevel Dur.csv"
OUT = HERE / "graphs"
OUT.mkdir(exist_ok=True)

BLUE, RED, GRID = "#2C6EAA", "#B23A48", "#C4CDD7"


def yearly(df, year, dur):
    g = df.groupby(year)[dur]
    out = pd.DataFrame({
        "n": g.size(),
        "median": g.median(),
        "p25": g.quantile(0.25),
        "p75": g.quantile(0.75),
        "sd_log": g.apply(lambda s: np.log(s[s > 0]).std()),
    })
    out["iqr"] = out["p75"] - out["p25"]
    return out


ea = pd.read_parquet(EA_FILE)
ea = ea[ea["duration_usable"].astype(bool)]
ea_y = yearly(ea, "year", "Duration_NetPayout").loc[1998:2024]

us = pd.read_csv(US_FILE)
us["year"] = us["FF.YEAR"] - 1
us_y = yearly(us, "year", "Dur").loc[1998:2022]

stats = ea_y.add_prefix("ea_").join(us_y.add_prefix("us_"), how="outer")
stats.to_csv(OUT / "npd_ea_vs_us_stats.csv")

for _f in font_manager.findSystemFonts():
    if "alegreyasans" in Path(_f).name.lower():
        font_manager.fontManager.addfont(_f)
fonts = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams.update({
    "font.family": "Alegreya Sans" if "Alegreya Sans" in fonts else "sans-serif",
    "axes.facecolor": "#FAFBFC", "axes.edgecolor": GRID,
    "xtick.color": GRID, "ytick.color": GRID,
    "xtick.labelcolor": "black", "ytick.labelcolor": "black",
    "axes.labelsize": 15, "xtick.labelsize": 13, "ytick.labelsize": 13,
    "axes.titlesize": 17, "axes.titleweight": "bold", "legend.fontsize": 13,
})

fig, axes = plt.subplots(1, 2, figsize=(12, 4.1))

ax = axes[0]
for d, c, lab in [(us_y, RED, "United States (all CRSP firms)"), (ea_y, BLUE, "Euro area (Euro 500)")]:
    ax.fill_between(d.index, d["p25"], d["p75"], color=c, alpha=0.14, lw=0)
    ax.plot(d.index, d["median"], color=c, lw=1.8, marker="o", ms=3.5, label=lab)
ax.set_title("(a) Median duration and interquartile range", pad=12)
ax.set_ylabel("Duration (years)")
ax.legend(loc="upper right", frameon=True, edgecolor=GRID)

ax = axes[1]
ax.plot(us_y.index, us_y["sd_log"], color=RED, lw=1.8, marker="o", ms=3.5, label="United States")
ax.plot(ea_y.index, ea_y["sd_log"], color=BLUE, lw=1.8, marker="o", ms=3.5, label="Euro area")
ax.set_title("(b) Cross-sectional dispersion", pad=12)
ax.set_ylabel(r"Std. dev. of log duration")
ax.set_ylim(0, None)
ax.legend(loc="upper right", frameon=True, edgecolor=GRID)

for ax in axes:
    ax.set_xlim(1998, 2024)
    ax.set_xticks(range(1998, 2025, 4))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#E0E5EB", lw=0.7, alpha=0.6)

fig.tight_layout(w_pad=3)
fig.savefig(OUT / "npd_ea_vs_us_beamer.png", dpi=300, bbox_inches="tight")
print(stats.round(2).to_string())
