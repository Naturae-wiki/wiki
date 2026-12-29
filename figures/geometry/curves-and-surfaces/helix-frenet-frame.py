import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Orthographic view with the helix axis (z) drawn almost horizontally.
d = np.array([0.70, 0.25, 0.67]); d /= np.linalg.norm(d)
e1 = np.array([0, 0, 1.0]) - d[2] * d; e1 /= np.linalg.norm(e1)
e2 = np.cross(d, e1)
proj = lambda p: np.array([np.dot(p, e1), np.dot(p, e2)])

r = lambda t: np.array([3 * np.cos(t), 3 * np.sin(t), 4 * t])
fig, ax = plt.subplots(figsize=(7.2, 3.2))
t = np.linspace(-0.6, 3.1 * np.pi, 170)
c = np.array([proj(r(x)) for x in t])
ax.plot(c[:, 0], c[:, 1], color=INK, lw=1.8)
a = np.array([proj(np.array([0, 0, z])) for z in (-4, 41)])
ax.plot(a[:, 0], a[:, 1], color=INK, lw=0.9, ls="--")
for t0 in (2.6, 7.2):
    T = np.array([-3 * np.sin(t0), 3 * np.cos(t0), 4]) / 5
    N = np.array([-np.cos(t0), -np.sin(t0), 0])
    B = np.cross(T, N)
    p = proj(r(t0))
    for V, col, name in ((T, RED, "$T$"), (N, BLUE, "$N$"), (B, GREEN, "$B$")):
        w = proj(3 * V)
        arrow(ax, p, w, color=col)
        q = p + w + 0.9 * w / np.linalg.norm(w)
        ax.text(q[0], q[1], name, color=col, ha="center", va="center")
    ax.plot(*p, "o", color=INK, ms=4)
ax.set_ylim(-6.5, 6.5)
bare(ax)
save(fig)
