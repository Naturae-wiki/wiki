"""Sketch of intrusion shapes, and peak temperature beside a cooling sheet."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

import math
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.4), gridspec_kw=dict(width_ratios=[1.3, 1], wspace=0.3))
MAG = "#d9a79c"
kw = dict(fc=MAG, ec=RED, lw=1.2, zorder=3)
for y in (3.2, 3.9, 4.6):
    a.plot([0, 10], [y, y], color=INK, lw=0.7, zorder=1)
a.plot([0, 10], [6, 6], color=INK, lw=1.8, zorder=1)
a.plot([0, 10], [2.5, 2.5], color=INK, lw=1, ls="--", zorder=1)
# batholith and stock
x = [0.2, 0.5, 1.0, 1.5, 1.9, 2.2, 2.45, 2.7, 3.3, 4.0, 4.6, 5.0]
y = [0, 1.0, 1.75, 1.95, 2.3, 3.5, 3.6, 2.2, 1.8, 1.5, 0.8, 0]
a.fill(x, y, **kw)
# dike with volcanic neck side, sill
a.fill([6.05, 6.2, 6.2, 6.05], [0, 0, 6, 6], **kw)
a.fill([6.2, 9.7, 9.7, 6.2], [3.2, 3.2, 3.36, 3.36], **kw)
# laccolith on a feeder
s = np.linspace(0, np.pi, 16)
a.fill(np.concatenate([[8.72, 8.72], 8.8 - 1.05 * np.cos(s), [8.88, 8.88]]),
       np.concatenate([[3.36, 4.6], 4.6 + 0.6 * np.sin(s), [4.6, 3.36]]), **kw)
a.plot(np.concatenate([[0], 8.8 - 1.2 * np.cos(s), [10]]), np.concatenate([[5.2], 5.2 + 0.4 * np.sin(s), [5.2]]), color=INK, lw=0.7, zorder=1)
for tx, ty, t in ((2.4, 0.7, "batholith"), (1.4, 3.55, "stock"), (5.45, 1.2, "dike"), (7.6, 2.85, "sill"), (8.8, 4.84, "laccolith"), (0.05, 6.25, "surface"), (7.9, 1.2, "older basement")):
    a.text(tx, ty, t, fontsize=10, ha="left" if t == "surface" else "center", va="center", zorder=4)
a.set_xlim(0, 10)
a.set_ylim(0, 6.6)
a.axis("off")


def peak(d):
    """Largest fraction of the initial temperature step at d (sheet thicknesses) from the contact."""
    x = 0.5 + d
    return max(0.5 * (math.erf((0.5 - x) / (2 * math.sqrt(t))) + math.erf((0.5 + x) / (2 * math.sqrt(t)))) for t in np.geomspace(1e-5, 60, 2500))


d = np.concatenate([np.linspace(0.005, 0.5, 14), np.linspace(0.6, 3, 16)])
T = [100 + 1100 * peak(v) for v in d]
b.plot(d, T, color=RED)
b.plot([0, 0], [0, 1200], color=INK, lw=1)
b.axvspan(-0.5, 0, color=MAG, lw=0)
b.text(-0.25, 600, "intrusion, 1200 °C", rotation=90, ha="center", va="center", fontsize=9)
for v in (1, 2):
    b.plot(v, 100 + 1100 * peak(v), "o", color=RED)
    b.text(v + 0.05, 100 + 1100 * peak(v) + 45, f"{100 + 1100 * peak(v):.0f} °C", fontsize=9)
b.axhline(100, color=INK, lw=0.9, ls=":")
b.text(2.95, 55, "before intrusion, 100 °C", ha="right", fontsize=9, va="center")
b.set_xlim(-0.5, 3)
b.set_ylim(0, 1200)
b.set_xticks([0, 1, 2, 3])
b.set_yticks([0, 400, 800, 1200])
b.set_xlabel("distance from contact (sheet thicknesses)")
b.set_ylabel("highest temperature reached (°C)")
print(T[0], [100 + 1100 * peak(v) for v in (0.1, 1, 2)])
save(fig)
