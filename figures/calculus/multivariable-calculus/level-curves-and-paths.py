import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.9))
t = np.linspace(0, 2 * np.pi, 120)
for c, col in ((1, BLUE), (4, GREEN), (9, RED)):
    r = np.sqrt(c)
    a.plot(r * np.cos(t), r / 2 * np.sin(t), color=col)
    a.text(0, r / 2 + 0.08, str(c), color=col, ha="center", va="bottom")
a.set(xlim=(-3.4, 3.4), ylim=(-3.4, 3.4), xlabel="$x$", ylabel="$y$", aspect="equal")

# xy/(x^2+y^2) = m/(1+m^2) on the line of slope m
for m, col in ((0, INK), (1 / 3, BLUE), (1, RED), (3, BLUE), (-1, GREEN)):
    u = np.array([1, m]) / np.hypot(1, m)
    v = m / (1 + m**2)
    for s in (1, -1):
        b.plot([0.12 * s * u[0], 2.6 * s * u[0]], [0.12 * s * u[1], 2.6 * s * u[1]], color=col)
        b.text(3.05 * s * u[0], 3.05 * s * u[1], f"{v:.1g}".replace("-", "\u2212"), color=col, ha="center", va="center")
b.plot(0, 0, "o", mfc="white", mec=INK)
b.set(xlim=(-3.4, 3.4), ylim=(-3.4, 3.4), xlabel="$x$", ylabel="$y$", aspect="equal")
fig.tight_layout()
save(fig)
