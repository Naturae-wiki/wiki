import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

X = np.array([[0.90, 0.20], [-1.20, 0.30]])
y = np.array([0.95, -1.10])
V = np.linalg.inv(X.T @ np.diag([1 / 0.1**2, 1 / 0.3**2]) @ X)
beta = np.linalg.solve(X, y)
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.6), constrained_layout=True)
p = np.linspace(0, 2 * np.pi, 120)
E = beta[:, None] + 2 * np.linalg.cholesky(V) @ np.array([np.cos(p), np.sin(p)])
a.fill(E[0], E[1], color=BLUE, alpha=0.2, lw=0)
a.plot(E[0], E[1], color=BLUE)
a.plot(*beta, "o", color=BLUE)
g = np.linspace(0.55, 1.4, 2)
a.plot(g, (0.95 - 0.9 * g) / 0.2, color=OCHRE, ls="--", lw=1.2)
a.text(0.33, 1.75, "troposphere\nonly", color=OCHRE, fontsize=8, ha="center")
a.axhline(0, color=INK, lw=0.7)
a.axvline(0, color=INK, lw=0.7)
a.set(xlabel="scaling factor, greenhouse gases", ylabel="scaling factor, Sun", xlim=(-0.15, 1.6), ylim=(-1.6, 2.4))
a.set_title("(a)", loc="left", fontsize=10)
names = ["observed", "human", "solar + volcanic", "internal"]
lo, hi = [0.9, 0.8, -0.1, -0.2], [1.2, 1.3, 0.1, 0.2]
for i, (l, h, c) in enumerate(zip(lo, hi, [INK, RED, OCHRE, GREEN])):
    b.plot([l, h], [3 - i] * 2, color=c, lw=9, solid_capstyle="butt")
b.plot(1.07, 2, "o", color="white", ms=5)
b.axvline(0, color=INK, lw=0.7)
b.set_yticks([3, 2, 1, 0], names)
b.set(xlabel="change, 1850–1900 to 2010–2019 (°C)", xlim=(-0.4, 1.5), ylim=(-0.6, 3.6))
b.set_title("(b)", loc="left", fontsize=10)
save(fig)
