import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# (a) contributions computed in the text; (b) rigid-Earth sea-level fingerprint of a point ice loss
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.7), width_ratios=[1, 1.15])
lab = ["thermal\nexpansion", "glaciers", "Greenland", "Antarctica"]
v = [0.42 * 3.0, 5500 / 26 / 361.8, 3902 / 26 / 361.8, 2720 / 25 / 361.8]
a.bar(lab, v, color=[RED, BLUE, GREEN, OCHRE], width=0.6)
for i, y in enumerate(v):
    a.text(i, y + 0.03, f"{y:.2f}", ha="center", fontsize=9)
a.set(ylabel="mm per year", ylim=(0, 1.45))
a.tick_params(axis="x", labelsize=8)
a.text(0.93, 0.92, "(a)", transform=a.transAxes)
th = np.linspace(6, 180, 120)
r = 1 - 3 * 1025 / 5513 * (1 / (2 * np.sin(np.radians(th) / 2)) - 1)
b.plot(th * np.pi / 180 * 6.371, r, color=BLUE)
b.axhline(0, color=INK, lw=0.8)
b.axhline(1, color=INK, lw=0.8, ls=":")
b.text(19.8, 0.97, "global mean", ha="right", va="top", fontsize=9)
b.set(xlabel="distance from the lost ice (1000 km)", ylabel="local rise / global mean rise", xlim=(0, 20.1), ylim=(-3, 1.6))
b.text(0.03, 0.92, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
