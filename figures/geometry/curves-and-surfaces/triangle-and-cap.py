import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.8, 3.7), gridspec_kw={"width_ratios": [1, 1.25]})

# orthographic view of the unit sphere
az, el = np.radians(38), np.radians(28)
right = np.array([-np.sin(az), np.cos(az), 0])
eye = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
up = np.cross(eye, right)
proj = lambda P: (P @ right, P @ up)
c = np.linspace(0, 2 * np.pi, 120)
ax.plot(np.cos(c), np.sin(c), color=INK, lw=1.2)
I = np.eye(3)
t = np.linspace(0, np.pi / 2, 40)[:, None]
arcs = [np.cos(t) * I[i] + np.sin(t) * I[(i + 1) % 3] for i in range(3)]
ax.fill(*proj(np.vstack(arcs)), color=RED, alpha=0.18, lw=0)
for A in arcs:
    ax.plot(*proj(A), color=RED)
d = 0.17
s = np.linspace(0, d, 8)
for i in range(3):  # right-angle marks drawn on the sphere
    u, v = I[(i + 1) % 3], I[(i + 2) % 3]
    m = np.vstack([I[i] + d * u + k * v for k in s] + [I[i] + k * u + d * v for k in s[::-1]])
    m /= np.linalg.norm(m, axis=1)[:, None]
    ax.plot(*proj(m), color=INK, lw=1)
bare(ax)

b = np.linspace(0, np.pi, 100)
curv, bd = 1 - np.cos(b), np.cos(b)  # in units of 2 pi
deg = np.degrees(b)
bx.axhline(0, color=INK, lw=0.6)
bx.plot(deg, curv + bd, color=INK, ls="--", lw=1.2)
bx.plot(deg, curv, color=RED)
bx.plot(deg, bd, color=BLUE)
bx.text(105, 1.6, "curvature", color=RED, ha="right")
bx.text(118, -0.72, "boundary", color=BLUE, ha="right")
bx.text(8, 1.07, "sum", color=INK)
bx.set_xticks([0, 60, 90, 120, 180])
bx.set_yticks([-1, 0, 1, 2], [r"$-2\pi$", "0", r"$2\pi$", r"$4\pi$"])
bx.set_xlabel(r"angular radius $\beta$ (degrees)")
save(fig)
