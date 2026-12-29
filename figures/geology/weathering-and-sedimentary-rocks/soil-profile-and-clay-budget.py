"""Left: sketch of a soil profile with master horizons O-A-E-B-C-R. Right: clay content against depth for a loess soil,
from a clay budget (topsoil 20 %, subsoil 35 %, parent loess 25 % assumed)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 5.2), gridspec_kw=dict(width_ratios=[1.45, 1], wspace=0.16))
fig.subplots_adjust(left=0.02, right=0.98, top=0.9, bottom=0.12)
H = [("O", 0, .5, "#5a4a3a", "litter, humus"),
     ("A", .5, 2.1, "#8f7a62", "minerals mixed\nwith humus"),
     ("E", 2.1, 3.5, "#efe9dc", "clay, iron or\naluminium lost"),
     ("B", 3.5, 6.0, "#c98f62", "clay and oxides\ngained"),
     ("C", 6.0, 7.8, "#dccfae", "little altered"),
     ("R", 7.8, 9.2, "#b9b6b0", "bedrock")]
rng = np.random.default_rng(3)
for n, t, u, c, s in H:
    a.fill_between([0, 3], -t, -u, facecolor=c, edgecolor=INK, lw=.9)
    y = -(t + u) / 2
    a.text(-.35, y, n, ha="center", va="center", fontsize=14)
    a.text(3.95, y, s, va="center", fontsize=11)
for x, y, w in zip(rng.uniform(.3, 2.7, 9), rng.uniform(-7.5, -6.3, 9), rng.uniform(.12, .3, 9)):
    a.fill(x + w * np.array([-1, -.3, .8, 1, .1]), y + w * np.array([-.4, .7, .6, -.3, -.8]), facecolor="#b9b6b0", edgecolor=INK, lw=.7)
for x in (.7, 1.9):
    a.plot([x, x + .15, x + .05], [-7.8, -8.5, -9.2], color=INK, lw=.8)
for x in (.6, 1.5, 2.4):
    arrow(a, (x, -2.4), (0, -1.9), BLUE, 1.6)
a.set_xlim(-.8, 8.6)
a.set_ylim(-9.4, .7)
a.axis("off")

b.plot([20, 20, 35, 35, 25, 25], [0, .6, .6, .9, .9, 1.3], color=RED, lw=2.2, label="now")
b.plot([25, 25], [0, 1.3], color=INK, lw=1.6, ls="--", label="parent")
b.fill_betweenx([0, .6], 20, 25, facecolor=BLUE, alpha=.2, lw=0)
b.fill_betweenx([.6, .9], 25, 35, facecolor=RED, alpha=.35, lw=0)
b.text(22.5, .3, "lost", ha="center", va="center", fontsize=11)
b.text(30, .75, "gained", ha="center", va="center", fontsize=11)
b.set_xlim(12, 40)
b.set_ylim(1.3, 0)
b.set_xticks([20, 25, 35])
b.set_yticks([0, .6, .9, 1.3])
b.set_xlabel("clay (%)")
b.set_ylabel("depth (m)")
b.legend(frameon=False, fontsize=10, loc="lower right", bbox_to_anchor=(1.03, .02))
save(fig)
