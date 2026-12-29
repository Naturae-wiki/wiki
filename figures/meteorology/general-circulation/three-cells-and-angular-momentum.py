import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, arrow, bare, save

from matplotlib.patches import FancyBboxPatch

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=[1.55, 1]))

# Left: sketch of the three cells of the northern hemisphere, pole on the left
x = np.linspace(0, 90, 31)
trop = 8 + 7 / (1 + np.exp((x - 46) / 5))          # tropopause height, km
a.plot(x, trop, "--", color=INK, lw=1.2)
a.text(64, 8.9, "tropopause", fontsize=8.5, color=INK)
a.axhline(0, color=INK, lw=2)


def cell(x0, x1, top, sense, color, lw, ls):
    """Closed rounded loop; air rises at x0 and sinks at x1.
    sense = +1: poleward aloft; -1: towards the equator aloft."""
    w, h = abs(x1 - x0), top - 1.0
    a.add_patch(FancyBboxPatch((min(x0, x1), 1.0), w, h, boxstyle="round,pad=0,rounding_size=7",
                               mutation_aspect=0.3, fc="none", ec=color, lw=lw, ls=ls))
    m, h = (x0 + x1) / 2, (1 + top) / 2
    a.annotate("", (m + 2.5 * sense, top), (m - 2.5 * sense, top), arrowprops=dict(arrowstyle="-|>", color=color, lw=lw))
    a.annotate("", (m - 2.5 * sense, 1.0), (m + 2.5 * sense, 1.0), arrowprops=dict(arrowstyle="-|>", color=color, lw=lw))
    a.annotate("", (x0, h + 1), (x0, h - 1), arrowprops=dict(arrowstyle="-|>", color=color, lw=lw))
    a.annotate("", (x1, h - 1), (x1, h + 1), arrowprops=dict(arrowstyle="-|>", color=color, lw=lw))


cell(2, 28, 13, 1, RED, 2.6, "-")
cell(57, 32, 8.4, -1, BLUE, 1.6, "--")
cell(61, 87, 6.8, 1, INK, 1.1, "-")
for xx, t in ((15, "Hadley"), (44.5, "Ferrel"), (74, "polar")):
    a.text(xx, 4.6, t, ha="center", va="center", fontsize=10)
for xx, t in ((1, "L"), (30, "H"), (59, "L"), (89, "H")):
    a.text(xx, -1.1, t, ha="center", va="center", fontsize=11, weight="bold")
for xx, t in ((15, "trade winds"), (44.5, "westerlies"), (74, "easterlies")):
    a.text(xx, -1.4, t, ha="center", va="center", fontsize=8.5)
a.set(xlim=(-3, 92), ylim=(-2.4, 16.5), ylabel="height (km)", xticks=[0, 30, 60, 90], yticks=[0, 5, 10, 15])
a.set_xticklabels(["equator", "30°", "60°", "pole"])

# Right: zonal wind of a ring of air leaving the equator at rest
U = 7.292e-5 * 6.371e6
d = np.linspace(0, 35, 22)
p = np.radians(d)
b.plot(d, U * np.sin(p) ** 2 / np.cos(p), color=RED, lw=2.2)
b.plot(d, U * (1 - np.cos(p)), "--", color=BLUE, lw=2)
b.plot([30, 30], [134.1, 62.2], "o", color=INK, ms=5)
b.text(28.8, 137, "134", ha="right", fontsize=9.5)
b.text(30.5, 55, "62", ha="left", va="top", fontsize=9.5)
b.text(23.5, 112, "angular momentum", color=RED, ha="right", fontsize=9)
b.text(23, 14, "linear velocity", color=BLUE, ha="left", fontsize=9)
b.set(xlabel="latitude (°)", ylabel="wind (m/s)", xlim=(0, 35), ylim=(0, 190),
      xticks=[0, 10, 20, 30], yticks=[0, 50, 100, 150])
fig.tight_layout()
save(fig)
