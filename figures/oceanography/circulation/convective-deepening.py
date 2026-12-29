"""Non-penetrative convective deepening h = sqrt(2Bt)/N (deep-water-formation)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

B = 9.81 * 9.0e-5 * 300 / (1028 * 3990)
d = np.linspace(0, 1, 60) ** 2 * 90
fig, ax = plt.subplots(figsize=(6.6, 4))
ax.axhspan(1000, 2000, color=OCHRE, alpha=0.18, lw=0)
for N, c, s in ((5e-4, BLUE, "5"), (1e-3, INK, "10"), (2e-3, RED, "20")):
    h = np.sqrt(2 * B * d * 86400) / N
    ax.plot(d, h, color=c, lw=2.2)
    ax.text(91.5, h[-1], rf"$N={s}\times10^{{-4}}$ rad/s", color=c, va="center")
ax.text(3, 1900, "observed, Labrador Sea", va="center")
ax.set(xlim=(0, 90), ylim=(2200, 0), xlabel="days of cooling", ylabel="mixed-layer depth, m")
fig.tight_layout()
save(fig)
