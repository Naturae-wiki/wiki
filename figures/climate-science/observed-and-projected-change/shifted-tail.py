import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

z, d = 1.2816, 0.70
x = np.linspace(-3.4, 4.2, 120)
g = lambda u: np.exp(-u**2 / 2) / np.sqrt(2 * np.pi)
fig, ax = plt.subplots(figsize=(6.6, 3.7))
t = np.linspace(z, 4.2, 50)
ax.fill_between(t, g(t - d), color=RED, alpha=0.3, lw=0)
ax.fill_between(t, g(t), color=BLUE, alpha=0.6, lw=0)
ax.plot(x, g(x), color=BLUE)
ax.plot(x, g(x - d), color=RED)
ax.axvline(z, ymax=0.93, color=INK, ls="--", lw=1)
ax.text(-1.2, 0.29, "before", color=BLUE, ha="right")
ax.text(1.45, 0.35, "after", color=RED)
ax.annotate("28%", (1.95, 0.12), (2.7, 0.2), color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
ax.annotate("10%", (1.55, 0.05), (3.1, 0.1), color=BLUE, arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8))
ax.set_xlabel("annual maximum temperature (standard deviations from the old mean)")
ax.set_ylabel("probability density")
ax.set_ylim(0, 0.45)
ax.set_xlim(-3.4, 4.2)
fig.tight_layout()
save(fig)
