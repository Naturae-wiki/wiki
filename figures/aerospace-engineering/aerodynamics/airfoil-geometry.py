import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

def naca4(m, p, t, n=50):
    """Upper and lower surface and mean line of a NACA four-digit section, chord 1."""
    x = (1 - np.cos(np.linspace(0, np.pi, n))) / 2
    yt = 5 * t * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2 + 0.2843 * x**3 - 0.1036 * x**4)
    yc = np.where(x < p, m / p**2 * (2 * p * x - x**2), m / (1 - p) ** 2 * (1 - 2 * p + 2 * p * x - x**2))
    s = np.arctan(np.where(x < p, 2 * m / p**2 * (p - x), 2 * m / (1 - p) ** 2 * (p - x)))
    return x, yc, (x - yt * np.sin(s), yc + yt * np.cos(s)), (x + yt * np.sin(s), yc - yt * np.cos(s))


AL = np.radians(12)
ROT = np.array([[np.cos(AL), np.sin(AL)], [-np.sin(AL), np.cos(AL)]])
x, yc, up, lo = naca4(0.04, 0.4, 0.15)
fig, ax = plt.subplots(figsize=(7.6, 3.9), layout="constrained")
bare(ax)
rot = lambda q: ROT @ (np.array(q) - np.array([[0.25], [0]]))
U, W = rot(up), rot(lo)
ax.fill(np.r_[U[0], W[0][::-1]], np.r_[U[1], W[1][::-1]], color=BLUE, alpha=0.13, lw=0)
ax.plot(*U, color=INK, lw=1.8)
ax.plot(*W, color=INK, lw=1.8)
ax.plot(*rot((x, yc)), color=RED, lw=1.4, ls="--")
ch = rot(([-0.42, 1.0], [0, 0]))
ax.plot(*ch, color=INK, lw=1, ls="-.")
le = rot(([0], [0]))[:, 0]
te = rot(([1], [0]))[:, 0]
# free stream and angle of attack, measured at the leading edge
ax.plot([le[0] - 0.42, le[0]], [le[1]] * 2, color=INK, lw=0.8, ls=":")
th = np.linspace(np.pi - AL, np.pi, 10)
ax.plot(le[0] + 0.33 * np.cos(th), le[1] + 0.33 * np.sin(th), color=INK, lw=1)
ax.text(le[0] - 0.36, le[1] + 0.03, r"$\alpha$", ha="right", va="center")
arrow(ax, (le[0] - 0.62, le[1] - 0.12), (0.28, 0), color=BLUE)
ax.text(le[0] - 0.62, le[1] - 0.17, r"free stream $V$", va="top")
# forces at the quarter chord
arrow(ax, (0, 0), (0, 0.42), color=RED)
ax.text(0.02, 0.4, "lift", va="center")
arrow(ax, (0, 0), (0.2, 0), color=RED)
ax.annotate("drag", (0.12, 0), xytext=(0.15, 0.2), arrowprops=dict(arrowstyle="-", lw=0.7, color=INK))
ax.plot(0, 0, "o", color=INK, ms=5)
ax.text(0, -0.13, "quarter-chord point", ha="center", va="top")
ax.plot([0, 0], [-0.125, -0.02], color=INK, lw=0.7)
m = rot(([0.62], [np.interp(0.62, x, yc)]))[:, 0]
ax.annotate("mean camber line", m, xytext=(0.45, 0.2), ha="left", arrowprops=dict(arrowstyle="-", lw=0.7, color=INK))
c = rot(([0.72], [0]))[:, 0]
ax.annotate("chord line", c, xytext=(0.3, -0.3), ha="left", arrowprops=dict(arrowstyle="-", lw=0.7, color=INK))
ax.text(te[0] + 0.02, te[1], "trailing\nedge", va="center")
ax.text(le[0] - 0.02, le[1] + 0.17, "leading edge", ha="center")
ax.plot([le[0], le[0]], [le[1] + 0.02, le[1] + 0.16], color=INK, lw=0.7)
ax.set(xlim=(-0.92, 0.95), ylim=(-0.4, 0.47))
save(fig)
