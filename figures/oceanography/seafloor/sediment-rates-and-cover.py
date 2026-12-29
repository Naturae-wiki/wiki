import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 3.3), gridspec_kw={"width_ratios": [1.25, 1]})
names = ["manganese\nnodules", "deep-sea\nclay", "biogenous\nooze", "coarse\nterrigenous"]
rates = [1e-3, 1, 10, 1000]
cols = [INK, OCHRE, BLUE, GREEN]
for i, (r, c) in enumerate(zip(rates, cols)):
    a.plot([1e-4, r], [i, i], color=c, lw=1.5)
    a.plot([r], [i], "o", color=c, ms=8)
a.set_xscale("log")
a.set_xlim(1e-4, 1e4)
a.set_xticks([1e-3, 1e-1, 10, 1e3])
a.set_yticks(range(4), names)
a.set_ylim(-0.6, 3.6)
a.set_xlabel("accumulation rate (mm per 1000 years)")

lab = ["calcareous\nooze", "abyssal\nclay", "siliceous\nooze"]
val = [48, 38, 15]
b.bar(lab, val, color=[BLUE, OCHRE, RED], width=0.6)
for i, v in enumerate(val):
    b.text(i, v + 1, f"{v}%", ha="center")
b.set_ylim(0, 56)
b.set_ylabel("share of sea floor (%)")
fig.tight_layout()
save(fig)
