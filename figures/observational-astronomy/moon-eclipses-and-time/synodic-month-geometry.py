"""Lunar phases and the synodic month: left, Earth's orbital motion during one sidereal month,
so the Moon must travel an extra angle to return to full moon; right, the illuminated fraction
of the lunar disc, (1 + cos i)/2, over one synodic month. Used by
content/observational-astronomy/moon-eclipses-and-time/lunar-phases.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

plt.rcParams["svg.fonttype"] = "none"
Ps, Pm = 27.3217, 29.5306
Py = 1 / (1 / Ps - 1 / Pm)
fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4), gridspec_kw={"width_ratios": [1.1, 1]})
bare(a)
R, r = 4.0, 0.7
th = np.linspace(-0.25, 0.95, 25)
a.plot(R * np.cos(th), R * np.sin(th), color="#8a837c", lw=1, ls=":")
a.plot(0, 0, "o", ms=16, color=OCHRE)
a.text(0, -0.55, "Sun", ha="center", fontsize=12)
for k, ang in enumerate([0.0, 2 * np.pi * Ps / Py]):
    ex, ey = R * np.cos(ang), R * np.sin(ang)
    a.plot(ex, ey, "o", ms=9, color=BLUE)
    a.plot([0, ex + 1.25 * np.cos(ang)], [0, ey + 1.25 * np.sin(ang)], color=INK, lw=0.8, ls="--")
    mx, my = ex + r, ey
    a.plot(mx, my, "o", ms=5, color=INK)
    c = plt.Circle((ex, ey), r, fill=False, color="#8a837c", lw=0.8)
    a.add_patch(c)
ang = 2 * np.pi * Ps / Py
ex, ey = R * np.cos(ang), R * np.sin(ang)
a.plot([ex, ex + 1.25], [ey, ey], color=RED, lw=1.2)
a.text(ex + 1.35, ey, "same star\ndirection", fontsize=11, color=RED, va="center")
a.text(R, -0.85, "full moon, day 0", fontsize=11, ha="center", va="top")
a.text(ex - 1.0, ey + 1.5, "day 27.3: Moon needs\n27° more to reach\nthe Sun-Earth line", fontsize=11, ha="center")
a.text(R * 0.62, 0.55, "Earth's orbit", fontsize=11, color="#8a837c", ha="center", rotation=-80)
a.set_xlim(-0.8, 7.2); a.set_ylim(-1.4, 4.6)
a.set_title("Sidereal versus synodic month", fontsize=12)

d = np.linspace(0, Pm, 50)
i = np.pi * (1 - 2 * d / Pm) % (2 * np.pi)
k = (1 + np.cos(np.pi - 2 * np.pi * d / Pm)) / 2
b.plot(d, k, color=BLUE, lw=2)
for x, s in [(0, "new"), (Pm / 4, "first\nquarter"), (Pm / 2, "full"), (3 * Pm / 4, "third\nquarter")]:
    b.axvline(x, color="#8a837c", lw=0.6, ls=":")
    b.text(x + 0.4, 0.55 if s == "full" else 1.03, s, fontsize=11, va="top")
b.set_xlabel("days after new moon")
b.set_ylabel("illuminated fraction of disc")
b.set_xticks([0, 7, 14, 21, 28]); b.set_yticks([0, 0.5, 1])
b.set_xlim(0, Pm); b.set_ylim(0, 1.08)
fig.tight_layout()
save(fig)
