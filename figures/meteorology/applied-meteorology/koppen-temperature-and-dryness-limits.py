import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.3))
# Left: main groups from the coldest and the warmest month
def region(x, y, c, h=None):
    a.fill(x, y, facecolor=c, alpha=.25, lw=0)
region([-45, 0, 0, -45], [10, 10, 40, 40], BLUE)
region([0, 10, 18, 18, 0], [10, 10, 18, 40, 40], GREEN)
region([18, 40, 18], [18, 40, 40], RED)
region([-45, 0, 10, -45], [0, 0, 10, 10], INK)
a.plot([-45, 40], [-45, 40], color=INK, lw=1)
a.plot([-45, 10], [10, 10], color=INK, lw=1.5)
a.plot([-45, 0], [0, 0], color=INK, lw=1, ls="--")
a.plot([0, 0], [10, 40], color=INK, lw=1.5)
a.plot([18, 18], [18, 40], color=INK, lw=1.5)
a.plot([-45, 18], [22, 22], color=INK, lw=1, ls=":")
for x, y, t in [(-22, 30, "D"), (9, 32, "C"), (24, 34, "A"), (-22, 5, "ET"), (-22, -9, "EF")]:
    a.text(x, y, t, ha="center", va="center", fontsize=14, weight="bold")
a.text(-44, 23, "above: hot summer (a)", fontsize=8)
a.text(16, 0, "no climate", fontsize=8, ha="center")
a.set(xlim=(-45, 32), ylim=(-18, 40), xticks=[-40, -20, 0, 18], yticks=[0, 10, 22, 40],
      xlabel="coldest month (°C)", ylabel="warmest month (°C)", title="(a) temperature")
# Right: dryness limits
T = np.array([0, 32])
for c, ls, t in [(280, "-", "summer rain"), (140, "--", "even rain"), (0, "-.", "winter rain")]:
    b.plot(T, 20 * T + c, color=BLUE, ls=ls)
    b.text(24.5, 20 * 24.5 + c - 22, t, fontsize=8, rotation=30, rotation_mode="anchor", color=BLUE, va="top", ha="center")
b.plot(T, 10 * T + 70, color=RED, lw=1.5, ls="--")
b.text(20, 215, "below: desert (BW),\neven rain", fontsize=8, color=RED, va="top")
b.plot([17], [592], "o", color=INK)
b.annotate("example", (17, 592), (4, 760), fontsize=9, arrowprops=dict(arrowstyle="-", lw=.8))
b.set(xlim=(0, 30), ylim=(0, 900), xticks=[0, 10, 18, 30], yticks=[0, 300, 600, 900],
      xlabel="annual mean (°C)", ylabel="annual rain and snow (mm)", title="(b) dryness")
fig.tight_layout()
save(fig)
# strip indentation, comments and spare decimals of the paths to keep the file light
import re
svg = Path(__file__).with_suffix(".svg")
text = re.sub(r"\n\s+", "\n", re.sub(r"<!--.*?-->", "", svg.read_text()))
svg.write_text(re.sub(r' d="[^"]*"', lambda m: re.sub(r"(\.\d\d)\d+", r"\1", m[0]), text))
