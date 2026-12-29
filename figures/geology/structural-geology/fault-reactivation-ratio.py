"""Stress ratio needed to slip on an existing plane, against its angle to the largest stress."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(6.4, 3.6))
mu = .6
th = np.radians(np.r_[np.linspace(3, 15, 13), np.linspace(18, 45, 10), np.linspace(47, 57, 13)])
ax.plot(np.degrees(th), (1 + mu / np.tan(th)) / (1 - mu * np.tan(th)), color=RED)
ax.axvline(90 - np.degrees(np.arctan(mu)), color=INK, ls="--", lw=1)
ax.plot(29.5, 3.12, "o", color=INK)
ax.annotate("easiest slip: 29.5°, ratio 3.12", (29.5, 3.12), (29.5, 6.6), ha="center", fontsize=9.5, arrowprops=dict(arrowstyle="-", lw=.7))
ax.text(60, 6.6, "frictional lock-up\nbeyond 59°", fontsize=9.5)
ax.set(xlabel=r"angle between the fault and $\sigma_1$ (degrees)", ylabel=r"ratio $\sigma_1'/\sigma_3'$ needed for slip", xlim=(0, 90), ylim=(0, 12), xticks=[0, 15, 30, 45, 60, 75, 90], yticks=[1, 4, 8, 12])
fig.tight_layout()
save(fig)
