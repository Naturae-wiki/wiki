"""Separation of the Milky Way and Andromeda in the radial timing argument: the cycloid with
r = 780 kpc and v = -114 km/s at t = 13.8 Gyr. Used by the page local-group."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

k, r0, t0, v0 = 1.0227, 780.0, 13.8, -114.0
X = v0 * k * t0 / r0
lo, hi = np.pi, 6.2
for _ in range(60):
    e = (lo + hi) / 2
    lo, hi = (e, hi) if np.sin(e) * (e - np.sin(e)) / (1 - np.cos(e))**2 > X else (lo, e)
a = r0 / (1 - np.cos(e)); w = (e - np.sin(e)) / t0
f = lambda q: ((q - np.sin(q)) / w, a * (1 - np.cos(q)))
fig, ax = plt.subplots(figsize=(6.4, 3.9))
ax.plot(*f(np.linspace(0, e, 40)), color=BLUE)
ax.plot(*f(np.linspace(e, 2 * np.pi, 25)), color=RED, ls="--")
ax.plot([t0], [r0], "o", color=INK)
ax.plot([np.pi / w], [2 * a], "s", color=OCHRE)
ax.annotate("today: 780 kpc,\nclosing at 114 km/s", (t0, r0), (14.6, 860), fontsize=11, va="center")
ax.text(np.pi / w, 2 * a + 35, "turnaround, 1060 kpc", ha="center", fontsize=11, color=OCHRE)
ax.text(3.0, 560, "carried apart by\nthe expansion", fontsize=11, color=BLUE)
ax.text(10.6, 330, "head-on case\nonly", fontsize=11, color=RED)
ax.set_xlim(0, 20); ax.set_ylim(0, 1200)
ax.set_xticks([0, 5, 10, 15, 20]); ax.set_yticks([0, 400, 800, 1200])
ax.set_xlabel("time since the Big Bang (Gyr)"); ax.set_ylabel("separation (kpc)")
save(fig)
