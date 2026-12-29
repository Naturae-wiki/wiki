import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# two-band formula through the observed 45 % (1 m), 16 % (10 m), 1 % (100 m)
k2 = np.log(16) / 90
A2 = 0.16 * np.exp(10 * k2)
k1 = np.log((1 - A2) / (0.45 - A2 * np.exp(-k2)))
z = np.concatenate([np.linspace(0, 8, 60), np.linspace(8.5, 120, 60)])
f = (1 - A2) * np.exp(-k1 * z) + A2 * np.exp(-k2 * z)

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4.3))
a.plot(100 * f, z, color=BLUE)
z1 = np.array([0, 7.5])
a.plot(100 * 0.45 ** z1, z1, color=RED, ls="--")
a.plot([45, 16, 1], [1, 10, 100], "o", color=INK)
a.text(20, 45, "two bands", color=BLUE, ha="left")
a.text(0.5, 14, "one band", color=RED, ha="left")
a.set_xlim(0.3, 130)
a.set_ylim(120, 0)
a.set_xlabel("solar energy left (%)")

z = np.linspace(0, 240, 50)
b.plot(100 * np.exp(-np.log(100) / 200 * z), z, color=BLUE)
b.plot(100 * np.exp(-np.log(100) / 15 * z), z, color=GREEN)
b.plot([1, 1], [0, 240], color=INK, lw=1, ls=":")
b.plot([1, 1], [200, 15], "o", color=INK)
b.text(13, 135, "clear,\n$K=0.023$ m$^{-1}$", color=BLUE)
b.text(1.4, 45, "murky,\n$K=0.31$ m$^{-1}$", color=GREEN)
b.text(0.92, 130, "1 %", ha="right")
b.set_xlim(0.3, 130)
b.set_ylim(240, 0)
b.set_xlabel("photosynthetic light left (%)")
for ax in (a, b):
    ax.set_xscale("log")
    ax.set_xticks([1, 10, 100], ["1", "10", "100"])
    ax.set_ylabel("depth (m)")
fig.tight_layout()
save(fig)
