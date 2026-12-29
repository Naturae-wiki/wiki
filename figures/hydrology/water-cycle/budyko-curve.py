import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

phi = np.linspace(0.01, 3, 120)


def fu(x, w):
    return 1 + x - (1 + x**w) ** (1 / w)


budyko = np.sqrt(phi * np.tanh(1 / phi) * (1 - np.exp(-phi)))
fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.plot([0, 1], [0, 1], "--", color=RED, lw=1.4)
ax.plot([1, 3], [1, 1], "--", color=BLUE, lw=1.4)
ax.plot(phi, budyko, color=INK, lw=2.2, label="Budyko")
for w, c in [(1.8, OCHRE), (2.6, GREEN), (4.0, BLUE)]:
    ax.plot(phi, fu(phi, w), color=c, lw=1.3, label=rf"Fu, $\omega={w}$")
ax.plot(720 / 900, 562 / 900, "o", color=RED, ms=6)
ax.text(0.38, 0.55, "energy limit", color=RED, rotation=52, ha="center", va="center", fontsize=9)
ax.text(2.0, 1.03, "water limit", color=BLUE, ha="center", va="bottom", fontsize=9)
ax.set_xlim(0, 3)
ax.set_ylim(0, 1.15)
ax.set_xlabel(r"aridity index $\phi=E_p/P$")
ax.set_ylabel(r"evaporative index $ET/P$")
ax.legend(loc="lower right", frameon=False, fontsize=9)
save(fig)
