"""Thickness of a pile of sediment against time, with erosion: how much time an unconformity hides.
Accumulation 50 m/Myr, erosion 20 m/Myr from 100 to 90 Ma (worked example, not a real section)."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(7.6, 4.2))
t = [112, 100, 90, 80]; h = [0, 600, 400, 900]
ax.axvspan(104, 90, color=OCHRE, alpha=0.15, lw=0)
ax.plot(t[:2], h[:2], color=BLUE); ax.plot(t[1:3], h[1:3], "--", color=RED); ax.plot(t[2:], h[2:], color=BLUE)
ax.plot([104, 90], [400, 400], ":", color=INK, lw=1.2)
ax.plot([104, 90], [400, 400], "o", color=INK, ms=5)
ax.text(109.2, 235, "deposition", color=BLUE, ha="center", va="center", fontsize=9, rotation=48)
ax.text(94.4, 555, "erosion", color=RED, ha="center", fontsize=9)
ax.text(86.3, 640, "deposition", color=BLUE, ha="center", fontsize=9, rotation=48)
ax.annotate("", (104, 200), (90, 200), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
ax.text(97, 160, "hiatus at the surface: 14 million years", ha="center", va="top", fontsize=9)
ax.set(xlabel="age (Ma)", ylabel="thickness of the pile (m)", xlim=(112, 80), ylim=(0, 950))
ax.set_xticks([110, 104, 100, 90, 80]); ax.set_yticks([0, 400, 600, 900])
fig.tight_layout(); save(fig)
