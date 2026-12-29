"""Bolt and clamp forces against external load, and the throat of a fillet weld."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.patches import Polygon
fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 4.2), gridspec_kw=dict(width_ratios=[1.2, 1]))
Fi, C = 36.67, 0.1905
Ps = Fi / (1 - C)
a.plot([0, Ps, 60], [Fi, Ps, 60], color=RED)
a.plot([0, Ps, 60], [Fi, 0, 0], color=BLUE, ls="--")
a.plot([0, 60], [0, 60], color=INK, ls=":", lw=1.2)
a.plot([20, 20], [Fi + C * 20, Fi - (1 - C) * 20], "o", color=INK, ms=5)
a.text(6, 42.5, "bolt $F_b$", color=RED)
a.text(26, 19, "clamping $F_c$", color=BLUE)
a.text(1, 17, "no preload:\n$F_b = P$", va="center")
a.axvline(Ps, color=INK, lw=0.7, ymax=0.7)
a.text(Ps + 1, 12, "plates\nseparate")
a.set_xlabel("external load $P$ (kN)"); a.set_ylabel("force (kN)")
a.set_xlim(0, 60); a.set_ylim(-1, 62)
bare(b)
b.add_patch(Polygon([(-3, -2), (8, -2), (8, 0), (-3, 0)], fc="#cfc8bf", ec=INK))
b.add_patch(Polygon([(-2, 0), (0, 0), (0, 7.5), (-2, 7.5)], fc="#e4dfd8", ec=INK))
b.add_patch(Polygon([(0, 0), (4, 0), (0, 4)], fc="#d9b3aa", ec=INK))
b.plot([0, 2], [0, 2], color=RED, lw=2.5)
b.annotate("throat $a = z/\\sqrt{2}$", xy=(1.5, 1.5), xytext=(2.6, 4.2), color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=0.9))
b.annotate("", xy=(0, -0.5), xytext=(4, -0.5), arrowprops=dict(arrowstyle="<->", color=INK, lw=1))
b.text(2, -1.35, "leg $z$", ha="center")
b.text(-0.35, 2, "$z$", ha="right", va="center")
b.text(5.9, -1.1, "plate", ha="center"); b.text(-1, 6, "plate", ha="center", rotation=90)
b.set_xlim(-3.3, 8.3); b.set_ylim(-2.3, 7.8)
fig.tight_layout()
save(fig)
