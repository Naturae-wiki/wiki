import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# start dates (thousand years ago) of MIS 1-13 in the LR04 stack
starts = [0, 14, 29, 57, 71, 130, 191, 243, 300, 337, 374, 424, 478, 524]

fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 4.8), gridspec_kw=dict(height_ratios=[1, 2.6]))
for k in range(1, 14):
    x0, x1 = starts[k - 1], starts[k]
    a.barh(0, x1 - x0, left=x0, height=1, color=RED if k % 2 else BLUE, alpha=0.75, lw=0)
    a.text(min((x0 + x1) / 2, 489), 0.62, str(k), ha="center", va="bottom", fontsize=9)
a.set(xlim=(0, 500), ylim=(-0.5, 1.15), yticks=[], xlabel="age (thousand years ago)")
a.text(0.0, 1.04, "(a) isotope stages", transform=a.transAxes, fontsize=10)

P = np.linspace(5, 120, 120)
for w, c in ((1, BLUE), (2, OCHRE), (5, RED)):
    A = 1 / np.sqrt(1 + (2 * np.pi * (10 / w) / P) ** 2)
    b.plot(P, A, color=c, label=rf"$w={w}$ cm/kyr")
for p in (23, 41, 100):
    b.axvline(p, color=INK, lw=0.7, ls=":")
b.set(xlim=(0, 120), ylim=(0, 1.02), xlabel="period of the cycle (thousand years)", ylabel="surviving fraction $A$",
      xticks=[0, 23, 41, 60, 80, 100, 120])
b.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="none", framealpha=1)
b.text(0.0, 1.04, "(b) smoothing by burrowing", transform=b.transAxes, fontsize=10)
fig.tight_layout()
save(fig)
