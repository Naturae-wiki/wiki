import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# numbers from Wikipedia, "Greenland ice sheet", section "Recent melting"
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.7), width_ratios=[1.1, 1])
v, e = [520, -297, -32, -235, -44], [26, 32, 3, 33, 53]
lab = ["snow", "runoff", "bottom\nmelt", "icebergs", "net"]
a.bar(lab, v, yerr=e, color=[BLUE, RED, OCHRE, GREEN, INK], width=0.6, ecolor="#888", capsize=3)
a.axhline(0, color=INK, lw=0.8)
a.set(ylabel="Gt per year", ylim=(-400, 620))
a.tick_params(axis="x", labelsize=9)
a.text(0.93, 0.92, "(a)", transform=a.transAxes)
y0, y1, r = [1970, 1980, 1990, 2000, 2010], [1980, 1990, 2000, 2010, 2018], [47, -51, -41, -187, -286]
b.bar(y0, r, width=[q - p - 0.6 for p, q in zip(y0, y1)], align="edge", color=[BLUE] + [RED] * 4)
b.axhline(0, color=INK, lw=0.8)
b.set(xlabel="year", ylabel="net balance (Gt per year)", ylim=(-320, 90))
b.text(0.93, 0.92, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
