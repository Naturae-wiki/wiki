import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 3.9), layout="constrained", width_ratios=[1.15, 1])
bare(ax)
t = np.linspace(0, 2 * np.pi, 80)
ax.plot(np.cos(t), np.sin(t), color=INK, lw=2)
s = 0.6
ax.plot([-s, s], [0, 0], color=INK, lw=4, solid_capstyle="butt")


def vortex(x, sense, color, ls):
    a = np.linspace(0.3, 2 * np.pi - 0.3, 24)[::sense]
    r = 0.17
    ax.plot(x + r * np.cos(a), r * np.sin(a), color=color, lw=1.6, ls=ls)
    ax.annotate("", xy=(x + r * np.cos(a[-1]), r * np.sin(a[-1])), xytext=(x + r * np.cos(a[-3]), r * np.sin(a[-3])),
                arrowprops=dict(arrowstyle="->", color=color, lw=1.6, shrinkA=0, shrinkB=0))
    ax.plot(x, 0, ".", color=color)


# seen from behind: lift upwards, air between the tips moves down, so the right tip vortex turns anticlockwise
vortex(s, 1, BLUE, "-")
vortex(-s, -1, BLUE, "-")
vortex(1 / s, -1, RED, "--")
vortex(-1 / s, 1, RED, "--")
arrow(ax, (0, 0.12), (0, 0.42), RED)
ax.text(0, 0.62, "upwash", color=RED, ha="center", fontsize=9.5)
ax.text(0, -0.62, "wing and\ntip vortices", color=BLUE, ha="center", fontsize=9.5)
ax.text(1 / s, 0.32, "image", color=RED, ha="center", fontsize=9.5)
ax.text(-1 / s, 0.32, "image", color=RED, ha="center", fontsize=9.5)
ax.set(xlim=(-2.1, 2.1), ylim=(-1.1, 1.1))

T = np.linspace(110, 320, 30)
mu = lambda T: T**1.5 / (T + 110.4)
bx.plot(T, T**-0.5 / mu(T) / (300**-0.5 / mu(300)), color=BLUE)
bx.plot(T, np.sqrt(T / 300), color=RED, ls="--")
bx.axhline(1, color=INK, lw=0.9, ls=":")
bx.plot(300, 1, "o", color=INK, ms=5)
bx.text(165, 2.5, "Reynolds number", color=BLUE)
bx.text(114, 1.1, "dynamic pressure", color=INK)
bx.text(150, 0.38, "power", color=RED)
bx.set(xlim=(110, 320), ylim=(0, 4.2), xticks=[120, 200, 300], yticks=[0, 1, 2, 3, 4], xlabel="gas temperature (K)", ylabel="ratio to value at 300 K")
save(fig)
