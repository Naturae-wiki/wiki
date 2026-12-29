"""Why chromosome ends shorten, and a computed lineage that stops after a number of divisions.
Used by content/cell-biology/cells-in-tissues/cellular-senescence-and-telomeres.md.

Model: 46 chromosomes, 92 telomeres, starting lengths normal (mean 10 kb, s.d. 1 kb). In each daughter
chromosome one end was finished by lagging-strand synthesis and keeps its length; the other was finished
by the leading strand and is trimmed by h = 200 nt. The cell stops when five telomeres are below 2.5 kb.
Dashed: mean length with telomerase adding 100 (8 kb / L)^4 bp per division. Illustrative values.
"""
import random
import statistics
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

H, CRIT, NMAX = 0.2, 2.5, 80


def lineage(rng):
    tel = [[rng.gauss(10, 1), rng.gauss(10, 1)] for _ in range(46)]
    rows = []
    for n in range(NMAX + 1):
        flat = sorted(x for c in tel for x in c)
        rows.append((statistics.mean(flat), flat[0], flat[4], flat[-1]))
        if flat[4] < CRIT:
            break
        for c in tel:
            c[rng.randrange(2)] -= H
    return rows


runs = [lineage(random.Random(s)) for s in range(1000)]
stops = sorted(len(r) - 1 for r in runs)
print("arrest: median", stops[500], "5-95%", stops[50], stops[950],
      "mean length at arrest", statistics.mean(r[-1][0] for r in runs))
run = next(r for r in runs if len(r) - 1 == stops[500])
print("drawn run: stops at", len(run) - 1, "mean, shortest, fifth, longest", run[-1])

f = Svg(660, 500, 13)
# --- schematic of one chromosome end -------------------------------------------------
f.text(330, 20, "One end of a chromosome, copied once", 15, weight="bold")


def duplex(x, y, g, c, gcol, ccol, trim=0):
    f.line(x, y, x + g, y, gcol, 4)
    f.line(x, y + 14, x + c, y + 14, ccol, 4)
    if trim:
        f.line(x + c + 5, y + 14, x + c + trim, y + 14, ccol, 2, "2 5")


f.text(20, 50, "Before copying", anchor="start")
duplex(20, 62, 200, 160, INK, INK)
f.text(228, 66, "3'", anchor="start")
f.text(186, 81, "5'", anchor="start")
f.text(20, 100, "strand rich in G (top) overhangs by h", anchor="start")
f.arrow(300, 66, 352, 50)
f.arrow(300, 78, 352, 128)
f.text(365, 44, "Lagging end: last primer not replaced", anchor="start")
duplex(365, 54, 200, 160, INK, BLUE)
f.text(575, 65, "no loss", anchor="start")
f.text(365, 110, "Leading end: blunt, then trimmed by h", anchor="start")
duplex(365, 120, 160, 120, BLUE, INK, 40)
f.text(575, 131, "loses h", color=RED, anchor="start")
f.text(365, 156, "blue: new strand; dots: part cut away", anchor="start")

# --- graph ---------------------------------------------------------------------------
X0, X1, Y0, Y1 = 70, 500, 450, 205
px = lambda n: X0 + (X1 - X0) * n / NMAX
py = lambda L: Y0 - (Y0 - Y1) * L / 13
f.text(330, 190, "Computed lineage: 92 telomeres followed division by division", 15, weight="bold")
k = range(len(run))
f.path([(px(n), py(run[n][3])) for n in k] + [(px(n), py(run[n][1])) for n in reversed(k)],
       "none", 0, fill="#e3ddd0", close=True)
f.line(X0, Y0, X1, Y0)
f.line(X0, Y0, X0, Y1)
for n in range(0, NMAX + 1, 20):
    f.line(px(n), Y0, px(n), Y0 + 5)
    f.text(px(n), Y0 + 20, str(n))
for L in range(0, 13, 4):
    f.line(X0 - 5, py(L), X0, py(L))
    f.text(X0 - 10, py(L) + 4, str(L), anchor="end")
f.text((X0 + X1) / 2, 490, "number of divisions")
f.raw(f'<text transform="translate(26 {(Y0 + Y1) / 2}) rotate(-90)" font-size="13" fill="{INK}" '
      'text-anchor="middle">telomere length (kb)</text>')
f.path([(px(n), py(run[n][0])) for n in k], INK, 2.4)
f.path([(px(n), py(run[n][2])) for n in k], RED, 2)
f.line(X0, py(CRIT), X1, py(CRIT), RED, 1.4, "2 4")
L, pts = 10.0, []
for n in range(NMAX + 1):
    pts.append((px(n), py(L)))
    L += -0.1 + 0.1 * (8 / L) ** 4
print("with telomerase after 80:", L)
f.path(pts, GREEN, 2.2, "8 5")
end = len(run) - 1
f.circle(px(end), py(run[end][2]), 5, fill=RED, stroke=RED)
f.circle(px(end), py(run[end][0]), 4, fill=INK)
f.text(508, py(L) + 4, "mean, telomerase on", color=GREEN, anchor="start")
f.text(px(end) + 9, py(run[end][0]) + 4, "mean, no telomerase", anchor="start")
f.text(508, py(CRIT) + 4, "critical length", color=RED, anchor="start")
f.text(px(end) + 6, py(CRIT) + 24, f"arrest, division {end}", color=RED, anchor="start")
f.text(px(3), py(4.4), "fifth shortest", color=RED, anchor="start")
f.line(px(12), py(5.3), px(16), py(run[16][2]) + 3, RED, 1)
f.text(px(28), py(11.6), "grey: shortest to longest", anchor="start")
f.save(__file__)
