"""Per-phase equivalent circuit of the induction motor, referred to the stator."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, arrow, bare, save

fig, ax = plt.subplots(figsize=(8, 3.0), layout="constrained")


def wire(*p):
    ax.plot(*zip(*p), color=INK, lw=1.5)


def box(x, y, w, h, label, dx=0, dy=0, c=INK, fill="none"):
    ax.add_patch(plt.Rectangle((x - w / 2, y - h / 2), w, h, ec=c, fc=fill, lw=1.5))
    ax.text(x + dx, y + dy, label, ha="center", va="center", color=c)


wire((0, 3), (1.2, 3)); wire((2.2, 3), (2.9, 3)); wire((3.9, 3), (6.6, 3)); wire((7.6, 3), (9.6, 3), (9.6, 2.2))
wire((9.6, 0.8), (9.6, 0), (0, 0)); wire((5.2, 3), (5.2, 2.1)); wire((5.2, 0.9), (5.2, 0))
box(1.7, 3, 1, 0.4, r"$R_1$", dy=0.6)
box(3.4, 3, 1, 0.4, r"$X_1$", dy=0.6, fill="0.75")
box(7.1, 3, 1, 0.4, r"$X_2$", dy=0.6, fill="0.75")
box(5.2, 1.5, 0.4, 1.2, r"$X_m$", dx=0.65, fill="0.75")
box(9.6, 1.5, 0.4, 1.4, r"$R_2/s$", dx=0.8, c=RED)
for y in (0, 3):
    ax.plot(0, y, "o", color=INK, mfc="white")
ax.text(0, 1.5, r"$V_1$", ha="center", va="center")
arrow(ax, (0.3, 3), (0.6, 0), color=BLUE); ax.text(0.6, 3.4, r"$I_1$", color=BLUE, ha="center")
arrow(ax, (5.6, 3), (0.6, 0), color=BLUE); ax.text(5.9, 3.4, r"$I_2$", color=BLUE, ha="center")
ax.plot([5.2, 5.2], [0, 3], "o", color=INK, ms=4)
ax.set(xlim=(-0.6, 11.2), ylim=(-0.3, 4))
bare(ax)
save(fig)
