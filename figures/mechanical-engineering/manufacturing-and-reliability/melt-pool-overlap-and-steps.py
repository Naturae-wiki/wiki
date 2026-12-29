"""Left: overlapping melt pools across the scan direction, to scale. Right: steps on two inclined faces."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

W, D, t = 140., 100., 40.
fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.8, 4.6), gridspec_kw=dict(width_ratios=[1.35, 1], wspace=0.08))
def pools(y0, h, n):
    x = -W/2*np.cos(np.linspace(0, np.pi, 17))
    for i in range(n):
        ax.plot(x + i*h, y0 - D*np.sqrt(1 - (2*x/W)**2), color=INK, lw=1.1)
        ax.fill_between(x + i*h, y0 - D*np.sqrt(1 - (2*x/W)**2), y0, color=RED, alpha=0.16, lw=0)
    ax.plot([-80, 475], [y0, y0], color=INK, lw=1.2)
    ax.plot([-80, 475], [y0 - t, y0 - t], color=BLUE, lw=1.2, ls="--")
    ax.annotate("", xy=(0, y0 + 14), xytext=(h, y0 + 14), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text(h/2, y0 + 26, f"$h$ = {h:.0f} µm", ha="center", fontsize=11)
    ax.annotate("", xy=(-88, y0), xytext=(-88, y0 - t), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text(-96, y0 - t/2, "$t$", ha="right", va="center", fontsize=13)
pools(0, 100, 5)
ax.text(480, -60, "fused", fontsize=11, ha="left")
h2 = 138.
pools(-190, h2, 4)
yc = lambda x: D*np.sqrt(np.clip(1 - (2*x/W)**2, 0, 1))
for i in range(3):
    m = (i + 0.5)*h2
    x = np.linspace(-12, 12, 13)
    d = yc(h2/2 - abs(x))                     # depth of the nearer pool
    k = d < t
    ax.fill_between(m + x[k], -190 - t, -190 - d[k], color=INK, lw=0)
ax.annotate("unmelted\npowder", (2.5*h2 + 2, -190 - 36), (480, -262), fontsize=11, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=INK, lw=0.9))
ax.set_xlim(-115, 590)
bare(ax)
for ang, x0, n in ((20, 0, 2), (70, 0, 5)):
    s = 1/np.tan(np.radians(ang))             # step width, layer thickness = 1
    y0 = 0 if ang == 70 else 8
    X, Y = [x0], [y0]
    for i in range(n):
        X += [x0 + i*s, x0 + (i + 1)*s]
        Y += [y0 + i + 1, y0 + i + 1]
    base = 7.0
    bx.fill(X + [base, base], Y + [y0 + n, y0], color=OCHRE, alpha=0.35, ec=INK, lw=1.3)
    bx.plot([x0, x0 + n*s], [y0, y0 + n], color=BLUE, lw=1.8, ls="--")
    for i in range(1, n):
        bx.plot([x0 + i*s, base], [y0 + i, y0 + i], color=INK, lw=0.5)
    bx.text(4.4, y0 + n + 0.35, f"face at {ang}°", ha="center", fontsize=11)
    bx.annotate("", xy=(7.5, y0), xytext=(7.5, y0 + 1), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2, shrinkA=0, shrinkB=0))
    bx.text(7.8, y0 + 0.5, "$t$", va="center", fontsize=13)
bx.set_xlim(-0.3, 8.6)
bx.set_ylim(-0.3, 11)
bare(bx)
save(fig)
