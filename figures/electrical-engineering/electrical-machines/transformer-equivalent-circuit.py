"""Equivalent circuit of a transformer referred to the primary."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(9, 3.6))
w = dict(color=INK, lw=1.5)
TOP, BOT = 4, 0


def res(x, label, y=TOP):
    ax.add_patch(plt.Rectangle((x, y - 0.22), 1.1, 0.44, fc="white", ec=INK, lw=1.5, zorder=3))
    ax.text(x + 0.55, y + 0.45, label, ha="center")


def coil(x, label, y=TOP):
    t = np.linspace(0, np.pi, 15)
    for k in range(4):
        ax.plot(x + 0.15 + 0.3*k - 0.15*np.cos(t), y + 0.24*np.sin(t), **w)
    ax.text(x + 0.6, y + 0.45, label, ha="center")


ax.plot([0, 1], [TOP]*2, **w); res(1, "$R_1$"); ax.plot([2.1, 2.6], [TOP]*2, **w); coil(2.6, r"$\mathrm{j}X_1$")
ax.plot([3.8, 7.4], [TOP]*2, **w); coil(7.4, r"$\mathrm{j}a^2X_2$"); ax.plot([8.6, 9.1], [TOP]*2, **w); res(9.1, "$a^2R_2$")
ax.plot([10.2, 12], [TOP]*2, **w); ax.plot([0, 12], [BOT]*2, **w)
# shunt branch
ax.plot([5.5, 5.5], [TOP, 3.1], **w); ax.plot([4.8, 6.2], [3.1]*2, **w); ax.plot([4.8, 6.2], [0.7]*2, **w)
ax.plot([5.5, 5.5], [0.7, BOT], **w)
ax.plot([4.8, 4.8], [3.1, 0.7], **w)
ax.add_patch(plt.Rectangle((4.58, 1.35), 0.44, 1.1, fc="white", ec=INK, lw=1.5, zorder=3))
ax.text(4.4, 1.9, "$R_c$", ha="right", va="center")
ax.plot([6.2, 6.2], [3.1, 2.5], **w); ax.plot([6.2, 6.2], [1.3, 0.7], **w)
t = np.linspace(0, np.pi, 15)
for k in range(4):
    ax.plot(6.2 + 0.24*np.sin(t), 2.35 - 0.3*k + 0.15*np.cos(t), **w)
ax.text(6.6, 1.9, r"$\mathrm{j}X_m$", va="center")
ax.plot([5.5, 5.5], [TOP, BOT], "o", color=INK, ms=4)
for x in (0, 12):
    ax.plot([x, x], [TOP, BOT], "o", mfc="white", mec=INK, ms=6, zorder=4)
arrow(ax, (0.2, TOP), (0.6, 0), color=RED); ax.text(0.5, 4.35, "$I_1$", color=RED, ha="center")
arrow(ax, (10.7, TOP), (0.7, 0), color=RED); ax.text(11.1, 4.35, "$I_2/a$", color=RED, ha="center")
arrow(ax, (5.5, 3.95), (0, -0.7), color=RED); ax.text(5.7, 3.45, "$I_0$", color=RED)
for x, s in ((0, "$V_1$"), (12, "$aV_2$")):
    ax.text(x, 2, s, color=BLUE, ha="center", va="center")
    ax.text(x, 3.4, "+", color=BLUE, ha="center", va="center"); ax.text(x, 0.6, "\u2212", color=BLUE, ha="center", va="center")
ax.set_xlim(-0.6, 12.8); ax.set_ylim(-0.4, 4.9); bare(ax)
save(fig)
