import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Orthographic view of the unit sphere from longitude 38 degrees, latitude 25 degrees.
lon, lat = np.radians(38), np.radians(25)
view = np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])
right = np.array([-np.sin(lon), np.cos(lon), 0])
up = np.cross(view, right)


def project(p):
    return np.array([p @ right, p @ up]), p @ view


def great(u, v, t):
    return np.outer(np.cos(t), u) + np.outer(np.sin(t), v)


ex, ey, ez = np.eye(3)
fig, ax = plt.subplots(figsize=(5, 5))
t = np.linspace(0, 2 * np.pi, 121)
ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.4)
for u, v in ((ex, ey), (ex, ez), (ey, ez)):
    q, depth = project(great(u, v, t))
    ax.plot(*np.where(depth >= 0, q, np.nan), color=INK, lw=1)
    ax.plot(*np.where(depth <= 0, q, np.nan), color=INK, lw=0.8, ls=":")
s = np.linspace(0, np.pi / 2, 31)
edge = np.vstack([great(ez, ex, s), great(ex, ey, s), great(ey, ez, s)])
q, _ = project(edge)
ax.fill(*q, facecolor=BLUE, alpha=0.3, edgecolor=BLUE, lw=2.2)
for u, v, w in ((ez, ex, ey), (ex, ey, ez), (ey, ez, ex)):
    e = 0.13
    c = np.array([u + e * v, u + e * v + e * w, u + e * w])
    c /= np.linalg.norm(c, axis=1)[:, None]
    ax.plot(*project(c)[0], color=RED, lw=1.5)
for name, u, off in (("pole", ez, (0, -28)), ("0°", ex, (-8, -14)), ("90°", ey, (-22, -20))):
    p, _ = project(u)
    ax.plot(*p, "o", color=RED, ms=5)
    ax.annotate(name, p, off, textcoords="offset points", ha="center", va="center")
bare(ax)
save(fig)
