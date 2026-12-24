import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# orthographic projection of z = 1 - x^2 - y^2, polar parameters u = radius, v = angle
az, el = np.radians(-60), np.radians(28)
e1 = np.array([-np.sin(az), np.cos(az), 0])
e2 = np.array([-np.sin(el) * np.cos(az), -np.sin(el) * np.sin(az), np.cos(el)])
P = lambda p: (np.dot(p, e1), np.dot(p, e2))
S = lambda u, v: np.array([u * np.cos(v), u * np.sin(v), 1 - u**2])
fig, ax = plt.subplots(figsize=(5.6, 4.4))
vs = np.radians(np.arange(-150, 31, 15))  # the half facing the viewer
for v in vs:
    q = np.array([P(S(u, v)) for u in np.linspace(0, 1, 16)])
    ax.plot(q[:, 0], q[:, 1], color=BLUE, lw=0.8, alpha=0.7)
for u in (0.2, 0.4, 0.6, 0.8, 1.0):
    q = np.array([P(S(u, v)) for v in np.linspace(vs[0], vs[-1], 40)])
    ax.plot(q[:, 0], q[:, 1], color=BLUE, lw=0.8, alpha=0.7)
u0, u1, v0, v1 = 0.6, 0.8, np.radians(-105), np.radians(-90)
edge = [S(u, v0) for u in np.linspace(u0, u1, 6)] + [S(u1, v) for v in np.linspace(v0, v1, 6)] \
    + [S(u, v1) for u in np.linspace(u1, u0, 6)] + [S(u0, v) for v in np.linspace(v1, v0, 6)]
q = np.array([P(p) for p in edge])
ax.fill(q[:, 0], q[:, 1], color=OCHRE, alpha=0.7, lw=0)
p0 = S(u0, v0)
ru = np.array([np.cos(v0), np.sin(v0), -2 * u0])
rv = np.array([-u0 * np.sin(v0), u0 * np.cos(v0), 0])
N = np.cross(ru, rv)
o = P(p0)
for w, k, col, lab, off in ((ru, 0.42, RED, r"$\vec r_u$", (-0.13, -0.04)), (rv, 0.75, GREEN, r"$\vec r_v$", (0.03, 0.0)),
                            (N, 0.75, INK, r"$\vec N = \vec r_u \times \vec r_v$", (-0.42, 0.05))):
    d = P(k * w)
    arrow(ax, o, d, color=col)
    ax.text(o[0] + d[0] + off[0], o[1] + d[1] + off[1], lab, color=col)
ax.set_xlim(-1.15, 1.35)
ax.set_ylim(-0.55, 1.15)
bare(ax)
save(fig)
