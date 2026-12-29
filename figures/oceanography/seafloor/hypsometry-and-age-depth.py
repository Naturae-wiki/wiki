import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

area = np.array([26.402, 15.848, 127.423, 188.395, 3.207, 0.320, 0.111, 0.037, 0.002])
limits = np.array([0, .2, 1, 4, 6, 7, 8, 9, 10, 10.95])
share = np.concatenate([[0], np.cumsum(area) / area.sum() * 100])

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.7), constrained_layout=True)
a.plot(share, limits, "o-", color=BLUE, ms=4)
a.fill_between(share, 0, limits, color=BLUE, alpha=.12, lw=0)
a.axhline(3.68, color=OCHRE, ls="--", lw=1.2)
a.text(98, 3.55, "mean 3.68 km", color=OCHRE, ha="right", va="bottom", fontsize=9)
a.set(xlabel="area shallower than this depth (%)", ylabel="depth (km)", xlim=(0, 101), ylim=(11.2, 0))
t = np.linspace(0, 160, 150)
b.plot(t, 2.5 + .35 * np.sqrt(t), color=RED, label="half-space")
s = t[t >= 20]
b.plot(s, 6.4 - 3.2 * np.exp(-s / 62.8), color=BLUE, ls="--", label="plate (from 20 Myr)")
b.set(xlabel="age (million years)", ylabel="depth (km)", xlim=(0, 160), ylim=(7.2, 2))
b.legend(frameon=False, fontsize=9)
save(fig)
