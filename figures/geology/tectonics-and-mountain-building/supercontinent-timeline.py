import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

# Life spans of proposed supercontinents, to scale. Dates: table in Wikipedia "Supercontinent" (Ma).
fig, ax = plt.subplots(figsize=(8.6, 3.5))
S = [("Kenorland", 2720, 2114, True), ("Columbia (Nuna)", 1820, 1350, False), ("Rodinia", 1130, 750, False),
     ("Pannotia", 633, 573, True), ("Pangaea", 336, 175, False)]
for i, (n, a, b, doubt) in enumerate(S):
    y = len(S) - i
    ax.barh(y, a - b, left=b, height=0.5, facecolor="white" if doubt else BLUE, edgecolor=BLUE,
            hatch="////" if doubt else None, lw=1.2)
    if i < 2:
        ax.text(b - 30, y, f"{n}, {a} to {b}", va="center", ha="left")
    else:
        ax.text(a + 30, y, f"{n}, {a} to {b}", va="center", ha="right")
for a, b, y in ((1820, 1130, 2.45), (1130, 336, 0.45)):
    ax.annotate("", (a, y), (b, y), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.4, shrinkA=0, shrinkB=0))
    ax.text((a + b) / 2, y - 0.08, f"{a - b} million years", color=RED, ha="center", va="top")
ax.set_xlim(2800, 0)
ax.set_ylim(-0.25, 5.6)
ax.set_yticks([])
ax.set_xticks([2500, 2000, 1500, 1000, 500, 0])
ax.set_xlabel("age (Ma)")
for s in ("left", "right", "top"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
save(fig)
