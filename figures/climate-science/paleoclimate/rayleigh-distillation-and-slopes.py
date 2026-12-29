import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.5))
f = np.linspace(1, 0.03, 90)
v = f**0.0117 / 1.0098
a.plot(f, 1000 * (1.0117 * v - 1), color=BLUE); a.plot(f, 1000 * (v - 1), color=RED)
a.text(0.52, 0.5, "precipitation", color=BLUE); a.text(0.72, -20, "vapour", color=RED, ha="center")
a.set_xlim(1, 0); a.set_ylim(-52, 6)
a.set_xlabel("fraction of vapour left, $f$"); a.set_ylabel(r"$\delta^{18}\mathrm{O}$ (‰)")
d = np.array([0, 6])
for s, c, t in ((0.33, RED, "0.33"), (0.67, BLUE, "0.67"), (0.76, GREEN, "0.76")):
    b.plot(d, d / s, color=c); b.text(6.1, 6 / s + {0.67: 0.6, 0.76: -0.6}.get(s, 0), t, color=c, va="center")
b.set_xlim(0, 6.9); b.set_ylim(0, 20)
b.set_xlabel(r"change of $\delta^{18}\mathrm{O}$ (‰)"); b.set_ylabel("inferred change (°C)")
a.text(0.03, 0.05, "(a)", transform=a.transAxes); b.text(0.03, 0.93, "(b)", transform=b.transAxes)
fig.tight_layout()
save(fig)
