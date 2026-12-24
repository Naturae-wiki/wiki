import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

p = np.array([1, 0.5])
J = np.array([[2, -1], [1, 2]])
L = 0.5
s = np.linspace(0, L, 25)
z = np.zeros_like(s)
sides = [(s, z), (z + L, s), (s[::-1], z + L), (z, s[::-1])]
h = np.hstack([np.array(q) for q in sides])
x, y = p[0] + h[0], p[1] + h[1]
lin = np.array([0.75, 1])[:, None] + J @ h

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.9))
a.fill(x, y, color=BLUE, alpha=0.15)
a.plot(x, y, color=BLUE)
a.plot(*p, "o", color=INK)
a.text(p[0] - 0.05, p[1] - 0.05, "$p$", ha="right", va="top")
a.set(xlim=(0.6, 1.9), ylim=(0.2, 1.5), xlabel="$x$", ylabel="$y$", aspect="equal")
b.fill(x**2 - y**2, 2 * x * y, color=BLUE, alpha=0.15)
b.plot(x**2 - y**2, 2 * x * y, color=BLUE)
b.plot(lin[0], lin[1], "--", color=RED)
b.plot(0.75, 1, "o", color=INK)
b.text(0.7, 0.93, "$f(p)$", ha="right", va="top")
b.text(1.95, 2.0, "exact", color=BLUE)
b.text(0.15, 2.35, "linear", color=RED, ha="right")
b.set(xlim=(-0.6, 2.7), ylim=(0.4, 3.4), xlabel="$u$", ylabel="$v$", aspect="equal")
fig.tight_layout()
save(fig)
