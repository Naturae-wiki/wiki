"""Magnetic stripes for two spreading rates, sea-floor depth against age, and the ophiolite column."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save
from matplotlib.path import Path as Path_
from matplotlib.patches import PathPatch

# ages (Ma) of polarity changes, Geologic Time Scale 2020; normal from 0 to the first, then alternating
REV = np.array([0.773, 1.008, 1.076, 1.189, 1.221, 1.775, 1.934, 2.120, 2.155, 2.610, 3.032, 3.116, 3.207, 3.330, 3.596,
                4.187, 4.300, 4.493, 4.631, 4.799, 4.896, 4.997, 5.235, 6.023, 6.727, 7.104, 7.214, 7.537, 8.125])
fig = plt.figure(figsize=(8.8, 5.6), layout="constrained")
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.75], width_ratios=[1.5, 1])
s, d, o = fig.add_subplot(gs[0, :]), fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])
for y, v in ((1.3, 25), (0, 145)):
    s.add_patch(plt.Rectangle((-100, y), 200, 1, fc="white", ec=INK, lw=1))
    edges = np.concatenate([[0], REV]) * v / 2
    verts = []
    for i in range(0, len(edges) - 1, 2):
        lo, hi = edges[i], min(edges[i + 1], 100)
        if lo >= 100:
            break
        for sg in (1, -1):
            p, q = sorted((sg * lo, sg * hi))
            verts += [(p, y), (q, y), (q, y + 1), (p, y + 1), (p, y)]
    s.add_patch(PathPatch(Path_(verts, [1, 2, 2, 2, 79] * (len(verts) // 5)), fc=INK, lw=0))
    s.text(-103, y + 0.5, f"{v} mm/yr", ha="right", va="center", fontsize=9.5)
s.plot([0, 0], [-0.12, 2.42], color=RED, lw=1.8)
s.text(0, 2.5, "ridge axis", color=RED, ha="center", va="bottom", fontsize=9.5)
s.set(xlim=(-125, 102), ylim=(-0.15, 3), xticks=[-100, -50, 0, 50, 100], yticks=[], xlabel="Distance (km)")
for k in ("left", "right", "top"):
    s.spines[k].set_visible(False)
s.set_title("(a)", fontsize=11, loc="left")

t = np.linspace(0, 180, 31) ** 2 / 180
d.plot(t, (2600 + 350 * np.sqrt(t)) / 1000, color=BLUE, lw=2, ls="--")
tp = np.linspace(20, 180, 25)
d.plot(tp, 6.4 - 3.2 * np.exp(-tp / 62.8), color=INK, lw=2.2)
d.text(108, 6.85, "half-space", color=BLUE, fontsize=9.5, ha="right", va="center")
d.text(112, 5.35, "plate model", fontsize=9.5, va="center")
d.set(xlim=(0, 180), ylim=(7.5, 2), xticks=[0, 60, 120, 180], yticks=[2, 4, 6], xlabel="Age of sea floor (Myr)", ylabel="Depth (km)")
d.set_title("(b)", fontsize=11, loc="left")

rows = [("sediments", 0.8, "#efe4cf", ""), ("pillow lavas", 1.2, "#b9c3c9", ""), ("sheeted dykes", 1.6, "#9fb0ba", ""),
        ("gabbro", 3.0, "#d5d9d6", ""), ("peridotite", 1.8, "#a9b98f", "")]
y = 0
for name, h, fc, ha in rows:
    o.add_patch(plt.Rectangle((0, y), 1, h, fc=fc, ec=INK, hatch=ha, lw=1))
    o.text(1.08, y + h / 2, name, fontsize=9.5, va="center")
    if name == 'sheeted dykes':
        xs = np.linspace(0.1, 0.9, 9)
        o.plot(np.c_[xs, xs, xs * np.nan].ravel(), np.tile([y, y + h, np.nan], 9), color=INK, lw=0.9)
    y += h
    if name == "gabbro":
        o.plot([-0.1, 1.05], [y, y], color=RED, lw=2.4)
        o.text(1.08, y, "Moho", color=RED, fontsize=9.5, va="center")
o.set(xlim=(-0.1, 2.6), ylim=(8.5, -0.1)); o.axis("off")
o.set_title("(c)", fontsize=11, loc="left")
save(fig)
