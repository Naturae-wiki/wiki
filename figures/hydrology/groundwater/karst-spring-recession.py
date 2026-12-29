import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

t = np.linspace(0, 80, 81)               # days
fast, slow = 4.0 * np.exp(-0.25 * t), 1.0 * np.exp(-0.010 * t)   # m3/s
fig, ax = plt.subplots(figsize=(6, 3.8))
ax.plot(t, fast + slow, color=BLUE, lw=2.6, label="spring")
m = fast > 0.08
ax.plot(t[m], fast[m], color=RED, ls="--", label="fast store (conduits)")
ax.plot(t, slow, color=OCHRE, ls="--", label="slow store (fractures, matrix)")
ax.set_yscale("log")
ax.set_ylim(0.1, 7)
ax.set_yticks([0.1, 0.2, 0.5, 1, 2, 5], ["0.1", "0.2", "0.5", "1", "2", "5"])
ax.minorticks_off()
ax.set_xlim(0, 80)
ax.set_xlabel("time since the peak (days)")
ax.set_ylabel(r"discharge (m$^3$/s)")
ax.legend(loc="upper right")
save(fig)
