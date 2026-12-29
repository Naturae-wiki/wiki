import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

A = np.array([[1, 1], [1, 2], [1, 0], [-1, 0], [0, -1]], float)
b, c = np.array([4, 6, 3, 0, 0], float), np.array([-3.0, -2.0])


def centre(x, t):
    phi = lambda z: t * c @ z - np.log(b - A @ z).sum() if (b - A @ z > 0).all() else np.inf
    for _ in range(200):
        s = b - A @ x
        g, H = t * c + A.T @ (1 / s), A.T @ np.diag(s**-2) @ A
        d = -np.linalg.solve(H, g)
        if -g @ d < 1e-16:
            break
        a = 1.0
        while -g @ d > 0.01 and phi(x + a * d) > phi(x) + 0.25 * a * g @ d:
            a /= 2
        x = x + a * d
    return x


x, path = np.array([1.0, 1.0]), []
for t in np.concatenate([[1e-6], np.logspace(-2, 4, 60)]):
    x = centre(x, t)
    path.append(x)
path = np.array(path)
fig, ax = plt.subplots(figsize=(5.2, 4.4))
P = np.array([[0, 0], [3, 0], [3, 1], [2, 2], [0, 3]])
ax.fill(*P.T, facecolor=OCHRE, alpha=0.15)
ax.plot(*np.vstack([P, P[:1]]).T, color=INK, lw=1.5)
ax.plot(*path.T, color=RED, lw=2.4)
ax.plot(*path[0], "o", color=BLUE)
ax.text(path[0][0], path[0][1] - 0.2, "analytic centre", ha="center", color=BLUE)
for t, dx, dy in ((1, -0.05, 0.13), (10, -0.2, -0.24)):
    q = centre(np.array([1.0, 1.0]), t)
    ax.plot(*q, "o", color=RED, ms=5)
    ax.text(q[0] + dx, q[1] + dy, f"$t={t}$", ha="center")
ax.plot(3, 1, "s", color=INK, ms=6)
ax.text(3.08, 1, "optimum", va="center")
ax.set_xlim(-0.1, 3.9)
ax.set_ylim(-0.1, 3.2)
ax.set_aspect("equal")
ax.set_xlabel("$x_1$")
ax.set_ylabel("$x_2$")
save(fig)
