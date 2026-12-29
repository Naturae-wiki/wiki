"""Regions of the trans-Neptunian belt in the plane of semimajor axis and eccentricity: Neptune's
3:2 and 2:1 resonances computed from Kepler's third law, the perihelion curves q = 30 au (Neptune's
orbit) and q = 39 au, and the box of the cold classical belt (42.4 au < a < 47.7 au, q > 39 au).
Used by content/planetary-science/small-bodies/kuiper-belt.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

aN = 30.07
fig, ax = plt.subplots(figsize=(6.4, 3.8))
a = np.linspace(30, 100, 20)
ax.plot(a, 1 - aN / a, color=INK, lw=2)
ax.text(99, 0.76, "q = 30 au (Neptune)", ha="right", fontsize=11)
ax.plot(a, 1 - 39 / a, color=INK, lw=1.2, ls="--")
ax.text(99, 0.52, "q = 39 au", ha="right", fontsize=11)
for p, q, lab in [(3, 2, "3:2"), (2, 1, "2:1")]:
    ar = aN * (p / q) ** (2 / 3)
    ax.axvline(ar, color=RED, lw=1.8, ls=":")
    left = lab == "3:2"
    ax.text(ar + (-0.8 if left else 0.8), 0.97, f"{lab}\n{ar:.1f} au", color=RED, fontsize=11, va="top",
            ha="right" if left else "left")
aa = np.linspace(42.4, 47.7, 5)
ax.fill_between(aa, 0, 1 - 39 / aa, color=BLUE, alpha=0.3, lw=0)
ax.annotate("cold classical", xy=(46, 0.06), xytext=(52, 0.05), fontsize=11, color=BLUE, va="center",
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=1))
ax.text(69, 0.497, "scattered disc", ha="center", va="center", fontsize=11, color=OCHRE, rotation=8)
ax.text(75, 0.25, "detached: q beyond\nNeptune's reach", ha="center", fontsize=11, color=GREEN)
ax.set_xlim(30, 100); ax.set_ylim(0, 1)
ax.set_xticks([30, 40, 50, 60, 80, 100]); ax.set_yticks([0, 0.5, 1])
ax.set_xlabel("semimajor axis a (au)"); ax.set_ylabel("eccentricity e")
save(fig)
