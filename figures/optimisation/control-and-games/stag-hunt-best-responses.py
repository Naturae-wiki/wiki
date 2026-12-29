import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, ax = plt.subplots(figsize=(4.8, 4.5))
t = 3 / 4  # indifference: 4q = 3
ax.plot([0, 0, 1, 1], [0, t, t, 1], color=RED, lw=2.4, label="best $p$ against $q$")
ax.plot([0, t, t, 1], [0, 0, 1, 1], color=BLUE, lw=2.4, label="best $q$ against $p$")
for z in (0, t, 1):
    ax.plot([z], [z], "o", color=INK, ms=8, zorder=5, clip_on=False)
ax.text(0.05, 0.05, "both hare")
ax.text(0.71, 0.68, "both mix", ha="right")
ax.text(0.875, 0.88, "both\nstag", ha="center", va="center")
ax.set(xlim=(-0.03, 1.03), ylim=(-0.03, 1.03), xlabel="$p$", ylabel="$q$",
       xticks=[0, t, 1], yticks=[0, t, 1])
ax.set_xticklabels(["0", "3/4", "1"])
ax.set_yticklabels(["0", "3/4", "1"])
ax.set_aspect("equal")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
save(fig)
