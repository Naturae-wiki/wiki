import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (l, r) = plt.subplots(1, 2, figsize=(9, 4))
t = np.linspace(0, 2 * np.pi, 120)


def pol(deg, rad=1.0):
    return rad * np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])


def seg(ax, p, q, color=INK, **kw):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, **kw)


def mark(ax, v, p, q, rad, color):
    """Arc of the angle p-v-q."""
    s = np.arctan2(*(p - v)[::-1])
    e = np.arctan2(*(q - v)[::-1])
    d = (e - s + np.pi) % (2 * np.pi) - np.pi
    w = np.linspace(s, s + d, 25)
    ax.plot(v[0] + rad * np.cos(w), v[1] + rad * np.sin(w), color=color, lw=1.2)
    return v + (rad + 0.17) * np.array([np.cos(s + d / 2), np.sin(s + d / 2)])


l.plot(np.cos(t), np.sin(t), color=INK, lw=1.5)
A, B, O = pol(220), pol(320), np.zeros(2)
P, R = pol(115), pol(40)
seg(l, A, B)
for X, col in ((O, INK), (P, RED), (R, BLUE)):
    seg(l, X, A, col, lw=1.5)
    seg(l, X, B, col, lw=1.5)
for v, s, col, rad in ((O, r"$100^\circ$", INK, 0.17), (P, r"$50^\circ$", RED, 0.25), (R, r"$50^\circ$", BLUE, 0.25)):
    q = mark(l, v, A, B, rad, col)
    l.text(*q, s, color=col, ha="center", va="center", fontsize=10)
l.text(0, 0.06, "$O$", ha="center", va="bottom")
for p, s, col in ((A, "$A$", INK), (B, "$B$", INK), (P, "$P$", RED), (R, "$P'$", BLUE)):
    l.text(*(1.13 * p), s, color=col, ha="center", va="center")
bare(l)

O, rad, P, T = np.array([2., 1.]), 5.0, np.array([9., 2.]), np.array([5., 5.])
r.plot(O[0] + rad * np.cos(t), O[1] + rad * np.sin(t), color=INK, lw=1.5)
X, Y = np.array([2 + np.sqrt(24), 2.]), np.array([2 - np.sqrt(24), 2.])
seg(r, P, Y, BLUE)
seg(r, P, T, RED)
seg(r, O, T, lw=1.2, ls="--")
u, v = (O - T) / 5 * 0.55, (P - T) / 5 * 0.55
r.plot(*np.array([T + u, T + u + v, T + v]).T, color=INK, lw=1)
for p in (O, P, T, X, Y):
    r.plot(*p, "o", color=INK, ms=4)
r.text(O[0], O[1] - 0.3, "$O$", ha="center", va="top")
r.text(P[0] + 0.25, P[1], "$P$", va="center")
r.text(T[0] + 0.15, T[1] + 0.2, "$T$", va="bottom")
r.text(X[0] + 0.15, X[1] - 0.25, "$X$", va="top")
r.text(Y[0] - 0.25, Y[1], "$Y$", ha="right", va="center")
r.text(7.3, 3.9, "5", color=RED)
r.text(3.15, 3.2, "5", ha="right")
bare(r)
save(fig)
