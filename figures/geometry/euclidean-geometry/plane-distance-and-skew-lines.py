import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 4.8))


def pr(p):
    """Parallel projection seen from azimuth 75, elevation 20 degrees."""
    az, el = np.radians(75), np.radians(20)
    x, y, z = p
    return np.array([-x * np.sin(az) + y * np.cos(az),
                     z * np.cos(el) - (x * np.cos(az) + y * np.sin(az)) * np.sin(el)])


def seg(p, q, color=INK, **kw):
    ax.plot(*np.array([pr(p), pr(q)]).T, color=color, **kw)


O, A, B, C = map(np.array, ((0., 0, 0), (1., 0, 0), (0, 2., 0), (0, 0, 3.)))
n = np.cross(B - A, C - A)
H = n * 6 / 49
K = np.array([0.8, 0.4, 0])
assert abs(n @ H - 6) < 1e-9 and np.linalg.norm(np.cross(K - A, B - A)) < 1e-9
ax.fill(*np.array([pr(A), pr(B), pr(C)]).T, color=BLUE, alpha=0.15, lw=0)
for e, s, k in ((np.array([1.9, 0, 0]), "$x$", 1), (np.array([0, 2.7, 0]), "$y$", 1), (np.array([0, 0, 3.6]), "$z$", 1)):
    arrow(ax, pr(O), pr(e), lw=1)
    ax.text(*(pr(e) * 1.06), s, ha="center", va="center")
for p, q in ((A, B), (B, C), (C, A)):
    seg(p, q, BLUE)
seg(O, H, RED, lw=2.4)
seg(O, K, GREEN, lw=2.4)
arrow(ax, pr(H), pr(H + n / 7) - pr(H), color=RED, lw=1.2)
for p in (O, A, B, C, H, K):
    ax.plot(*pr(p), "o", color=INK, ms=4)
for p, s, dx, dy, c in ((O, "$O$", 0.13, 0.1, INK), (A, "$A$", -0.08, -0.15, INK), (B, "$B$", 0.15, 0.05, INK),
                        (C, "$C$", 0.17, 0.05, INK), (H, "$H$", 0.03, 0.17, RED), (K, "$K$", 0.05, -0.15, GREEN),
                        (H + n / 7, r"$\vec n$", 0.0, 0.17, RED)):
    ax.text(*(pr(p) + [dx, dy]), s, color=c, ha="center", va="center")
ax.set_xlim(-2.1, 1.0)
ax.set_ylim(-1.05, 3.65)
bare(ax)
save(fig)
