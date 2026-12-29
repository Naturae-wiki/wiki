import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

def naca(t, m, n=26, p=0.4):
    """Closed outline of a NACA four-digit section of unit chord."""
    x = (1 - np.cos(np.linspace(0, np.pi, n))) / 2
    y = 5 * t * (0.2969 * np.sqrt(x) - 0.126 * x - 0.3516 * x**2 + 0.2843 * x**3 - 0.1036 * x**4)
    zc = np.where(x < p, m / p**2 * (2 * p * x - x**2), m / (1 - p)**2 * (1 - 2 * p + 2 * p * x - x**2))
    return np.r_[x[::-1], x[1:]], np.r_[(zc + y)[::-1], (zc - y)[1:]]


def place(ax, xy, chord, deg, le):
    a = np.radians(deg)
    x, y = chord * xy[0], chord * xy[1]
    ax.fill(le[0] + x * np.cos(a) + y * np.sin(a), le[1] - x * np.sin(a) + y * np.cos(a),
            facecolor="#d9d2c5", edgecolor=INK, lw=1.3)


fig, axs = plt.subplots(3, 1, figsize=(6.4, 7.4), layout="constrained", height_ratios=[0.55, 0.9, 2])
for ax in axs[:2]:
    bare(ax)
    ax.set_xlim(-0.2, 1.35)
place(axs[0], naca(0.13, 0.02), 1.0, 0, (0, 0))
axs[0].set_ylim(-0.09, 0.14)
axs[0].text(1.05, 0.0, "retracted")
ax = axs[1]
place(ax, naca(0.15, 0.03), 0.86, 0, (0.05, 0))
place(ax, naca(0.16, 0.08), 0.17, -32, (-0.125, -0.105))
place(ax, naca(0.13, 0.04), 0.34, 35, (0.885, -0.035))
ax.text(-0.17, 0.05, "slat", ha="center")
ax.text(1.1, -0.03, "slotted flap")
ax.text(0.45, -0.115, "main element", ha="center")
ax.set_ylim(-0.26, 0.13)

# Model lift curves: slope 0.09 per degree near zero, then a parabola through the maximum.
ax = axs[2]
for a0, amax, cmax, color, ls, name, pos in (
        (-2, 16, 1.5, INK, "-", "retracted", (12, 1.0)),
        (-12, 14, 2.2, BLUE, "--", "flap", (15.5, 1.8)),
        (-12, 21, 2.7, RED, "-.", "flap and slat", (8.5, 2.75))):
    d = 2 * (amax - a0 - cmax / 0.09)  # the straight part ends d degrees before the maximum
    a = np.r_[a0, np.linspace(amax - d, amax + 3.5, 25)]
    c = np.where(a < amax - d, 0.09 * (a - a0), cmax - 0.045 / d * (amax - a)**2)
    ax.plot(a, c, color=color, ls=ls)
    ax.plot(amax, cmax, "o", color=color, ms=5)
    ax.text(*pos, name, color=color)
ax.set(xlim=(-13, 27), ylim=(0, 3), xlabel=r"angle of attack $\alpha$ (degrees)", ylabel=r"lift coefficient $C_L$")
save(fig)
