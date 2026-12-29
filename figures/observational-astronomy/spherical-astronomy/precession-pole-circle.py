"""Path of the north celestial pole around the north ecliptic pole during one precession cycle
of about 26,000 years, on a circle of angular radius equal to the obliquity (23.44 degrees),
with the pole's present position and its position half a cycle later. Used by
content/observational-astronomy/spherical-astronomy/precession-of-the-equinoxes.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save
GREY = "#8a837c"

eps, P = 23.44, 26000.0
fig, ax = plt.subplots(figsize=(5.2, 5.2))
t = np.linspace(0, 2 * np.pi, 73)
ax.plot(eps * np.cos(t), eps * np.sin(t), color=BLUE, lw=2)
ax.plot(0, 0, marker="+", ms=14, color=INK, mew=2)
ax.text(0, -4.5, "north ecliptic pole", fontsize=12, color=INK, ha="center")
for (x, y, lab, dy, c) in ((0, eps, "pole now", 3, RED), (0, -eps, "pole in 13,000 yr", -4, INK)):
    ax.plot(x, y, "o", color=c, ms=7)
    ax.text(x, y + dy, lab, fontsize=12, ha="center", color=INK)
ax.text(eps * 0.62, eps * 0.9 + 2, "one circuit in", fontsize=12, color=BLUE)
ax.text(eps * 0.62, eps * 0.9 - 1.5, "about 26,000 yr", fontsize=12, color=BLUE)
ax.plot([0, 0], [0, eps], color=GREY, lw=1, ls="--")
ax.text(1.0, 11, "23.44°", fontsize=12, color=GREY)
ax.set_xlim(-32, 32); ax.set_ylim(-32, 32)
ax.set_aspect("equal"); ax.axis("off")
save(fig)
