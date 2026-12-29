"""Mean transports at 26 N, April 2004 - November 2024 (atlantic-meridional-overturning-circulation).

Values: Petit et al. (2026), ESSD preprint, doi 10.5194/essd-2026-922.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

names = ["Florida\nCurrent", "Ekman", "upper\nmid-ocean", "overturning"]
m = [31.66, 3.48, -17.88, 17.10]
s = [2.16, 2.04, 2.80, 3.15]
fig, ax = plt.subplots(figsize=(6.6, 3.9))
ax.bar(range(4), m, 0.55, color=[RED, OCHRE, BLUE, INK], alpha=0.8, yerr=s,
       error_kw=dict(ecolor=INK, lw=1.4, capsize=4))
for i, (v, e) in enumerate(zip(m, s)):
    ax.text(i + 0.33, v / 2 if abs(v) > 5 else v, f"{v:.1f}".replace("-", "\u2212"), va="center")
ax.axhline(0, color=INK, lw=0.8)
ax.set(xticks=range(4), xlim=(-0.5, 3.8), ylim=(-24, 38), ylabel="northward transport, Sv")
ax.set_xticklabels(names)
fig.tight_layout()
save(fig)
