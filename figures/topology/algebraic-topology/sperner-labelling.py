import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

N = 6
E = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
Q = np.array([0.45, 0.35, 0.20])


def f(x):  # half a cyclic shift of the coordinates, half a constant point
    return 0.5 * np.roll(x, 1) + 0.5 * Q


lab = {}
for i in range(N + 1):
    for j in range(N + 1 - i):
        x = np.array([i, j, N - i - j]) / N
        lab[i, j] = next(k for k in range(3) if x[k] > 0 and f(x)[k] <= x[k] + 1e-12)


def pos(i, j):
    return np.array([i, j, N - i - j]) @ E / N


fig, ax = plt.subplots(figsize=(4.8, 4.3))
complete = 0
for i in range(N):
    for j in range(N - i):
        tris = [[(i, j), (i + 1, j), (i, j + 1)]]
        if i + j < N - 1:
            tris.append([(i + 1, j), (i + 1, j + 1), (i, j + 1)])
        for t in tris:
            full = len({lab[v] for v in t}) == 3
            complete += full
            ax.add_patch(plt.Polygon([pos(*v) for v in t], fc=OCHRE if full else "none",
                                     ec=INK, lw=0.8, alpha=0.55 if full else 0.6))
assert complete % 2 == 1
print("complete", complete)
for v, k in lab.items():
    p = pos(*v)
    ax.plot(*p, "o", ms=13, color=[RED, BLUE, GREEN][k])
    ax.text(p[0], p[1] - 0.003, str(k + 1), color="white", ha="center", va="center", fontsize=9)
x = np.ones(3) / 3
for _ in range(80):
    x = f(x)
print("fixed", x)
ax.plot(*(x @ E), "x", color="black", ms=8, mew=2)
ax.set_xlim(-0.06, 1.06)
ax.set_ylim(-0.06, 0.93)
bare(ax)
save(fig)
