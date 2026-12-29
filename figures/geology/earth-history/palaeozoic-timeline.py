"""Palaeozoic timeline to scale: periods, mountain building, ice ages, life on land, extinctions.

Dates from the Wikipedia articles cited in content/geology/earth-history/paleozoic-era.md.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, INK, RED, BLUE, GREEN, save

fig, a = plt.subplots(figsize=(8.2, 4.5))
ROWS = ["period", "mountains", "ice ages", "life on land", "extinctions"]
Y = {n: 4 - i for i, n in enumerate(ROWS)}
P = [("Cambrian", 539), ("Ordovician", 487), ("Silurian", 443), ("Devonian", 420), ("Carboniferous", 359),
     ("Permian", 299), ("", 252)]


def bar(y, t0, t1, label, color, face, x=None, ha="center"):
    a.barh(y, t0 - t1, left=t1, height=.36, facecolor=face, edgecolor=color, lw=1.3)
    a.text((t0 + t1) / 2 if x is None else x, y, label, ha=ha, va="center", fontsize=9.5)


for (n, t0), (_, t1) in zip(P, P[1:]):
    a.barh(4, t0 - t1, left=t1, height=.6, facecolor="white", edgecolor=INK, lw=1.3)
    a.text((t0 + t1) / 2, 4, n, ha="center", va="center", fontsize=8.6 if n != "Silurian" else 8, rotation=0 if n != "Silurian" else 90)
    if t1 > 252:
        a.plot([t1, t1], [-.5, 3.7], color="#cfc7b8", lw=.8, zorder=0)
bar(3.2, 450, 400, "Caledonian", RED, "#f1e0dc", 456, "right")
bar(2.78, 380, 280, "Variscan", RED, "#f1e0dc")
bar(2, 450, 420, "", BLUE, "#dfe9f0")
a.text(456, 2, "early", ha="right", va="center", fontsize=9.5)
bar(2, 360, 260, "late", BLUE, "#dfe9f0")
for t, s, dy in [(470, "first plants", .22), (430, "vascular", -.22), (375, "Tiktaalik", .22)]:
    a.plot(t, 1 + dy, "o", color=GREEN, ms=6)
    a.text(t - 5, 1 + dy, s, ha="left", va="center", fontsize=9.5)
bar(.78, 359, 299, "coal forests", GREEN, "#dfe8d8")
for t in [445, 372, 359, 252]:
    a.plot(t, 0, "v", color=INK, ms=9)
a.set_xlim(541, 246)
a.set_ylim(-.5, 4.4)
a.set_yticks(list(Y.values()), list(Y))
a.tick_params(axis="y", length=0)
a.set_xticks([539, 487, 443, 420, 359, 299, 252])
a.set_xlabel("age (Ma)")
for s in ("top", "right", "left"):
    a.spines[s].set_visible(False)
a.grid(False)
save(fig)
