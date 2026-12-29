"""QAPF diagram for plutonic rocks (field limits of the IUGS scheme), numbered fields."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

H = np.sqrt(3) / 2


def pt(q, r, sign=1):
    """Plot position for Q (or F) = q and P/(A+P) = r."""
    return 0.5 * q + (1 - q) * r, sign * H * q


fig, ax = plt.subplots(figsize=(7.0, 6.4))
ax.plot([0, 0.5, 1, 0.5, 0], [0, H, 0, -H, 0], color=INK, lw=1.6)
ax.plot([0, 1], [0, 0], color=INK, lw=1.2)


def seg(q1, r1, q2, r2, sign=1):
    x, y = zip(pt(q1, r1, sign), pt(q2, r2, sign))
    ax.plot(x, y, color=INK, lw=0.9)


for q in (0.05, 0.2, 0.6, 0.9):
    seg(q, 0, q, 1)
for r in (0.1, 0.35, 0.65, 0.9):
    seg(0, r, 0.6 if r != 0.35 else 0.2, r)
seg(0.2, 0.35, 0.6, 0.35)
for q in (0.1, 0.6):
    seg(q, 0, q, 1, -1)
for r in (0.1, 0.5, 0.9):
    seg(0.1, r, 0.6, r, -1)
for r in (0.1, 0.35, 0.65, 0.9):
    seg(0, r, 0.1, r, -1)

labels = [(0.95, 1.9, "1a", 1), (0.73, 0.5, "1b", 1), (0.25, 0.048, "2", 1), (0.38, 0.225, "3a", 1), (0.38, 0.5, "3b", 1),
          (0.38, 0.775, "4", 1), (0.25, 0.952, "5", 1), (0.12, 0.05, "6*", 1), (0.12, 0.225, "7*", 1), (0.12, 0.5, "8*", 1),
          (0.12, 0.775, "9*", 1), (0.105, 0.95, "10*", 1), (0.33, 0.3, "12", -1), (0.33, 0.7, "13", -1),
          (0.17, 0.952, "14", -1), (0.17, 0.048, "11", -1), (0.75, 0.5, "15", -1)]
for q, r, s, g in labels:
    ax.text(*pt(q, r, g), s, ha="center", va="center", fontsize=7.5 if s in ("6*", "10*", "11", "14") else 9)
for x, y, s in ((0.5, H + 0.05, "Q: quartz"), (-0.03, 0, "A: alkali\nfeldspar"), (1.03, 0, "P: plagio-\nclase"), (0.5, -H - 0.05, "F: feldspathoids")):
    ax.text(x, y, s, ha="center" if x == 0.5 else ("right" if x < 0 else "left"), va="center", fontsize=10.5, color=INK)
ax.plot(*pt(0.302, 0.70), "o", color=RED, ms=8)
ax.annotate("example", pt(0.302, 0.70), xytext=(0.93, 0.42), fontsize=10, color=RED, ha="left",
            arrowprops=dict(arrowstyle="-", color=RED, lw=1))
for q, s in ((0.05, "5"), (0.2, "20"), (0.6, "60"), (0.9, "90")):
    x, y = pt(q, 0)
    ax.text(x - 0.015, y + 0.012, s, ha="right", va="center", fontsize=8.5)
for q, s in ((0.1, "10"), (0.6, "60")):
    x, y = pt(q, 0, -1)
    ax.text(x - 0.015, y - 0.012, s, ha="right", va="center", fontsize=8.5)
ax.set_xlim(-0.35, 1.5)
ax.set_ylim(-0.97, 0.97)
bare(ax)
save(fig)
