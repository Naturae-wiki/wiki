import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Vertices of 0<=u1<=1, .4u1<=u2<=1-.4u1, .4u2<=u3<=1-.4u2, by choice of lower/upper face
def vertex(bits):
    u, prev = [], 0.0
    for k in bits:
        prev = 1 - 0.4 * prev if k else 0.4 * prev
        u.append(prev)
    return np.array(u)


def flat(u):  # oblique projection, u3 vertical
    return np.array([2.3 * u[0] + 1.15 * u[1], 0.25 * u[1] + 0.06 * u[0] + 2.3 * u[2]])


bits = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
order = sorted(bits, key=lambda v: vertex(v)[2])
assert all(sum(p != q for p, q in zip(v, w)) == 1 for v, w in zip(order, order[1:]))
fig, ax = plt.subplots(figsize=(5.4, 4.4))
for v in bits:
    for w in bits:
        if v < w and sum(p != q for p, q in zip(v, w)) == 1:
            P, Q = flat(vertex(v)), flat(vertex(w))
            ax.plot([P[0], Q[0]], [P[1], Q[1]], color=INK, lw=1, alpha=0.6)
pts = [flat(vertex(v)) for v in order]
assert all(Q[1] > P[1] for P, Q in zip(pts, pts[1:]))  # the drawing climbs too
for P, Q in zip(pts, pts[1:]):
    arrow(ax, P, Q - P, color=RED, lw=2.2)
mid = np.mean(pts, axis=0)
for k, P in enumerate(pts):
    ax.plot(*P, "o", color=INK, ms=4)
    right = P[0] > mid[0]
    ax.text(P[0] + (0.12 if right else -0.12), P[1] + {4: -0.12, 6: 0.1}.get(k, 0), str(k), ha="left" if right else "right", va="center", fontsize=13)
arrow(ax, (-0.75, 0.3), (0, 1.5), lw=1.2)
ax.text(-0.75, 1.9, "$u_3$", ha="center", va="bottom")
ax.set_xlim(-1.0, 3.3)
ax.set_ylim(-0.4, 2.7)
bare(ax)
save(fig)
