"""Left: energy of a sodium chloride crystal against the distance between neighbouring ions,
split into the Madelung term and the Born repulsion (exponent 8). Right: Born-Haber cycle
of sodium chloride, levels to scale, data at 298 K.
Used by content/inorganic-chemistry/solid-state-chemistry/lattice-energy-and-born-haber-cycle.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 400)

# left panel
C, M, R0, N = 1.38935e5, 1.74756, 282.0, 8      # kJ pm/mol, -, pm, -
B = C * M * R0 ** (N - 1) / N
coul = lambda r: -C * M / r
rep = lambda r: B / r ** N
X = lambda r: 52 + (r - 200) * 0.62
Y = lambda e: 142 - e * 0.185                   # e in kJ/mol
fig.text(175, 22, "Energy of the crystal", weight="bold")
fig.line(52, Y(500), 52, Y(-1250))
fig.line(52, Y(0), 306, Y(0), width=1.2)
for e in (400, 0, -400, -800, -1200):
    fig.line(48, Y(e), 52, Y(e), width=1.2)
    fig.text(45, Y(e) + 4.5, str(e).replace("-", "−"), 13, anchor="end")
for r in (300, 400, 500, 600):
    fig.line(X(r), Y(0) - 3, X(r), Y(0) + 3, width=1.2)
    fig.text(X(r) + (2 if r == 300 else 0), Y(0) + 17, str(r), 13)
fig.text(60, 44, "kJ/mol", 13, anchor="start")
fig.text(300, Y(0) - 9, "r / pm", 13, anchor="end")


def curve(f, lo, color, dash=None):
    pts = [(X(lo + (605 - lo) * (i / 70) ** 1.5), Y(f(lo + (605 - lo) * (i / 70) ** 1.5))) for i in range(71)]
    fig.path(pts, color, 2.2, dash)


curve(coul, 205, BLUE, "7 4")
curve(rep, 237, RED, "2 4")
curve(lambda r: coul(r) + rep(r), 222, INK)
e0 = coul(R0) + rep(R0)
fig.circle(X(R0), Y(e0), 4, fill=INK)
fig.line(X(R0), Y(0), X(R0), Y(e0), width=1, dash="3 3")
fig.text(X(262), 78, "repulsion", 13, RED, "start")
fig.text(X(235), Y(-1130), "attraction", 13, BLUE, "start")
fig.text(X(360), Y(-740), "total", 13, INK, "start")
fig.text(X(300), Y(-870), "minimum: 282 pm,", 13, INK, "start")
fig.text(X(300), Y(-960), "−753 kJ/mol", 13, INK, "start")

# right panel: levels in kJ/mol relative to the elements
YL = lambda h: 268 - h * 0.27
fig.text(490, 22, "Born-Haber cycle, kJ/mol", weight="bold")
a, b = 345, 520
steps = [(0.0, "Na(s) + ½ Cl_2(g)"), (107.5, "Na(g) + ½ Cl_2(g)"), (228.8, "Na(g) + Cl(g)"),
         (724.6, "Na^+(g) + e^− + Cl(g)")]
for h, lab in steps:
    fig.line(a, YL(h), b, YL(h), width=2.4)
    fig.text(a + 2, YL(h) - 6, lab, 13, anchor="start")
fig.line(b + 10, YL(376.0), 650, YL(376.0), width=2.4)
fig.text(650, YL(376.0) - 6, "Na^+(g) + Cl^−(g)", 13, anchor="end")
fig.line(a, YL(-411.2), 650, YL(-411.2), width=2.4)
fig.text(a + 2, YL(-411.2) + 17, "NaCl(s)", 13, anchor="start")
for h1, h2, lab in ((0, 107.5, "+107.5"), (107.5, 228.8, "+121.3"), (228.8, 724.6, "+495.8")):
    fig.arrow(505, YL(h1), 505, YL(h2), RED)
    fig.text(499, (YL(h1) + YL(h2)) / 2 + (5 if h2 > 700 else 9), lab, 13, RED, "end")
fig.line(b, YL(724.6), 556, YL(724.6), width=1, dash="3 3")
fig.arrow(550, YL(724.6), 550, YL(376.0), BLUE)
fig.text(557, YL(570), "−348.6", 13, BLUE, "start")
fig.arrow(590, YL(376.0), 590, YL(-411.2), BLUE, 2.4)
fig.text(597, YL(20), "−787.2", 13, BLUE, "start", weight="bold")
fig.arrow(420, YL(0), 420, YL(-411.2), GREEN)
fig.text(427, YL(-215), "−411.2", 13, GREEN, "start")
fig.save(__file__)
