"""Triangle OAP, sector OAP and triangle OAT for an angle h (0.85 rad) in the unit circle."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

h = 0.85
c, s, T = np.cos(h), np.sin(h), np.tan(h)
fig, ax = plt.subplots(figsize=(5.6, 5.0))
a = np.linspace(0, h, 50)
ax.fill([0, 1, 1], [0, 0, T], color=OCHRE, alpha=.25, lw=0)
ax.fill(np.r_[0, np.cos(a)], np.r_[0, np.sin(a)], color=BLUE, alpha=.3, lw=0)
ax.fill([0, 1, c], [0, 0, s], color=RED, alpha=.35, lw=0)
b = np.linspace(-0.12, np.pi / 2, 90)
ax.plot(np.cos(b), np.sin(b), color=INK, lw=1.2)
ax.plot([0, 1, 1, 0], [0, 0, T, 0], color=INK, lw=1.6)
ax.plot([1, c], [0, s], color=RED, lw=1.6)
ax.plot([c, c], [0, s], color=INK, lw=1.1, ls="--")
q = np.linspace(0, h, 25)
ax.plot(.17 * np.cos(q), .17 * np.sin(q), color=INK, lw=1.1)
ax.text(.21 * np.cos(h / 2), .21 * np.sin(h / 2), "$h$", va="center", fontsize=13)
for x, y, t, ha, va in ((-.03, -.02, "$O$", "right", "top"), (1.03, -.02, "$A$", "left", "top"),
                        (c + .005, s + .06, "$P$", "center", "bottom"), (1.03, T, "$T$", "left", "center"),
                        (1.03, T / 2, r"$\tan h$", "left", "center"), (c - .02, s * .32, r"$\sin h$", "right", "center"),
                        (.5, -.03, "$1$", "center", "top")):
    ax.text(x, y, t, ha=ha, va=va, fontsize=13)
for p in ((0, 0), (1, 0), (c, s), (1, T)):
    ax.plot(*p, "o", color=INK, ms=5)
ax.set_xlim(-.12, 1.3); ax.set_ylim(-.15, 1.22)
bare(ax)
save(fig)
