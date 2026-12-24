"""Left: the three orientation angles. Right: true and eccentric anomaly, to scale for the worked example."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save

rad = np.radians
fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.9))

# --- left: orthographic view of the equatorial plane and an orbit
Om, inc, w, e = rad(50), rad(40), rad(65), 0.31
az, el = rad(20), rad(24)
right = np.array([-np.sin(az), np.cos(az), 0])
up = np.array([-np.sin(el) * np.cos(az), -np.sin(el) * np.sin(az), np.cos(el)])


def proj(p):
    p = np.asarray(p)
    return p @ right, p @ up


def rot3(t):
    return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])


Q = rot3(Om) @ np.array([[1, 0, 0], [0, np.cos(inc), -np.sin(inc)], [0, np.sin(inc), np.cos(inc)]])


def eq(r, t):
    return np.stack([r * np.cos(t), r * np.sin(t), 0 * t], -1)


def orb(r, u):
    return eq(r, u) @ Q.T


def rad_orb(u):
    return 1.0 / (1 + e * np.cos(u - w))


t = np.linspace(0, 2 * np.pi, 61)
ax.fill(*proj(eq(1.35, t)), color=BLUE, alpha=0.10, lw=0)
ax.plot(*proj(eq(1.35, t)), color=BLUE, lw=1)
u1, u2 = np.linspace(0, np.pi, 31), np.linspace(np.pi, 2 * np.pi, 31)
ax.plot(*proj(orb(rad_orb(u1), u1)), color=RED, lw=2)
ax.plot(*proj(orb(rad_orb(u2), u2)), color=RED, lw=1.6, ls="--")
O = np.zeros(3)


def ray(p, **k):
    x, y = proj(np.array([O, p]))
    ax.plot(x, y, **k)


def vec(p, **k):
    ax.annotate("", xy=proj(p), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", shrinkA=0, shrinkB=0, **k))


def put(p, s, dx=0, dy=0, **k):
    x, y = proj(p)
    ax.text(x + dx, y + dy, s, ha="center", va="center", **k)


vec([1.75, 0, 0], color=INK, lw=1.3)
put([1.75, 0, 0], "$x$ (vernal equinox)", 0.3, -0.11)
vec([0, 0, 1.25], color=INK, lw=1.3)
put([0, 0, 1.25], "$z$ (north)", 0, 0.09)
N = orb(1.5, np.array(0.0))
ray(N, color=INK, lw=1.2, ls=":")
put(N, "ascending\nnode", 0.27, -0.1)
P = orb(rad_orb(w), np.array(w))
vec(P, color=RED, lw=1.3)
ax.plot(*proj(P), "o", color=RED, ms=6)
put(P, "periapsis", 0.36, 0.1, color=RED)
s = np.linspace(0, Om, 20)
ax.plot(*proj(eq(0.62, s)), color=INK, lw=1.5)
put(eq(0.98, np.array(Om / 2)), r"$\Omega$", fontsize=14)
s = np.linspace(0, w, 20)
ax.plot(*proj(orb(0.42, s)), color=RED, lw=1.5)
put(orb(0.55, np.array(w * 0.5)), r"$\omega$", fontsize=14, color=RED)
# inclination at the node: between the two planes, perpendicular to the node line
n0 = orb(rad_orb(0), np.array(0.0))
m = np.array([-np.sin(Om), np.cos(Om), 0])
s = np.linspace(0, inc, 12)
arc = n0 + 0.42 * (np.cos(s)[:, None] * m + np.sin(s)[:, None] * np.array([0, 0, 1]))
ax.plot(*proj(np.array([n0, arc[0] + 0.1 * m])), color=BLUE, lw=1)
ax.plot(*proj(np.array([n0, n0 + (arc[-1] - n0) * 1.2])), color=RED, lw=1)
ax.plot(*proj(arc), color=GREEN, lw=1.8)
q = n0 + 0.55 * (np.cos(inc / 2) * m + np.sin(inc / 2) * np.array([0, 0, 1]))
put(q, "$i$", fontsize=14, color=GREEN)
ax.plot(0, 0, "o", color=INK, ms=8)
ax.set_xlim(-1.5, 1.6)
ax.set_ylim(-1.15, 1.4)
bare(ax)
ax.set_title("Orientation in space")

# --- right: anomalies, unit semi-major axis
e = 0.31161
E = rad(137.83)
b = np.sqrt(1 - e * e)
bx.plot(np.cos(t), np.sin(t), color=INK, lw=1, ls="--")
bx.plot(np.cos(t), b * np.sin(t), color=RED, lw=2)
s = np.linspace(0, E, 60)
bx.fill(np.r_[e, np.cos(s)], np.r_[0, b * np.sin(s)], color=RED, alpha=0.14, lw=0)
X = np.cos(E)
S, C = (X, b * np.sin(E)), (X, np.sin(E))
bx.plot([-1, 1], [0, 0], color=INK, lw=0.8)
bx.plot([0, X], [0, C[1]], color=BLUE, lw=1.4)
bx.plot([e, X], [0, S[1]], color=RED, lw=1.4)
bx.plot([X, X], [0, C[1]], color=INK, lw=1, ls=":")
bx.plot(0, 0, "+", color=INK, ms=9)
bx.plot(e, 0, "o", color=INK, ms=8)
bx.plot(*S, "o", color=RED, ms=7)
bx.plot(*C, "s", color=BLUE, ms=5)
th = np.arctan2(S[1], X - e)
s = np.linspace(0, th, 30)
bx.plot(e + 0.2 * np.cos(s), 0.2 * np.sin(s), color=RED, lw=1.4)
bx.text(e + 0.18, 0.24, r"$\theta$", color=RED, fontsize=14, ha="center")
s = np.linspace(0, E, 30)
bx.plot(0.16 * np.cos(s), 0.16 * np.sin(s), color=BLUE, lw=1.4)
bx.text(-0.02, 0.25, "$E$", color=BLUE, fontsize=14, ha="center")
bx.text(-0.02, -0.15, "centre", ha="right")
bx.text(e - 0.02, -0.15, "focus", ha="left")
bx.text(1.04, 0, "periapsis", va="center")
bx.text(-1.04, 0, "apoapsis", va="center", ha="right")
bx.text(S[0] - 0.24, S[1] + 0.12, "satellite", ha="right", color=RED)
bx.text(0.0, -1.1, "auxiliary circle, radius $a$", ha="center")
bx.set_xlim(-1.5, 1.5)
bx.set_ylim(-1.2, 1.1)
bare(bx)
bx.set_title("Position in the orbit")
save(fig)
