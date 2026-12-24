import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.6, 4))
ang = np.radians([210, 330, 90])
P = np.r_[3 * np.c_[np.cos(ang), np.sin(ang)], 0.95 * np.c_[np.cos(ang), np.sin(ang)]]
T = [(0, 1, 3), (1, 4, 3), (1, 2, 4), (2, 5, 4), (2, 0, 5), (0, 3, 5)]
for t in T:
    q = P[list(t)]
    e, f = q[1] - q[0], q[2] - q[0]
    assert e[0] * f[1] - e[1] * f[0] > 0  # counterclockwise
    ax.fill(q[:, 0], q[:, 1], facecolor=OCHRE, alpha=0.15, edgecolor="none")
    for i in range(3):
        ax.plot(*zip(q[i], q[(i + 1) % 3]), color=INK, lw=0.8, zorder=1)
    c = q.mean(axis=0)
    w = np.linspace(0.3, 5.2, 25)
    r = 0.12
    ax.plot(c[0] + r * np.cos(w), c[1] + r * np.sin(w), color=INK, lw=0.9)
    ax.annotate("", xy=(c[0] + r * np.cos(5.6), c[1] + r * np.sin(5.6)), xytext=(c[0] + r * np.cos(5.1), c[1] + r * np.sin(5.1)),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=6))
for tri, col in (((0, 1, 2), RED), ((3, 4, 5), BLUE)):
    for i in range(3):
        p, q = P[tri[i]], P[tri[(i + 1) % 3]]
        ax.plot(*zip(p, q), color=col, lw=2.2)
        arrow(ax, p + 0.45 * (q - p), 0.13 * (q - p), color=col)
for i, p in enumerate(P):
    d = p / np.hypot(*p)
    pos = p + 0.28 * d if i < 3 else p - 0.36 * d
    ax.text(*pos, f"${i}$", ha="center", va="center")
ax.set_xlim(-3.1, 3.1)
ax.set_ylim(-2, 3.5)
bare(ax)
save(fig)
