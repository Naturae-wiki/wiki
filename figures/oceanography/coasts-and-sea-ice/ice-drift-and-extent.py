import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
# wind along +y; drift to the right of it by al
ta = 0.156
u = 0.1633
D, C = 1025 * 5.5e-3 * u**2, 910 * 2 * 1.4e-4 * u
al = np.arctan2(C, D)
e = np.array([np.sin(al), np.cos(al)])
r = np.array([np.cos(al), -np.sin(al)])
arrow(a, (0, 0), (0, ta), RED)
arrow(a, (0, 0), -D * e, BLUE)
arrow(a, (0, 0), C * r, GREEN)
a.plot([0, 0.19 * e[0]], [0, 0.19 * e[1]], "--", color=INK, lw=1.2)
a.plot(0, 0, "o", color=INK, ms=6)
a.text(-0.008, 0.11, "wind stress", color=RED, ha="right")
a.text(-0.05, -0.12, "water drag", color=BLUE, ha="right")
a.text(0.047, -0.016, "Coriolis force", color=GREEN, va="center")
a.text(0.056, 0.18, "drift direction", va="center")
a.set_xlim(-0.16, 0.17)
a.set_ylim(-0.17, 0.2)
bare(a)
b.barh([1, 0], [14.22 - 3.387, 18 - 3], left=[3.387, 3], height=0.35, color=[BLUE, OCHRE])
b.plot([3.74], [1], "o", color=INK, ms=5)
b.plot([1.9, 16.96], [0, 0], "o", color=INK, ms=5)
b.text(3.75, 1.24, "2020", ha="center", va="bottom")
b.text(1.9, 0.24, "2022", ha="center", va="bottom")
b.text(16.6, 0.24, "2023", ha="center", va="bottom")
b.set_yticks([1, 0], ["Arctic", "Antarctic"])
b.set_xlim(0, 20)
b.set_ylim(-0.5, 1.6)
b.set_xlabel("ice extent (million km²)")
save(fig)
