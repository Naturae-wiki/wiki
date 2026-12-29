import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# fluxes in 10^3 km^3 per year; the net transport and the runoff follow by difference
Eo, Po, Pl, total = 434, 398, 107, 505
El = total - Eo
net, runoff = Eo - Po, Pl - El
assert net == runoff

fig, ax = plt.subplots(figsize=(7.2, 4.2))
bare(ax)


def box(x, y, w, h, c, name, vol):
    ax.add_patch(plt.Rectangle((x, y), w, h, fc=c, ec=c, alpha=0.18, lw=0))
    ax.add_patch(plt.Rectangle((x, y), w, h, fc="none", ec=c, lw=1.4))
    ax.text(x + w / 2, y + h / 2, name + "\n" + vol, ha="center", va="center", fontsize=9.5)


box(0, 4.4, 10, 1.1, INK, "Atmosphere", "12 900")
box(0, 0, 4.6, 1.3, BLUE, "Ocean", "1 338 000 000")
box(6.2, 0, 3.8, 1.3, GREEN, "Land", "ice 24 100 000, groundwater 23 400 000")
ax.texts[-1].set_text("Land\nice 24 100 000\ngroundwater 23 400 000")

for x, y0, y1, c, s in [(1.0, 1.4, 4.3, RED, f"evaporation\n{Eo}"), (3.1, 4.3, 1.4, BLUE, f"precipitation\n{Po}"),
                        (6.7, 1.4, 4.3, RED, f"evapotransp.\n{El}"), (8.6, 4.3, 1.4, BLUE, f"precipitation\n{Pl}")]:
    arrow(ax, (x, y0), (0, y1 - y0), color=c)
    ax.text(x + 0.12, 2.85, s, color=c, fontsize=9, va="center")
arrow(ax, (3.9, 4.65), (2.6, 0), color=OCHRE)
ax.texts[0].set_position((1.6, 4.95))
ax.text(5.2, 4.98, f"net vapour transport {net}", color=OCHRE, fontsize=9, ha="center", va="center")
arrow(ax, (6.15, 0.55), (-1.5, 0), color=BLUE)
ax.text(5.4, 0.85, f"runoff\n{runoff}", color=BLUE, fontsize=9, ha="center", va="bottom")
ax.set_xlim(-0.1, 10.1)
ax.set_ylim(-0.1, 5.6)
save(fig)
