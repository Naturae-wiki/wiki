"""The ten cloud genera placed by height, for temperate latitudes. Shapes are schematic; the
heights follow the WMO levels (low below 2 km, middle 2-7 km, high 5-12.2 km).
Used by content/meteorology/clouds-and-precipitation/cloud-classification.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, save

FC = "#dfe5ea"
fig, ax = plt.subplots(figsize=(7.4, 4.9))
ax.set(xlim=(0, 100), ylim=(0, 13), ylabel="height above ground (km)", yticks=(0, 2, 5, 7, 12))
ax.spines["bottom"].set_visible(False)
ax.set_xticks([])
ax.axhline(0, color=INK, lw=1.6)
for y in (2, 5, 7, 12.2):
    ax.plot([0, 100], [y, y], color=INK, lw=0.6, ls=(0, (2, 4)), zorder=0)


def label(x, y, s, **k):
    ax.text(x, y, s, fontsize=8.5, ha="center", va="center", zorder=6, **k)


def heap(x, y, w, h, n):
    """Flat base, bulging top made of n bumps."""
    t = np.linspace(0, np.pi, 8)
    xs, ys = [x], [y]
    for i in range(n):
        s = np.sin(np.pi * (i + 0.5) / n)
        xs += list(x + w * (i + 0.5) / n - w / (2 * n) * 1.15 * np.cos(t))
        ys += list(y + h * (0.35 + 0.45 * s) + 0.2 * h * np.sin(t))
    ax.fill(xs + [x + w], ys + [y], fc=FC, ec=INK, lw=1.1, zorder=3)


def rolls(x, y, w, ms, n):
    ax.plot(x + (np.arange(n) + 0.5) * w / n, [y] * n, "o", ms=ms, mfc=FC, mec=INK, mew=0.9)


def sheet(x, y, w, h, fc=FC):
    ax.fill([x, x + w, x + w, x], [y, y, y + h, y + h], fc=fc, ec=INK, lw=0.9, zorder=2)


# high
for i, x in enumerate((3, 8, 13)):
    s = np.linspace(0, 1, 8)
    ax.plot(x + 7 * s, 9.6 + 0.35 * i + 1.1 * s ** 3, color=INK, lw=1.2)
label(11, 9.1, "cirrus (Ci)")
rolls(26, 9.8, 17, 5, 11)
label(34.5, 9.1, "cirrocumulus (Cc)")
sheet(48, 9.7, 19, 0.3, "#f0f2f4")
label(57.5, 9.1, "cirrostratus (Cs)")
# middle
rolls(4, 4.6, 20, 11, 7)
label(14, 3.7, "altocumulus (Ac)")
sheet(29, 4.2, 17, 1.1)
label(37.5, 3.7, "altostratus (As)")
# low
sheet(2, 0.75, 14, 0.45)
label(9, 0.35, "stratus (St)")
rolls(18, 1.2, 18, 15, 5)
label(27, 0.35, "stratocumulus (Sc)")
heap(42.5, 0.9, 6, 1.0, 3)
label(45.5, 0.4, "cumulus (Cu)")
# deep
sheet(53, 0.8, 18, 5.4, "#c3cbd2")
label(62, 3.6, "nimbostratus\n(Ns)")
for x in range(56, 71, 4):
    ax.plot([x, x - 0.8], [0.7, 0.1], color=BLUE, lw=1)
ax.fill([80, 79.4, 80.5, 79.6, 81, 80.4, 82, 81.5, 76, 73.5, 98, 95, 90, 89.6, 91, 90.2, 91.6, 90.4, 91.5, 91],
        [0.9, 2.4, 3.2, 4.6, 5.5, 7, 8.2, 10, 11, 11.9, 11.9, 11, 10, 8.4, 7.4, 6, 4.8, 3.6, 2.2, 0.9],
        fc=FC, ec=INK, lw=1.1, zorder=3)
label(85.5, 5, "cumulo-\nnimbus\n(Cb)")
for x in range(82, 91, 3):
    ax.plot([x, x - 0.8], [0.8, 0.1], color=BLUE, lw=1.4)
ax.text(1, 11.65, "HIGH", fontsize=8.5)
ax.text(1, 6.35, "MIDDLE", fontsize=8.5)
ax.text(1, 1.5, "LOW", fontsize=8.5)
save(fig)
