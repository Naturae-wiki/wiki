import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.8, 4.2))
g = np.arange(-2, 2.51, 0.5)
X, Y = np.meshgrid(np.arange(-2, 3.01, 0.5), g)
R2 = X**2 + Y**2
m = R2 > 0.2
X, Y, R2 = X[m], Y[m], R2[m]
ax.quiver(X, Y, -Y / R2, X / R2, color=INK, alpha=0.45, angles="xy", scale_units="xy", scale=4.5, width=0.004)
t = np.linspace(0, 2 * np.pi, 100)


def loop(cx, cy, r, c, s):
    x, y = cx + r * np.cos(t), cy + r * np.sin(t)
    ax.plot(x, y, color=c, lw=2)
    arrow(ax, (x[12], y[12]), (x[14] - x[12], y[14] - y[12]), color=c)
    I = np.trapezoid((-y * -r * np.sin(t) + x * r * np.cos(t)) / (x**2 + y**2), t)
    print(s, I)


loop(0, 0, 1.25, RED, "round the hole")
loop(2.15, 1.4, 0.65, BLUE, "beside the hole")
ax.plot(0, 0, "o", mfc="white", mec=INK, ms=8, mew=1.5)
box = dict(fc="white", ec="none", pad=1.5)
ax.text(-1.25, -1.25, r"$2\pi$", color=RED, fontsize=14, ha="center", va="center", bbox=box)
ax.text(2.15, 1.4, "0", color=BLUE, fontsize=14, ha="center", va="center", bbox=box)
ax.set_xlim(-2.4, 3.2)
ax.set_ylim(-2.3, 2.8)
bare(ax)
save(fig)
