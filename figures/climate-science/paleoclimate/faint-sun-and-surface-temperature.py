import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

ago = np.linspace(4.6, 0, 80)
L = 1 / (1 + 0.4 * ago / 4.6)
T = 288.3 * L**0.25
x0 = ((288.3 / 273.15)**4 - 1) / 0.4 * 4.6
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.6))
a.plot(ago, L, color=OCHRE)
a.set(xlabel="billion years ago", ylabel=r"luminosity $L/L_0$", xlim=(4.6, 0), ylim=(0.6, 1.05))
a.text(0.0, 1.03, "a", transform=a.transAxes, weight="bold")
b.plot(ago, T - 273.15, color=RED)
b.axhline(0, color=BLUE, ls="--", lw=1.2)
b.plot(x0, 0, "o", color=INK)
b.fill_between(ago, T - 273.15, 0, where=ago >= x0, color=BLUE, alpha=0.15, lw=0)
b.text(1.75, -1.8, "freezing point", color=BLUE, fontsize=10)
b.text(x0 + 0.1, 1.0, f"{x0:.1f}", ha="right", fontsize=10)
b.set(xlabel="billion years ago", ylabel="model mean temperature (°C)", xlim=(4.6, 0), ylim=(-12, 17))
b.text(0.0, 1.03, "b", transform=b.transAxes, weight="bold")
fig.tight_layout()
save(fig)
