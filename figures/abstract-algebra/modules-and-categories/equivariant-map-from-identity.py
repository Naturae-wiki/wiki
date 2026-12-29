import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

step = {"p": "q", "q": "p", "r": "r"}
G = {g: (np.cos(np.pi / 2 - g * np.pi / 2), np.sin(np.pi / 2 - g * np.pi / 2)) for g in range(4)}
F = {"p": (4.3, .9), "q": (4.3, -.4), "r": (4.3, -1.3)}
GREY = "#8d867c"
fig, ax = plt.subplots(figsize=(6.4, 3.4))


def link(s, t, color, rad, lw=1.4, ls="-"):
    ax.annotate("", xy=t, xytext=s, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls, shrinkA=11,
                                                    shrinkB=11, connectionstyle=f"arc3,rad={rad}"))


for g in range(4):
    link(G[g], G[(g + 1) % 4], GREY, -.25)
link(F["p"], F["q"], GREY, -.45)
link(F["q"], F["p"], GREY, -.45)
image = "p"
for g in range(4):
    link(G[g], F[image], RED if g == 0 else BLUE, {0: -.12, 1: 0, 2: .12, 3: .16}[g], 2 if g == 0 else 1.3,
         "-" if g == 0 else "--")
    image = step[image]
for pts in (G, F):
    for name, (x, y) in pts.items():
        ax.plot(x, y, "o", ms=20, mfc="white", mec=INK, mew=1.2, zorder=3)
        ax.text(x, y, f"${name}$", ha="center", va="center", zorder=4)
ax.text(0, 1.65, r"$\mathbb{Z}/4$", ha="center")
ax.text(4.3, 1.65, "$F$", ha="center")
bare(ax)
ax.set_xlim(-1.5, 5.3)
ax.set_ylim(-1.7, 2)
save(fig)
