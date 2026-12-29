"""Quaternary: idealised count of glacial cycles on a true time axis, and a sketch of a loess section.

Only the time axis is to scale; the cycles are evenly spaced by construction, not measured.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

fig, (a, b) = plt.subplots(1, 2, figsize=(8.6, 4.3), gridspec_kw=dict(width_ratios=[2.4, 1]))
new = np.arange(0.06, 1.0, 0.1)
old = np.arange(1.02, 2.58, 0.041)
for ts, h, w in [(new, 1.0, 2.4), (old, .5, 1.4)]:
    xs = np.repeat(ts, 3)
    ys = np.tile([2, 2 + h, np.nan], len(ts))
    a.plot(xs, ys, color=BLUE, lw=w, solid_capstyle="butt")
a.plot([2.58, 0], [2, 2], color=INK, lw=1)
a.text(1.8, 2.66, f"{len(old)} cycles of 41,000 years", ha="center", fontsize=10)
a.text(.5, 3.14, f"{len(new)} of 100,000 years", ha="center", fontsize=10)
a.text(2.58, 3.45, "glacial cycles, idealised", ha="left", fontsize=10.5)
for y, seg, title in [(1.05, [(2.58, 0, "Pleistocene")], "epochs"),
                      (.0, [(2.58, .78, "Matuyama"), (.78, 0, "Brunhes")], "magnetic field")]:
    for t0, t1, s in seg:
        a.barh(y, t0 - t1, left=t1, height=.42, facecolor="#d9d3c7" if s != "Brunhes" and y == 0 else "white", edgecolor=INK, lw=1.2)
        a.text((t0 + t1) / 2, y, s, ha="center", va="center", fontsize=10)
    a.text(2.58, y + .32, title, ha="left", fontsize=10.5)
a.plot([0, 0], [.84, 1.26], color=RED, lw=2.2)
a.text(.02, 1.36, "Holocene", ha="right", color=RED, fontsize=9.5)
a.set_xlim(2.62, -.03)
a.set_ylim(-.35, 3.75)
a.set_yticks([])
a.set_xticks([2.58, 1.8, 1, 0], ["2.58", "1.8", "1", "0"])
a.set_xlabel("age (Ma)")
for s in ("top", "right", "left"):
    a.spines[s].set_visible(False)
a.grid(False)
LAY = [("soil", .5, 1), ("loess", 1.9, 0), ("soil", .5, 1), ("loess", 1.6, 0), ("soil", .7, 1),
       ("loess", 1.5, 0), ("gravel", .9, 2)]
y = 0
for n, h, k in LAY:
    b.barh(y - h / 2, 1, left=0, height=h, facecolor=["#f3e8d6", "#a98a6a", "#ffffff"][k], edgecolor=INK, lw=1)
    b.text(1.08, y - h / 2, n + ["  (cold)", "  (warm)", ""][k], va="center", fontsize=10)
    y -= h
b.annotate("", (-.18, 0), (-.18, y), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.4))
b.text(-.32, y / 2, "younger", rotation=90, va="center", ha="center", fontsize=10)
b.set_xlim(-.45, 2.9)
b.set_ylim(y - .1, .3)
b.axis("off")
fig.tight_layout()
save(fig)
