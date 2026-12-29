import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, c) = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
# left: L1_2 cell in oblique projection
p = lambda x, y, z: (x + 0.42 * y, z + 0.30 * y)
V = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
for i in range(8):
    for j in range(i + 1, 8):
        d = [abs(V[i][q] - V[j][q]) for q in range(3)]
        if sum(d) == 1:
            hid = (V[i][1] == 1 and V[i][0] == 0 and V[i][2] == 0) or (V[j][1] == 1 and V[j][0] == 0 and V[j][2] == 0)
            a.plot(*zip(p(*V[i]), p(*V[j])), color=INK, lw=1, ls=":" if hid else "-", zorder=1)
a.scatter(*zip(*[p(*v) for v in V]), s=330, color=RED, edgecolor=INK, zorder=3)
F = [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]
a.scatter(*zip(*[p(*v) for v in F]), s=150, color="white", edgecolor=BLUE, linewidth=2, zorder=3)
a.scatter([0.0], [-0.32], s=200, color=RED, edgecolor=INK); a.text(0.1, -0.32, "Al (corners)", va="center")
a.scatter([0.78], [-0.32], s=110, color="white", edgecolor=BLUE, linewidth=2); a.text(0.86, -0.32, "Ni (faces)", va="center")
a.set_xlim(-0.2, 1.6); a.set_ylim(-0.45, 1.45); bare(a)
# right: cuboids 450 nm, channels 57 nm
s, h = 450, 450 * (0.7 ** (-1 / 3) - 1)
P = s + h
for i in range(3):
    for j in range(2):
        c.add_patch(plt.Rectangle((i * P, j * P), s, s, facecolor="#dfe6ea", edgecolor=BLUE, lw=1.2))
        c.text(i * P + s / 2, j * P + s * 0.3, "γ′", ha="center", va="center", fontsize=14)
yy = s + h / 2
c.plot([P + 60, 3 * P - h], [yy, yy], ":", color=INK, lw=1)
# dislocation: trailing lines on the channel walls, semicircular head
x0 = 1.45 * P
th = np.linspace(-np.pi / 2, np.pi / 2, 20)
c.plot(np.r_[-40, x0 + h / 2 * np.cos(th), -40], np.r_[s, yy + h / 2 * np.sin(th), s + h], color=RED, lw=2.4)
arrow(c, (x0 + h / 2 + 10, yy), (150, 0), color=RED, lw=1.6)
c.annotate("dislocation in\na γ channel", (x0 + h / 2 + 2, yy + 14), (2.45 * P, 1.75 * P), ha="center", va="center", color=RED,
           arrowprops=dict(arrowstyle="-", color=RED, lw=1))
c.annotate("", (P - h, -60), (0, -60), arrowprops=dict(arrowstyle="<->", color=INK))
c.text(s / 2, -125, "450 nm", ha="center", va="center")
c.text(P - h / 2 + 30, -125, "57 nm", ha="left", va="center")
c.plot([P - h, P - h], [0, -95], color=INK, lw=.8); c.plot([P, P], [0, -95], color=INK, lw=.8)
c.set_xlim(-50, 3 * P); c.set_ylim(-170, 2 * P); bare(c)
save(fig)
