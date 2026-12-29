"""Two number lines of distance from the Sun: an illustrative compact arrangement of the giant planets
with an outer planetesimal disc (top), and today's orbits (bottom), with arrows for the direction each
planet migrated. Present semi-major axes from OpenStax Astronomy 2e, Appendix F; the starting values
are illustrative, matching the worked example of
planetary-science/solar-system-overview/giant-planet-migration-and-the-nice-model."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

d = Diagram(700, 320)
x0, s = 60, 19          # pixel of the Sun, pixels per AU


def X(a):
    return x0 + s * a


start = {"J": 5.23, "S": 8.0, "U": 12.0, "N": 20.0}
now = {"J": 5.20, "S": 9.54, "U": 19.19, "N": 30.06}
size = {"J": 13, "S": 11, "U": 8, "N": 8}
for y, title, pos in [(95, "early, compact (illustrative)", start), (215, "today", now)]:
    d.line([(x0, y), (X(32.5), y)], color=GREY)
    d.node(x0, y, "", r=9, fill=PALE["ochre"])
    d.text(20, y - 40, title, size=14, anchor="start", bold=True)
    for k, a in pos.items():
        d.node(X(a), y, "", r=size[k], fill=PALE["blue"])
        d.text(X(a), y + 26, k, size=13)
# planetesimal disc in the early panel
for i in range(40):
    a = 21.5 + 8.5 * ((i * 0.618) % 1)
    yy = 95 + 14 * (((i * i * 0.137) % 1) - 0.5)
    d.node(X(a), yy, "", r=2, fill=INK, stroke=INK, lw=0.5)
d.text(X(25.75), 60, "planetesimal disc", size=13)
for k in "SUN":
    d.line([(X(start[k]), 134), (X(now[k]) - 4, 192)], color=BLUE, arrow=True, dash="5 3")
d.line([(X(start["J"]), 134), (X(now["J"]), 192)], color=RED, arrow=True, dash="5 3")
d.text(X(5.2) - 10, 152, "Jupiter moves", size=12, color=RED, anchor="end")
d.text(X(5.2) - 10, 168, "in slightly", size=12, color=RED, anchor="end")
ax = d.axes(x0, 270, s * 32.5, 0, [(i / 32.5, str(i)) for i in (0, 5, 10, 15, 20, 25, 30)], [], size=12)
d.text(X(16), 306, "distance from the Sun (AU)", size=13)
d.save(__file__)
