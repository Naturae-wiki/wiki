"""Hadean timeline to scale."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, save

fig, ax = plt.subplots(figsize=(8, 4.2))
ax.axvspan(4031, 4567.3, color=OCHRE, alpha=0.22, lw=0)
ax.text(4300, 6.75, "HADEAN", ha="center", fontsize=11); ax.text(3885, 6.75, "ARCHEAN", ha="center", fontsize=11)
ev = [  # row, centre, half-width, label, side
    (6, 4567.3, 0, "oldest solids of the Solar System, 4567.3", 1),
    (5, 4530, 10, "Moon, 4530 ± 10", 1),
    (4, 4480, 20, "Moon, 4480 ± 20 (alternative)", 1),
    (3, 4404, 8, "oldest dated zircon, 4404 ± 8", 1),
    (2, 4100, 0, "disputed carbon traces, about 4100", -1),
    (1, 4031, 3, "Acasta rocks, 4031 ± 3", -1),
]
for y, t, w, s, side in ev:
    if w: ax.plot([t - w, t + w], [y, y], color=RED, lw=5, solid_capstyle="butt")
    ax.plot(t, y, "o", color=RED, ms=5)
    ax.text(t - (w + 9) if side == 1 else t + w + 9, y, s, ha="left" if side == 1 else "right", va="center", fontsize=10)
ax.plot([4100, 3800], [0, 0], color=BLUE, lw=5, solid_capstyle="butt")
ax.text(4112, 0, "Late Heavy Bombardment (hypothetical)", ha="right", va="center", fontsize=10)
ax.set_xlim(4590, 3780); ax.set_ylim(-0.7, 7.3); ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xticks([4500, 4300, 4100, 3900]); ax.set_xlabel("age (Ma)")
save(fig)
