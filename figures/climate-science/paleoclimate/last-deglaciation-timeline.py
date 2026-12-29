import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 4.9), gridspec_kw=dict(height_ratios=[1.6, 1]))
rows = [  # name, start, end (thousand years ago), colour
    ("ice sheets at maximum", 26.5, 20, BLUE),
    ("West Antarctic retreat", 15, 14, OCHRE),
    ("meltwater pulse 1A", 14.65, 14.3, RED),
    ("Bølling-Allerød (warm)", 14.6, 12.9, OCHRE),
    ("Younger Dryas (cold)", 12.9, 11.7, BLUE),
    ("Holocene", 11.7, 6, OCHRE),
]
for k, (name, t0, t1, c) in enumerate(rows):
    a.barh(k, t0 - t1, left=t1, height=0.6, color=c, lw=0)
a.set(xlim=(28, 6), xticks=range(8, 29, 4), yticks=range(len(rows)), yticklabels=[r[0] for r in rows], xlabel="thousand years ago")
a.invert_yaxis()
a.tick_params(axis="y", labelsize=10)
a.text(0, 1.03, "(a) sequence", transform=a.transAxes, fontsize=10)

b.barh(0, 125 / 11.8, height=0.55, color=BLUE)          # 125 m in 11,800 years
b.barh(1, 25 / 0.4 - 16 / 0.5, left=16 / 0.5, height=0.55, color=RED)   # range 16 m/500 yr to 25 m/400 yr
b.barh(2, 4.62, height=0.55, color=OCHRE)
b.set(yticks=[0, 1, 2], yticklabels=["mean, 20 to 8.2 kyr ago", "meltwater pulse 1A (range)", "observed, 2013-2022"],
      xlabel="rate of sea level rise (mm/yr)", xlim=(0, 70))
b.invert_yaxis()
b.tick_params(axis="y", labelsize=10)
b.text(0, 1.05, "(b) rates", transform=b.transAxes, fontsize=10)
fig.tight_layout()
save(fig)
