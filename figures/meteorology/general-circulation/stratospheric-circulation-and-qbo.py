"""Left: sketch of the winter stratosphere. Right: idealised quasi-biennial oscillation."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 3.9), gridspec_kw=dict(width_ratios=[1.15, 1]))
lat = np.linspace(0, 90, 31)
trop = 12.75 + 4.25 * np.tanh((32 - lat) / 9)
a.plot(lat, trop, color=INK, lw=1.6)
a.text(3, 13.3, "tropopause", fontsize=9.5)
for k, (h, x0, x1) in enumerate(((22, 14, 62), (27, 9, 69), (32, 4, 76))):
    a.plot([x0, x0, x0 + 6, x1 - 6, x1], [17.5, h - 3, h, h - 1, h - 5], color=RED, lw=1.6)
    arrow(a, (x1, h - 5), (0, -(h - 5) + 11.5 + k * 0.3), color=RED, lw=1.6)
    arrow(a, (30, h - 0.25), (6, -0.1), color=RED, lw=1.6)
a.text(8, 34, "Brewer-Dobson", color=RED, fontsize=9.5)
a.plot([60], [38], "o", ms=16, mfc="none", mec=BLUE)
a.plot([60], [38], "o", ms=4, color=BLUE)
a.text(65, 39.6, "polar-night jet", color=BLUE, fontsize=9.5, va="center")
a.text(65, 37, "(out of page)", color=BLUE, fontsize=9, va="center")
for x in (42, 48, 54):
    arrow(a, (x, 3), (0, 5), color=OCHRE, lw=1.6)
a.text(48, 1.2, "Rossby waves", color=OCHRE, fontsize=9.5, ha="center")
a.set_xlim(0, 90)
a.set_ylim(0, 42)
a.set_xticks([0, 30, 60, 90], ["equator", "30°", "60°", "pole"])
a.set_yticks([0, 10, 20, 30, 40])
a.set_ylabel("height (km)")
# period 28 months, descent 1 km per month: boundaries are the lines t = t0 + 35 - z
for t0 in (-14, 14, 42):
    b.fill([t0, t0 + 14, t0 + 30, t0 + 16], [35, 35, 19, 19], facecolor=BLUE, alpha=0.22, edgecolor=INK, lw=1.4)
b.set_xlim(0, 56)
b.set_ylim(19, 35)
for x0 in (15, 43):
    b.text(x0, 27, "W", ha="center", va="center", fontsize=14, color=RED)
for x0 in (29,):
    b.text(x0, 27, "E", ha="center", va="center", fontsize=14, color=BLUE)
b.set_xlabel("time (months)")
b.set_xticks([0, 28, 56])
b.set_yticks([20, 25, 30, 35])
b.set_title("equatorial wind", fontsize=10.5)
fig.subplots_adjust(wspace=0.2)
save(fig)
