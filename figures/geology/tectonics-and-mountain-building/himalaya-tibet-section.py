import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Schematic south-north section through the Himalaya and southern Tibet. Vertical positions are a sketch.
fig, ax = plt.subplots(figsize=(8.4, 3.9))
# surface, main thrust (top of the Indian crust), Moho
sx = [0, 26, 30, 38, 44, 50, 58, 62, 100]
sy = [0, 0, 1, 2, 4, 6.5, 5, 4.4, 4.4]
tx = [26, 34, 46, 54, 64, 80, 90]
ty = [0, -8, -13, -22, -30, -34, -35]
mx = [0, 20, 36, 52, 66, 84, 100]
my = [-30, -31, -36, -49, -56, -58, -58]
ax.fill(sx[:2] + tx[1:] + [90] + mx[::-1][1:], sy[:2] + ty[1:] + [-58] + my[::-1][1:], color=BLUE, alpha=.22, lw=0)
ax.fill([26] + sx[2:7] + [58, 60, 64] + tx[:4][::-1], [0] + sy[2:7] + [5, -14, -30] + ty[:4][::-1], color=OCHRE, alpha=.28, lw=0)
ax.fill([58, 62, 100, 100, 90, 90, 80, 64, 60], [5, 4.4, 4.4, -58, -58, -35, -34, -30, -14], color=RED, alpha=.16, lw=0)
ax.plot(sx, sy, color=INK, lw=1.6)
ax.plot(mx, my, color=INK, lw=1.6, ls="--")
ax.plot(tx, ty, color=INK, lw=2.4)
ax.plot([33, 36, 40], [1.4, -5, -10.5], color=INK, lw=1.6)
ax.plot([41, 44.5, 49], [3, -6, -16.2], color=INK, lw=1.6)
ax.plot([51, 54, 57.5], [6.3, -6, -14], color=GREEN, lw=1.8, ls="-.")
ax.plot([58, 60, 64], [5, -14, -30], color=RED, lw=3)
for x, y, s, dx in ((26, 0, "MFT", -3), (33, 1.4, "MBT", -2), (41, 3, "MCT", -3), (51, 6.3, "STD", 1), (58, 5, "suture", 5)):
    ax.plot([x, x + dx], [y + .8, 11.5], color=INK, lw=.7)
    ax.text(x + dx, 12.5, s, ha="center", fontsize=10)
ax.text(12, -16, "Indian crust", ha="center")
ax.text(83, -14, "crust of Tibet", ha="center")
ax.text(76, -47, "Indian crust", ha="center")
ax.text(20, -47, "mantle", ha="center")
ax.text(3, -27.5, "Moho", fontsize=10)
ax.text(1, 3, "S", fontsize=12); ax.text(97, 7.5, "N", fontsize=12)
arrow(ax, (6, -22), (14, 0), color=BLUE)
ax.plot([90, 90], [-35, -58], color=INK, lw=1.2, ls=':')
ax.text(94.5, -48, '?', ha='center', fontsize=14)
bare(ax)
ax.set_xlim(-1, 101); ax.set_ylim(-62, 17)
ax.set_aspect(.62)
save(fig)
