"""Warming 3.7 / (1.65 - x) K against cloud feedback x; 1.65 = 3.7/3 + 0.42 from a warming of 3 K."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

other = 3.7 / 3 + 0.42
w = lambda x: 3.7 / (other - x)
x = np.linspace(-0.3, 1.05, 100)
print(other, [w(v) for v in (-0.1, 0, 0.42, 0.94)])
fig, ax = plt.subplots(figsize=(6, 3.8))
ax.axvspan(-0.10, 0.94, color=OCHRE, alpha=0.18, lw=0)
ax.plot(x, w(x), color=BLUE)
ax.plot(0.42, w(0.42), "o", color=RED, zorder=5)
for v in (-0.10, 0.94):
    ax.plot([v, v, -0.3], [0, w(v), w(v)], color=INK, lw=1, ls=":")
ax.text(0.45, 2.55, "3.0 K", color=RED)
ax.text(-0.28, 5.33, "5.2 K")
ax.text(-0.28, 2.25, "2.1 K")
ax.text(0.42, 0.4, "assessed range", ha="center", color=OCHRE)
ax.set(xlabel="cloud feedback (W m$^{-2}$ K$^{-1}$)", ylabel="warming (K)", xlim=(-0.3, 1.05), ylim=(0, 6.5))
fig.tight_layout()
save(fig)
