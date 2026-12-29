import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

L1, L2 = 0.40, 0.30  # link lengths, m
DISCS = [(0.42, 0.36, 0.10), (-0.12, 0.55, 0.09), (-0.42, -0.20, 0.10)]  # x, y, radius in m
LIM = np.radians([180, 150])  # joint limits
START, GOAL = np.radians([0.0, 30.0]), np.radians([130.0, 40.0])
ETA, GOAL_BIAS, STEP = np.radians(12), 0.05, np.radians(1)


def dist(ax, ay, bx, by, p):
    """Distance from the point p to the segment a-b."""
    dx, dy = bx - ax, by - ay
    t = np.clip(((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(ax + t * dx - p[0], ay + t * dy - p[1])


def joints(q):
    ex, ey = L1 * np.cos(q[..., 0]), L1 * np.sin(q[..., 0])
    s = q[..., 0] + q[..., 1]
    return ex, ey, ex + L2 * np.cos(s), ey + L2 * np.sin(s)


def margin(q):
    """Smallest distance between the arm and an obstacle; negative in collision."""
    ex, ey, tx, ty = joints(q)
    o = np.zeros_like(ex)
    return np.min([np.minimum(dist(o, o, ex, ey, d), dist(ex, ey, tx, ty, d)) - d[2] for d in DISCS], axis=0)


def segment_free(p, q):
    n = max(2, int(np.ceil(np.linalg.norm(q - p) / STEP)) + 1)
    return (margin(p + np.linspace(0, 1, n)[:, None] * (q - p)) > 0).all()


def rrt(rng):
    nodes, parent = [START], [-1]
    while True:
        q = GOAL if rng.random() < GOAL_BIAS else rng.uniform(-1, 1, 2) * LIM
        a = np.array(nodes)
        d = np.linalg.norm(a - q, axis=1)
        i = int(d.argmin())
        if d[i] < 1e-9:
            continue
        new = q if d[i] <= ETA else a[i] + ETA * (q - a[i]) / d[i]
        if segment_free(a[i], new):
            nodes.append(new)
            parent.append(i)
            if np.linalg.norm(new - GOAL) <= ETA and segment_free(new, GOAL):
                nodes.append(GOAL)
                parent.append(len(nodes) - 2)
                return np.array(nodes), parent


def shorten(p, rng):
    for _ in range(200):
        if len(p) < 3:
            break
        i, j = sorted(rng.choice(len(p), 2, replace=False))
        if j - i > 1 and segment_free(p[i], p[j]):
            p = np.r_[p[:i + 1], p[j:]]
    return p


nodes, parent = rrt(np.random.default_rng(4))
k = [len(nodes) - 1]
while parent[k[-1]] >= 0:
    k.append(parent[k[-1]])
path = nodes[k[::-1]]
smooth = shorten(path, np.random.default_rng(0))
length = lambda p: np.degrees(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
print(len(nodes), "nodes; path", length(path), "deg, shortened", length(smooth), "deg", np.degrees(smooth).round())

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.6), gridspec_kw=dict(width_ratios=[1, 1.35]))
for x, y, r in DISCS:
    a.add_patch(plt.Circle((x, y), r, facecolor=RED, alpha=0.35, edgecolor=RED))
seg = np.linalg.norm(np.diff(smooth, axis=0), axis=1)
s = np.r_[0, np.cumsum(seg)] / seg.sum()
for u in (0.2, 0.4, 0.6, 0.8):
    q = np.array([np.interp(u, s, smooth[:, i]) for i in (0, 1)])
    ex, ey, tx, ty = joints(q)
    a.plot([0, ex, tx], [0, ey, ty], color=INK, lw=1, ls=":")
for q, c, ls, lab, off in ((START, INK, "-", "start", (8, 0)), (GOAL, BLUE, "--", "goal", (-14, -16))):
    ex, ey, tx, ty = joints(q)
    a.plot([0, ex, tx], [0, ey, ty], color=c, lw=3, ls=ls, marker="o", ms=5)
    a.annotate(lab, (tx, ty), xytext=off, textcoords="offset points", color=c)
a.set(xlim=(-0.75, 0.9), ylim=(-0.5, 0.75), xlabel="$x$ (m)", ylabel="$y$ (m)",
      xticks=(-0.5, 0, 0.5), yticks=(-0.4, 0, 0.4))
a.set_aspect("equal")

g1, g2 = np.arange(-180, 181, 10.0), np.arange(-150, 151, 10.0)
Q = np.radians(np.stack(np.meshgrid(g1, g2), axis=-1))
b.contourf(g1, g2, margin(Q), levels=[-9, 0], colors=[RED], alpha=0.35)
lines = np.full((3 * len(nodes), 2), np.nan)
for i, p in enumerate(parent):
    if p >= 0:
        lines[3 * i], lines[3 * i + 1] = nodes[i], nodes[p]
lines = np.degrees(lines)
b.plot(lines[:, 0], lines[:, 1], color=INK, lw=0.7)
b.plot(*np.degrees(path).T, color=BLUE, lw=2.4)
b.plot(*np.degrees(smooth).T, color=RED, lw=2, ls="--")
for q, lab, off in ((START, "start", (9, -3)), (GOAL, "goal", (8, -4))):
    b.plot(*np.degrees(q), "o", color=INK, ms=7)
    b.annotate(lab, np.degrees(q), xytext=off, textcoords="offset points")
b.set(xlim=(-180, 180), ylim=(-150, 150), xticks=(-180, 0, 180), yticks=(-150, 0, 150),
      xlabel=r"$\theta_1$ (°)", ylabel=r"$\theta_2$ (°)")
fig.tight_layout()
save(fig)
