"""Time scales of Tinbergen's four questions, and a cost-benefit model of the hours a bird sings.

Left: rough span of time (logarithmic axis) that each question looks at, for bird song.
Right: benefit B (1 - exp(-h/h0)), cost c h and their difference, with B = 3 young, h0 = 1.5 h, c = 0.4 young per hour.
Used by content/zoology/animal-behaviour/proximate-and-ultimate-causes-of-behaviour.md
"""
import sys
from math import exp, log
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 350, 13)
YEAR = 3.156e7

# left: log10 of seconds from -2 to 15.5
X0, X1, Y0 = 25, 335, 280
def x(sec): return X0 + (X1 - X0) * (log(sec) / log(10) + 2) / 17.5
fig.text(180, 24, "Time that each question looks at", weight="bold")
for sec, lab in ((1, "1 s"), (86400, "1 day"), (YEAR, "1 yr"), (1e3 * YEAR, "10^3 yr"), (1e6 * YEAR, "10^6 yr")):
    fig.line(x(sec), 45, x(sec), Y0, "#cfc7ba", 1, "3 4")
    fig.text(x(sec), Y0 + 18, lab)
fig.line(X0, Y0, X1, Y0)
fig.text(180, Y0 + 42, "time (logarithmic scale)")
for k, (name, a, b, col, anchor) in enumerate((
        ("mechanism: nerves, hormones", 1e-2, YEAR, BLUE, "start"),
        ("development: a young bird learns", 7 * 86400, 2 * YEAR, GREEN, "middle"),
        ("function: effect on young left", YEAR / 12, 50 * YEAR, OCHRE, "middle"),
        ("evolution: change along lineages", 100 * YEAR, 5e7 * YEAR, RED, "end"))):
    y = 78 + 55 * k
    tx = {"start": x(a), "middle": 180, "end": x(b)}[anchor]
    fig.text(tx, y - 7, name, color=col, anchor=anchor, box=True)
    fig.rect(x(a), y, x(b) - x(a), 13, fill=col, stroke="none")

# right: model
B, H0, CC = 3.0, 1.5, 0.4
A0, A1 = 410, 640
def u(h): return A0 + (A1 - A0) * h / 6
def v(w): return Y0 - 225 * w / 3
fig.text(525, 24, "A model of function", weight="bold")
fig.line(A0, v(3), A0, Y0)
fig.line(A0, Y0, A1, Y0)
for h in range(0, 7, 2):
    fig.line(u(h), Y0, u(h), Y0 + 5)
    fig.text(u(h), Y0 + 18, str(h))
for w in range(4):
    fig.line(A0 - 5, v(w), A0, v(w))
    fig.text(A0 - 9, v(w) + 5, str(w), anchor="end")
fig.text(525, Y0 + 42, "singing per day (h)")
fig.raw(f'<text transform="translate(380 168) rotate(-90)" font-size="13" fill="{INK}" text-anchor="middle">young per season</text>')
hs = [i / 10 for i in range(61)]
ben = lambda h: B * (1 - exp(-h / H0))
fig.path([(u(h), v(ben(h))) for h in hs], BLUE, 2.4)
fig.path([(u(h), v(CC * h)) for h in hs], RED, 2.4, "2 4")
fig.path([(u(h), v(ben(h) - CC * h)) for h in hs], INK, 2.4, "8 4")
hb = H0 * log(B / (CC * H0))
fig.line(u(hb), v(ben(hb)), u(hb), Y0, "#a79f92", 1, "3 3")
fig.circle(u(hb), v(ben(hb) - CC * hb), 4.5, fill=OCHRE)
fig.text(u(1.6), v(2.35), "benefit", color=BLUE, anchor="end")
fig.text(u(5.9), v(1.85), "cost", color=RED, anchor="end")
fig.text(u(5.9), v(0.25), "net", anchor="end")
fig.text(u(hb) + 6, v(0.12), f"best: {hb:.1f} h", anchor="start")
fig.save(__file__)
