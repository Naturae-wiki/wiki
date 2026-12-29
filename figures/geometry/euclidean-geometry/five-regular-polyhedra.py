import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

g = (1 + 5**0.5) / 2
S = (1, -1)
tet = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
cube = [(a, b, c) for a in S for b in S for c in S]
octa = [tuple(s * (i == k) for i in range(3)) for k in range(3) for s in S]
ico = [tuple(np.roll([0, a, b * g], k)) for a in S for b in S for k in range(3)]
dod = cube + [tuple(np.roll([0, a / g, b * g], k)) for a in S for b in S for k in range(3)]


def faces(P):
    """Supporting planes through triples of vertices, each with its set of vertices."""
    out = {}
    n = len(P)
    for i in range(n):
        for j in range(i):
            for k in range(j):
                m = np.cross(P[j] - P[i], P[k] - P[i])
                if np.linalg.norm(m) < 1e-9:
                    continue
                d = P @ m - P[i] @ m
                if d.max() > 1e-9 and d.min() < -1e-9:
                    continue
                if d.max() > 1e-9:
                    m = -m
                out[frozenset(np.flatnonzero(abs(d) < 1e-9).tolist())] = m
    return out


def rot(a, b):
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    return np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]]) @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]])


fig, axs = plt.subplots(1, 5, figsize=(10, 2.7))
data = [(tet, "tetrahedron\n$\\{3,3\\}$", OCHRE, (0.35, 0.3), 6), (cube, "cube\n$\\{4,3\\}$", BLUE, (0.5, 0.4), 12),
        (octa, "octahedron\n$\\{3,4\\}$", BLUE, (0.4, 0.3), 12), (dod, "dodecahedron\n$\\{5,3\\}$", RED, (0.25, 0.2), 30),
        (ico, "icosahedron\n$\\{3,5\\}$", RED, (0.25, 0.2), 30)]
for ax, (P, name, col, (a, b), E) in zip(axs, data):
    P = np.array(P, float)
    P = P @ rot(a, b).T / np.linalg.norm(P[0])  # the viewer looks along the third axis
    F = faces(P)
    edges = {}
    for f, m in F.items():
        for h in F:
            if len(f & h) == 2:
                edges[f & h] = edges.get(f & h, False) or m[2] > 0
        if m[2] > 0:
            idx = list(f)
            Q = P[idx, :2] - P[idx, :2].mean(0)
            q = P[idx][np.argsort(np.arctan2(Q[:, 1], Q[:, 0]))]
            ax.fill(q[:, 0], q[:, 1], color=col, alpha=0.12 + 0.28 * (1 - m[2] / np.linalg.norm(m)), lw=0)
    assert len(edges) == E and len(P) - E + len(F) == 2
    for e, front in edges.items():
        i, j = e
        ax.plot(P[[i, j], 0], P[[i, j], 1], color=INK if front else "0.6", lw=1.5 if front else 0.8,
                ls="-" if front else "--", zorder=3 if front else 1)
    ax.set(xlim=(-1.08, 1.08), ylim=(-1.6, 1.08))
    ax.text(0, -1.6, name, ha="center", va="bottom", fontsize=10)
    bare(ax)
save(fig)
