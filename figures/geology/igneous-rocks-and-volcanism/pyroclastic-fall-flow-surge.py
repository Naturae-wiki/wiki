"""How fall, surge and flow deposits cover the same relief (sketch), and thinning of a fall deposit."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

x = np.linspace(0, 10, 41)
g = 2 + 1.1 * np.cos(2 * np.pi * x / 6.7) * (0.6 + 0.04 * x)
g = g - g.min()
fig, axs = plt.subplots(2, 2, figsize=(8.4, 5.4), layout="constrained")
fall = g + 0.35
surge = g + 0.10 + 0.55 * (g.max() - g) / g.max()
flow = np.maximum(g, 0.95)
for ax, top, name, c in ((axs[0, 0], fall, "Fall", OCHRE),
                            (axs[0, 1], flow, "Flow", RED),
                            (axs[1, 0], surge, "Surge", BLUE)):
    ax.fill_between(x, 0 - 0.4, g, color="#d8d0c2", lw=0)
    ax.fill_between(x, g, top, color=c, alpha=0.75, lw=0)
    ax.plot(x, g, color=INK, lw=1)
    ax.plot(x, np.where(top > g, top, np.nan), color=c, lw=1.4)
    ax.set(xlim=(0, 10), ylim=(-0.4, 2.6))
    ax.set_title(name, fontsize=11)
    ax.axis("off")

ax = axs[1, 1]
r = np.array([0, 100])
k = np.log(10) / 50
ax.plot(r, 30 * np.exp(-k * (r - 20)), color=INK, lw=2)
ax.plot([20, 70], [30, 3], "o", color=RED, ms=6)
ax.text(23, 34, "30 cm", fontsize=9.5)
ax.text(73, 3.5, "3 cm", fontsize=9.5)
ax.set_yscale("log")
ax.set(xlim=(0, 100), ylim=(0.5, 120), xlabel="√(area inside contour) (km)", ylabel="Thickness (cm)")
ax.set_yticks([1, 10, 100], ["1", "10", "100"])
ax.set_xticks([0, 50, 100])
ax.minorticks_off()
save(fig)
