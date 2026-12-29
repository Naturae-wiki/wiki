import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def meet(p, q, r, s):
    """Intersection of the lines pq and rs, in homogeneous coordinates."""
    h = [np.append(v, 1) for v in (p, q, r, s)]
    x = np.cross(np.cross(h[0], h[1]), np.cross(h[2], h[3]))
    return x[:2] / x[2]


O = np.array([0.0, 0.0])
A, B, C = np.array([2.13, -0.32]), np.array([3.45, 1.17]), np.array([1.55, 3.5])
A1, B1, C1 = 3.04 * A, 2.17 * B, 1.5 * C
P, Q, R = meet(A, B, A1, B1), meet(B, C, B1, C1), meet(C, A, C1, A1)
assert abs(np.linalg.det([np.append(v, 1) for v in (P, Q, R)])) < 1e-9
fig, ax = plt.subplots(figsize=(7, 6))


def line(points, **kw):
    pts = np.array(points)
    d = pts.max(axis=0) - pts.min(axis=0)
    pts = pts[np.argsort(pts[:, np.argmax(d)])]
    ax.plot(pts[[0, -1], 0], pts[[0, -1], 1], **kw)


for X, X1 in ((A, A1), (B, B1), (C, C1)):
    line([O, X, X1], color=INK, lw=0.8)
for X, Y, S in ((A, B, P), (B, C, Q), (C, A, R)):
    line([X, Y, S], color=BLUE, lw=0.8)
for X, Y, S in ((A1, B1, P), (B1, C1, Q), (C1, A1, R)):
    line([X, Y, S], color=OCHRE, lw=0.8)
ax.fill(*np.array([A, B, C]).T, facecolor=BLUE, alpha=0.3, edgecolor=BLUE)
ax.fill(*np.array([A1, B1, C1]).T, facecolor=OCHRE, alpha=0.25, edgecolor=OCHRE)
line([P, Q, R], color=RED, lw=1.8, ls="--")
labels = [("O", O, (-13, 0)), ("A", A, (0, -13)), ("B", B, (5, -13)), ("C", C, (-16, -3)), ("A'", A1, (0, -14)),
          ("B'", B1, (15, 0)), ("C'", C1, (17, 6)), ("P", P, (0, 13)), ("Q", Q, (0, 13)), ("R", R, (0, 13))]
for name, p, off in labels:
    ax.plot(*p, "o", ms=5, color=RED if name in "PQR" else INK)
    ax.annotate(f"${name}$", p, off, textcoords="offset points", ha="center", va="center", fontsize=13)
bare(ax)
save(fig)
