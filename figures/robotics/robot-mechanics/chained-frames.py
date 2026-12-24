import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save


def T(deg, x, y):
    a = np.radians(deg)
    return np.array([[np.cos(a), -np.sin(a), x], [np.sin(a), np.cos(a), y], [0, 0, 1]])


def frame(ax, M, color, name, off):
    o = M[:2, 2]
    for k, lab in enumerate("xy"):
        v = (0.17, 0.10)[k] * M[:2, k]
        arrow(ax, o, v, color=color, lw=2)
        ax.text(*(o + 0.93 * v + (0.035, -0.035)[k] * M[:2, 1 - k] * (-1, 1)[k]), lab, color=color, ha="center", va="center", fontsize=9)
    ax.text(o[0] + off[0], o[1] + off[1], name, color=color, ha="center", va="center", weight="bold")


AB, BC = T(30, 0.50, 0.20), T(90, 0.30, 0)
q = np.array([0.10, 0, 1])
fig, axs = plt.subplots(1, 2, figsize=(9, 4.1))
for ax, M1, M2, names, title in (
        (axs[0], AB, AB @ BC, ("B", "C"), r"$T_{AB}\,T_{BC}$: the real chain"),
        (axs[1], BC, BC @ AB, ("1", "2"), r"$T_{BC}\,T_{AB}$: factors swapped")):
    for s, e in ((np.zeros(2), M1[:2, 2]), (M1[:2, 2], M2[:2, 2])):
        ax.plot([s[0], e[0]], [s[1], e[1]], color=INK, lw=1, ls="--")
    frame(ax, np.eye(3), INK, "A", (-0.04, -0.04))
    frame(ax, M1, BLUE, names[0], (0.02, -0.05))
    frame(ax, M2, RED, names[1], (0.045, -0.03))
    p = M2 @ q
    ax.plot(p[0], p[1], "o", color=INK, ms=6, zorder=5)
    ax.text(p[0] + 0.035, p[1] + 0.02, f"P ({p[0]:.2f}, {p[1]:.2f}) m", va="center", fontsize=9)
    ax.set_title(title, fontsize=11)
    bare(ax); ax.set_xlim(-0.12, 1.02); ax.set_ylim(-0.1, 0.72)
save(fig)
