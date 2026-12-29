import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))

from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, save

R = 8.314
fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.2), width_ratios=[1.35, 1])

# Arrhenius line through the two rhyolite values: 1e5 Pa s at 1200 C, 1e8 Pa s at 800 C
T1, T2 = 1473.15, 1073.15
E = R * np.log(1e3) / (1 / T2 - 1 / T1)
t = np.linspace(800, 1200, 9)
a.semilogy(t, 1e5 * np.exp(E / R * (1 / (t + 273.15) - 1 / T1)), color=RED)
a.plot([800, 1200], [1e8, 1e5], "o", color=RED)
a.text(1010, 3.5e6, "rhyolite", color=RED)
a.plot([1200], [3500], "s", color=OCHRE)
a.text(1220, 3000, "andesite", color=OCHRE)
a.fill([1100, 1200, 1200, 1100], [10, 10, 100, 100], color=BLUE, alpha=0.45, lw=0)
a.text(1085, 28, "basalt", color=BLUE, ha="right")
a.plot([1600, 1600], [0.1, 1], color=GREEN, lw=5)
a.text(1580, 0.25, "komatiite", color=GREEN, ha="right")
a.axhline(1e-3, color=INK, lw=1, ls="--")
a.text(790, 1.6e-3, "water, 20 °C", fontsize=9)
a.set(xlim=(760, 1650), ylim=(3e-4, 1e9), xticks=[800, 1000, 1200, 1400, 1600],
      yticks=[1e-3, 1, 1e3, 1e6, 1e9], xlabel="temperature (°C)", ylabel="viscosity (Pa s)")
a.minorticks_off()

p = np.concatenate([np.linspace(0, 0.5, 9), [0.53, 0.555, 0.57, 0.58, 0.585]])
b.semilogy(p, (1 - p / 0.6) ** -1.5, color=INK)
b.semilogy([0, 0.3], [1, 1.75], color=BLUE, ls="--")
b.text(0.31, 1.45, "Einstein", color=BLUE, fontsize=10)
b.axvline(0.6, color=RED, lw=1.2, ls=":")
b.text(0.5, 150, "crystals lock", color=RED, ha="right", fontsize=10)
b.set(xlim=(0, 0.65), ylim=(1, 300), xticks=[0, 0.2, 0.4, 0.6], yticks=[1, 10, 100],
      xlabel="volume fraction of crystals", ylabel="viscosity relative to the melt")
b.set_yticklabels(["1", "10", "100"])
b.minorticks_off()
fig.tight_layout()
save(fig)
