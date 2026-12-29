"""Tresca hexagon and von Mises ellipse for plane stress, with the loading line of the worked shaft."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

sY, s, t = 355, 79.577, 47.746
R = np.hypot(s / 2, t)
p1, p2 = s / 2 + R, s / 2 - R
nT, nM = sY / (p1 - p2), sY / np.sqrt(p1**2 - p1 * p2 + p2**2)

fig, ax = plt.subplots(figsize=(6.4, 6.0))
q = np.linspace(0, 2 * np.pi, 91)
u, v = np.sqrt(2) * np.cos(q), np.sqrt(2 / 3) * np.sin(q)
ax.plot((u - v) / np.sqrt(2), (u + v) / np.sqrt(2), color=BLUE, lw=2)
ax.plot([1, 1, 0, -1, -1, 0, 1], [0, 1, 1, 0, -1, -1, 0], color=RED, lw=1.8, ls="--")
ax.axhline(0, color=INK, lw=0.8); ax.axvline(0, color=INK, lw=0.8)
ax.plot([0, 0.8], [0, -0.8], color=INK, lw=1, ls=":")
ax.text(0.83, -0.83, "pure shear", va="center", ha="left")
k = 1 / np.sqrt(3)
ax.plot([0.5, k], [-0.5, -k], "o", color=INK, ms=5)
a, b = p1 / sY, p2 / sY
ax.plot([0, nM * a], [0, nM * b], color=INK, lw=1.3)
ax.plot(a, b, "s", color=INK, ms=7)
ax.plot(nT * a, nT * b, "D", color=RED, ms=7); ax.plot(nM * a, nM * b, "o", color=BLUE, ms=7)
ax.text(a + 0.07, b - 0.13, "shaft", ha="center", va="center")
ax.annotate("Tresca\n$n$ = %.2f" % nT, (nT * a, nT * b), (0.2, -0.52), color=RED, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
ax.annotate("von Mises\n$n$ = %.2f" % nM, (nM * a, nM * b), (1.2, -0.42), color=BLUE, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
ax.text(-0.42, 0.93, "von Mises", color=BLUE, ha="right")
ax.text(-0.42, 0.42, "Tresca", color=RED, ha="left", va="center")
ax.set_xlim(-1.3, 1.45); ax.set_ylim(-1.3, 1.3); ax.set_aspect("equal")
ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1])
ax.set_xlabel(r"$\sigma_a/\sigma_Y$"); ax.set_ylabel(r"$\sigma_b/\sigma_Y$")
fig.tight_layout()
save(fig)
