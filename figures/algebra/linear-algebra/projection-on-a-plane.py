import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# oblique drawing: q1 and q2 span the plane, q3 is vertical
E = np.array([[1.0, -0.12], [0.55, 0.5], [0.0, 1.0]])


def P(a, b, c=0.0):
    return np.array([a, b, c]) @ E


fig, ax = plt.subplots(figsize=(6.4, 4.0))
c = np.array([P(-0.4, -0.4), P(3.6, -0.4), P(3.6, 2.4), P(-0.4, 2.4)])
ax.fill(c[:, 0], c[:, 1], color=BLUE, alpha=0.12, lw=0)
v, p, o = P(2.4, 1.3, 2.0), P(2.4, 1.3), P(0, 0)
arrow(ax, o, P(1, 0), BLUE)
arrow(ax, o, P(0, 1), BLUE)
arrow(ax, o, p, OCHRE)
arrow(ax, o, v, INK)
arrow(ax, p, v - p, RED)
d = -np.array([2.4, 1.3]) / np.hypot(2.4, 1.3) * 0.25
r = np.array([P(2.4 + d[0], 1.3 + d[1]), P(2.4 + d[0], 1.3 + d[1], 0.25), P(2.4, 1.3, 0.25)])
ax.plot(r[:, 0], r[:, 1], color=INK, lw=1)
ax.text(0.85, -0.42, r"$\vec q_1$", color=BLUE)
ax.text(0.15, 0.55, r"$\vec q_2$", color=BLUE)
ax.text(1.75, -0.02, r"$\pi_W(\vec v)$", color=OCHRE)
ax.text(1.25, 1.35, r"$\vec v$", color=INK)
ax.text(p[0] + 0.1, 1.4, r"$\vec w=\vec v-\pi_W(\vec v)$", color=RED)
ax.text(4.2, 0.45, r"$W$", color=BLUE)
ax.set_xlim(-0.7, 5.6)
ax.set_ylim(-0.75, 2.6)
bare(ax)
save(fig)
