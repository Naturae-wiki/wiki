import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.8, 3.8))
d, z0, us, kap = 2.0, .005, .08, .4
u = lambda z: us / kap * np.log(z / z0)
z = np.geomspace(z0, d, 100)
um = us / kap * (np.log(d / z0) - 1)
ax.plot(u(z), (d - z) / d, color=BLUE)
ax.plot([um, um], [1, 0], color=INK, ls="--", lw=1.4)
ax.text(um - .03, .12, "mean", ha="right")
ax.plot(u(.4 * d), .6, "o", color=RED, label="one point: 0.6")
ax.plot([u(.8 * d), u(.2 * d)], [.2, .8], "s", color=OCHRE, label="two points: 0.2, 0.8")
ax.set(xlabel="velocity (m/s)", ylabel="depth below surface / total depth", xlim=(0, 1.3), ylim=(1, 0))
ax.legend(loc="lower left", fontsize=9, bbox_to_anchor=(0, .3))
q = lambda G: 7.5 * (G - .4) ** 1.7
rng = np.random.default_rng(8)
G = np.array([.6, .7, .8, .9, 1.0, 1.15, 1.3, 1.5, 1.75, 2.0])
bx.plot(q(G) * (1 + rng.normal(0, .04, G.size)), G, "o", color=RED, ms=5, label="gaugings")
g = np.linspace(.4, 2.0, 60)
bx.plot(q(g), g, color=BLUE, label="rating curve")
g = np.linspace(2.0, 2.8, 30)
bx.plot(q(g), g, color=BLUE, ls="--", label="extrapolated")
bx.axhline(.4, color=INK, lw=.8, ls=":")
bx.text(20, .44, "zero flow, $a$ = 0.40 m", fontsize=10)
bx.set(xlabel="discharge (m³/s)", ylabel="stage (m)", xlim=(0, 35), ylim=(.2, 3))
bx.legend(loc="lower right", bbox_to_anchor=(1, .12), fontsize=9)
fig.tight_layout()
save(fig)
