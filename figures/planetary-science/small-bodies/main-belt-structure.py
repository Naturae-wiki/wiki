"""The main asteroid belt along the semimajor-axis line: the belt of periods 3.3 to 6 years, the
locations of Jupiter's 4:1, 3:1, 5:2 and 2:1 resonances from Kepler's third law (Jupiter period
11.9 yr), and the largest asteroids drawn at their semimajor axes with radius proportional to
diameter. Used by content/planetary-science/small-bodies/main-asteroid-belt.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

TJ = 11.9
big = [("Ceres", 2.77, 940), ("Pallas", 2.77, 540), ("Vesta", 2.36, 510), ("Hygiea", 3.14, 410),
       ("Juno", 2.67, 265), ("Psyche", 2.92, 265), ("Interamnia", 3.06, 310), ("Sylvia", 3.48, 275)]
d = Diagram(680, 320)
x0, x1, a0, a1 = 60, 640, 1.8, 3.8
X = lambda a: x0 + (a - a0) / (a1 - a0) * (x1 - x0)
yb = 275
lo, hi = 3.3 ** (2 / 3), 6.0 ** (2 / 3)
d.box(X(lo), 236, X(hi) - X(lo), 12, fill=PALE["blue"], stroke=BLUE, lw=1)
d.text((X(lo) + X(hi)) / 2, 222, f"belt, periods 3.3 to 6 yr: a = {lo:.2f} to {hi:.2f} au", size=13, color=BLUE)
for p, q in [(4, 1), (3, 1), (5, 2), (2, 1)]:
    a = (TJ * q / p) ** (2 / 3)
    d.line([(X(a), 92), (X(a), 126)], color=RED, lw=1.8, dash="4,3")
    d.line([(X(a), 254), (X(a), yb)], color=RED, lw=1.8, dash="4,3")
    d.text(X(a), 56, f"{p}:{q}", size=12, color=RED)
    d.text(X(a), 72, f"{a:.2f}", size=12, color=RED)
offs = {"Ceres": -26, "Pallas": 26, "Vesta": 0, "Hygiea": 0, "Juno": 0, "Psyche": 0, "Interamnia": 22, "Sylvia": 0}
for name, a, D in big:
    y = 160 + offs[name]
    d.node(X(a), y, "", r=D / 60, fill=PALE["grey"])
labels = {"Ceres": (0, -50), "Pallas": (0, 44), "Vesta": (0, -22), "Hygiea": (0, -22), "Juno": (0, 22),
          "Psyche": (0, -18), "Interamnia": (0, 40), "Sylvia": (0, -20)}
for name, a, D in big:
    dx, dy = labels[name]
    d.text(X(a) + dx, 160 + dy, name, size=12)
d.axes(x0, yb, x1 - x0, 0, [((a - a0) / (a1 - a0), f"{a:.1f}") for a in (2.0, 2.5, 3.0, 3.5)], [],
       xlabel="semimajor axis (au)")
d.text(x0, 24, "Dashed marks: Jupiter resonances. Circles: largest asteroids, sizes to scale.",
       size=12, anchor="start", color=GREY)
d.save(__file__)
