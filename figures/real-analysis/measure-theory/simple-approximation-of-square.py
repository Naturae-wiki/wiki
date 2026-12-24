import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6, 4.2))
x = np.linspace(0, 1, 100)
for m, c, lab in ((8, OCHRE, "$s_3$"), (4, BLUE, "$s_2$")):
    k = np.arange(m + 1)
    e = np.sqrt(k / m)
    ax.stairs(k[:-1] / m, e, color=c, lw=1.8, label=lab, baseline=None)
for y in (0.25, 0.5, 0.75):
    ax.axhline(y, color=INK, lw=0.5, ls=":")
ax.plot(x, x**2, color=RED, label="$x^2$")
ax.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "1/4", "1/2", "3/4", "1"])
ax.set_xticks([0, 0.5, np.sqrt(0.5), np.sqrt(0.75), 1], ["0", "0.5", "0.707", "0.866", "1"])
ax.set_xlim(0, 1)
ax.set_ylim(-0.02, 1)
ax.set_xlabel("$x$")
ax.legend(loc="upper left")
fig.tight_layout()
save(fig)
