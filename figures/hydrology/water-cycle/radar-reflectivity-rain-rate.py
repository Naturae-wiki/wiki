import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save
# power law Z = a R^b through the two points 35 dBZ -> 6.4 mm/h and 50 dBZ -> 51 mm/h
b = 1.5 * np.log(10) / np.log(51 / 6.4)
a = 1e5 / 51**b


def rate(dbz):
    return (10 ** (dbz / 10) / a) ** (1 / b)


x = np.linspace(15, 55, 41)
fig, ax = plt.subplots(figsize=(6.0, 3.8))
ax.fill_between(x, rate(x - 3), rate(x + 3), color=BLUE, alpha=0.2, lw=0)
ax.semilogy(x, rate(x), color=BLUE, lw=2)
ax.plot([35, 50], [6.4, 51], "o", color=RED)
ax.text(36, 5.4, "35 dBZ, 6.4 mm/h", color=RED, va="top", fontsize=9)
ax.text(49.3, 62, "50 dBZ, 51 mm/h", color=RED, ha="right", va="bottom", fontsize=9)
ax.set_xlim(15, 55)
ax.set_yticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
ax.set_xlabel("reflectivity (dBZ)")
ax.set_ylabel("rain rate $R$ (mm/h)")
save(fig)
