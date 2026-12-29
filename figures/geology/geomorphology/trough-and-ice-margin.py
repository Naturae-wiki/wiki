import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

from matplotlib.patches import Ellipse, Circle
fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 4.0), gridspec_kw=dict(width_ratios=[1, 1.15]))

# Left: cross-section of the worked example, true scale (metres)
x = np.linspace(-1000, 1000, 41)
v = 500 * np.abs(x) / 1000 - 500
p = 600 * (x / 1000) ** 2 - 600
a.fill_between(x, p, -800, color=OCHRE, alpha=0.25, lw=0)
a.fill_between(x, p, v, where=v >= p, color=RED, alpha=0.18, lw=0)
a.plot(x, v, color=INK, ls="--", lw=1.4)
a.plot(x, p, color=BLUE, lw=2.2)
a.text(0, -390, "river valley\n(before)", ha="center", va="bottom", fontsize=9)
a.text(0, -640, "glacial trough (after)", ha="center", va="top", fontsize=9, color=BLUE)
a.plot([-1000, 1000], [40, 40], color=INK, lw=1); a.text(0, 60, "2 km", ha="center", va="bottom", fontsize=9)
for s in (-1000, 1000):
    a.plot([s, s], [15, 65], color=INK, lw=1)
a.set_aspect("equal"); a.set_xlim(-1050, 1050); a.set_ylim(-800, 200); a.axis("off")

# Right: plan view of land uncovered by an ice sheet (sketch)
t = np.linspace(-1, 1, 15)
def arc(y0, s):
    return 5 + 4.8 * t, y0 + s * t ** 2
xx, yy = arc(8.0, 0.9); b.fill_between(xx, yy, 10, color=BLUE, alpha=0.18, lw=0); b.plot(xx, yy, color=BLUE, lw=1.8)
b.text(5, 9.35, "ice", ha="center", va="center", fontsize=9)
arrow(b, (6.0, 9.9), (0, -1.3), color=BLUE, lw=1.6)
xx, yy = arc(6.6, 0.9); b.plot(xx, yy, color=INK, lw=2.5)
b.text(5.2, 6.75, "recessional moraine", fontsize=8.5, ha="center", va="bottom")
xx, yy = arc(2.3, 1.2); b.plot(xx, yy, color=INK, lw=5)
b.text(5, 1.95, "terminal moraine", fontsize=8.5, ha="center", va="top")
for q, r in ((1.6, 5.6), (2.4, 5.1), (1.5, 4.5), (2.5, 4.0), (3.2, 5.7)):
    b.add_patch(Ellipse((q, r), 0.4, 1.0, facecolor=OCHRE, alpha=0.6, edgecolor=INK, lw=0.8))
b.text(3.45, 4.55, "drumlins", fontsize=8.5, va="center")
yq = np.linspace(2.75, 6.2, 16)
b.plot(6.1 + 0.25 * np.sin(3 * yq), yq, color=GREEN, lw=2.2)
b.text(6.6, 5.55, "esker", fontsize=8.5, color=GREEN)
b.add_patch(Circle((8.4, 4.6), 0.14, color=INK)); b.text(8.4, 4.85, "erratic", fontsize=8.5, ha="center", va="bottom")
for k in (0, 0.2, 0.4):
    b.plot([7.3 + k, 7.3 + k], [3.6, 4.3], color=INK, lw=0.8)
b.text(8.0, 3.6, "striations", fontsize=8.5, va="center")
for q, r in ((2.0, 0.95), (3.1, 0.6)):
    b.add_patch(Circle((q, r), 0.25, facecolor=BLUE, alpha=0.6, edgecolor=INK, lw=0.8))
b.text(2.55, 0.15, "kettles", fontsize=8.5, ha="center", va="center")
for s in (6.0, 6.8, 7.6):
    arrow(b, (s, 1.35), (0, -1.0), color=GREEN, lw=1)
b.text(7.85, 0.8, "outwash plain", fontsize=8.5, va="center")
b.set_xlim(0, 10.4); b.set_ylim(-0.1, 10); b.axis("off")
fig.tight_layout()
save(fig)
