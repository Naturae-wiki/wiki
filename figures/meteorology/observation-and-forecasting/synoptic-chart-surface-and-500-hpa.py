import re
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Invented surface pressure field (low + troughs along two fronts) and an invented 500 hPa height field.
fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.9))
n = 61
x = np.linspace(-1500, 1500, n)
X, Y = np.meshgrid(x, x * 0.8)
t = np.linspace(0, 1, 60)
cold = np.c_[-560 * t**1.7, -1050 * t]            # from the low towards the south-west
warm = np.c_[950 * t, -330 * t**1.6]              # from the low towards the east


def thin(q, tol=5.0):
    """Ramer-Douglas-Peucker: drop points closer than tol (km) to the simplified line."""
    if len(q) < 3:
        return q
    d = q[-1] - q[0]
    L = np.hypot(*d)
    e = np.hypot(*(q - q[0]).T) if L < 1 else abs(d[0] * (q[:, 1] - q[0, 1]) - d[1] * (q[:, 0] - q[0, 0])) / L
    k = int(np.argmax(e))
    return np.vstack([thin(q[:k + 1], tol)[:-1], thin(q[k:], tol)]) if e[k] > tol else q[[0, -1]]


def lines(ax, F, levels, labels):
    """Contours with labels, redrawn with few points so that the SVG stays small."""
    c = ax.contour(X, Y, F, levels=levels, colors=INK, linewidths=1.1)
    ax.clabel(c, levels=labels, fmt="%d", fontsize=8)
    for path in c.get_paths():
        for q in path.to_polygons(closed_only=False):
            q = thin(np.asarray(q))
            ax.plot(q[:, 0], q[:, 1], color=INK, lw=1.1)
    c.set_visible(False)


def dist(P):
    return np.min(np.hypot(X[..., None] - P[:, 0], Y[..., None] - P[:, 1]), axis=-1)


r = np.hypot(X / 1.15, Y)
p = 1022 - 27 * np.exp(-(r / 700) ** 1.9) + 0.0022 * (X * 0.2 - Y * 0.8)
p = p - 6 * np.exp(-dist(cold) / 210) - 3.5 * np.exp(-dist(warm) / 210)
lines(a, p, np.arange(984, 1040, 4), [996, 1004, 1012, 1020])


def front(P, color, kind):
    a.plot(P[:, 0], P[:, 1], color=color, lw=2.6)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for d in np.arange(130, s[-1] - 60, 190):
        q = np.array([np.interp(d, s, P[:, 0]), np.interp(d, s, P[:, 1])])
        q2 = np.array([np.interp(d + 20, s, P[:, 0]), np.interp(d + 20, s, P[:, 1])])
        u = (q2 - q) / np.hypot(*(q2 - q))
        m = np.array([-u[1], u[0]])               # to the left of the drawing direction
        w = 52
        if kind == "cold":
            a.fill(*np.array([q - w * u, q + w * u, q + 1.7 * w * m]).T, color=color)
        else:
            th = np.linspace(0, np.pi, 14)
            a.fill(*(q[:, None] + w * (np.outer(u, np.cos(th)) + np.outer(m, np.sin(th)))), color=color)


front(cold, BLUE, "cold")
front(warm, RED, "warm")
a.text(-130, 70, "L", fontsize=14, weight="bold", ha="center", color=INK,
       bbox=dict(fc="white", ec="none", pad=1))
for q, lab in [((-950, -640), "A"), ((330, -640), "B"), ((1180, -250), "C")]:
    a.plot(*q, "o", color=INK, ms=5)
    a.text(q[0] + 45, q[1] + 45, lab, fontsize=12, weight="bold", color=INK)
a.set_title("surface: sea-level pressure (hPa)", fontsize=11)
# 500 hPa: gradient towards the north, trough about 500 km west of the surface low
Z = 5520 - 0.20 * Y * 1.0 - 130 * np.exp(-((X + 520) / 520) ** 2) * np.exp(-((Y - 100) / 900) ** 2) + 60 * np.exp(-((X - 800) / 550) ** 2)
lines(b, Z, np.arange(5100, 5900, 60), [5400, 5520, 5640])
b.plot([-520, -520], [-700, 700], color=OCHRE, lw=1.8, ls="--")
b.text(-560, -870, "trough", fontsize=10, color=OCHRE, ha="center", va="center")
b.text(0, -30, "L", fontsize=14, color=INK, ha="center", alpha=0.75)
b.annotate("surface low", (40, 20), (420, 420), fontsize=9, color=INK, arrowprops=dict(arrowstyle="-", lw=0.8, color=INK),
           bbox=dict(fc="white", ec="none", pad=1))
b.set_title("aloft: height of the 500 hPa surface (m)", fontsize=11)
for ax in (a, b):
    ax.set_aspect("equal")
    ax.set_xticks([-1000, 0, 1000]); ax.set_yticks([-1000, 0, 1000])
    ax.set_xlabel("km towards the east")
a.set_ylabel("km towards the north")
fig.tight_layout()
np.set_printoptions(precision=1)
if __name__ == "__main__" and "-v" in sys.argv:
    f = lambda px, py: p[np.argmin(abs(x * 0.8 - py)), np.argmin(abs(x - px))]
    print(p.min(), f(-950, -640), f(330, -640), f(1180, -250))
save(fig)
# Two decimals are enough for coordinates: keeps the SVG small.
svg = Path(__file__).with_suffix(".svg")
short = lambda m: re.sub(r"-?\d+\.\d{3,}", lambda k: f"{float(k[0]):.2f}", m[0])
text = re.sub(r' (?:d|x|y)="[^"]*"|translate\([^)]*\)', short, svg.read_text())
svg.write_text(re.sub(r"\n +", "\n", re.sub(r"\n *<!--.*?-->", "", text)))
