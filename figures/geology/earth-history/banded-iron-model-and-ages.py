"""Top: sketch of the upwelling model of banded iron formation. Bottom: dated occurrences on a time axis.

Used by content/geology/earth-history/banded-iron-formations.md. Ages from the page text.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(2, 1, figsize=(6.4, 6.4), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=0.12))
# --- sketch: sea level y = 6, floor deep at left, shelf at right
a.set_xlim(0, 10); a.set_ylim(-0.5, 6.9); a.axis("off")
xf = np.array([0, 0.7, 1.1, 1.5, 4.4, 6.0, 8.8, 9.7, 10])
yf = np.array([0.6, 0.6, 1.3, 0.6, 0.6, 3.0, 3.4, 6.5, 6.5])
a.fill([0, 9.555, *xf[7:8] - 0.9, *xf[5::-1], 0], [6, 6, 3.4, *yf[5::-1], 0.6], color=BLUE, alpha=0.18, lw=0)
a.fill([0, 9.555, 9.265, 0], [6, 6, 5, 5], color=OCHRE, alpha=0.25, lw=0)
a.fill_between(xf, -0.4, yf, color="#d9d3c7", lw=0)
a.plot(xf, yf, color=INK, lw=1.5)
a.plot([0, 9.55], [6, 6], color=INK, lw=1)
a.plot([0, 9.25], [5, 5], color=INK, lw=0.8, ls="--")
a.plot([5.9, 8.8], [3.16, 3.56], color=RED, lw=5, solid_capstyle="butt")
a.text(4.4, 5.5, "sunlit water with microbes", ha="center", va="center", fontsize=10)
a.text(0.35, 3.75, "deep water without O$_2$ or H$_2$S,\nrich in dissolved Fe$^{2+}$", va="center", fontsize=10)
a.text(1.1, 2.35, "hot vents", ha="center", fontsize=10)
arrow(a, (1.1, 1.4), (0, 0.85), RED, 1.5)
arrow(a, (3.4, 1.5), (1.9, 3.2), BLUE, 1.8)
a.text(3.35, 1.15, "upwelling", ha="center", fontsize=10)
arrow(a, (7.0, 4.95), (0, -1.45), RED, 1.8)
a.text(7.15, 4.3, "Fe(III) sinks", fontsize=10, va="center")
a.text(7.4, 2.35, "iron and chert layers", ha="center", va="center", fontsize=10)
a.text(9.95, 6.62, "land", ha="right", fontsize=10)
# --- time axis
b.set_xlim(4000, 0); b.set_ylim(-0.6, 5.9)
b.spines["left"].set_visible(False); b.set_yticks([])
b.axvspan(2460, 2060, color=OCHRE, alpha=0.25, lw=0)
b.text(2260, 5.35, "GOE", ha="center", fontsize=10)
rows = ((3800, 3700, "Isua"), (2736, 2687, "Temagami"), (2470, 2450, "Hamersley"),
        (2500, 1800, "Lake Superior"), (775, 725, "Neoproterozoic"))
for i, (t0, t1, name) in enumerate(rows):
    y = 4.5 - i
    b.barh(y, t0 - t1, left=t1, height=0.5, color=RED, edgecolor=RED)
    if i == 4:
        b.text(t0 + 60, y, name, ha="right", va="center", fontsize=10)
    else:
        b.text(t1 - 60, y, name, ha="left", va="center", fontsize=10)
b.set_xticks([4000, 3000, 2000, 1000, 0])
b.set_xlabel("age (Ma)")
save(fig)
