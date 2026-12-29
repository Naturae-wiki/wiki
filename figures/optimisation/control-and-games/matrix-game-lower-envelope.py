import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[3, -1], [-2, 1]])
p = np.array([0, 3 / 7, 1])
c1, c2 = (A[0, j] * p + A[1, j] * (1 - p) for j in (0, 1))
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(p, np.minimum(c1, c2), color=OCHRE, lw=7, alpha=0.45, solid_joinstyle="round")
ax.plot(p, c1, color=RED)
ax.plot(p, c2, color=BLUE)
ax.plot([p[1]], [c1[1]], "o", color=INK, ms=7, zorder=5)
ax.plot([p[1], p[1]], [-2.3, c1[1]], color=INK, lw=0.8, ls=":")
ax.text(0.45, -0.75, "value 1/7", ha="left")
ax.text(0.74, 2.05, "column 1", color=RED, ha="right")
ax.text(0.05, 1.1, "column 2", color=BLUE)
ax.text(0.2, -1.45, "guarantee", color=OCHRE)
ax.axhline(0, color=INK, lw=0.6)
ax.set(xlim=(0, 1), ylim=(-2.3, 3.2), xlabel="probability $p$ of row 1", ylabel="expected payment",
       xticks=[0, 3 / 7, 1])
ax.set_xticklabels(["0", "3/7", "1"])
save(fig)
