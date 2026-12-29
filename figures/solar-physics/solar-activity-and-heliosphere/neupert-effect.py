"""Neupert effect from the page's model: hard X-rays follow the heating rate P(t) (three Gaussian pulses, invented),
soft X-rays follow the heat content E with dE/dt = P - E/tau, tau = 15 min.
Used by content/solar-physics/solar-activity-and-heliosphere/solar-flares.md."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
import math
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

TAU = 15


def rate(t):
    return sum(a * math.exp(-((t - c) / w) ** 2) for a, c, w in ((.6, 5, 1), (1, 7.5, 1.1), (.5, 10.5, 1)))


T, E, e = [i * .25 for i in range(161)], [], 0
for t in T:
    E.append(e)
    e += .25 * (rate(t) - e / TAU)
mE, mP = max(E), max(rate(t) for t in T)
d = Diagram(640, 310)
f = d.axes(60, 250, 540, 190, [(i / 4, str(i * 10)) for i in range(5)], [(0, "0"), (1, "1")],
           "time (minutes)", "")
d.text(60, 20, "Brightness relative to maximum", bold=True, anchor="start")
d.box(60 + 540 * 3 / 40, 60, 540 * 9.5 / 40, 190, fill=PALE["grey"], stroke="none", lw=0)
d.lines, d.shapes = d.shapes + d.lines, []
d.line([f(t / 40, rate(t) / mP) for t in T[:61]], color=RED, lw=2.2)
d.line([f(t / 40, v / mE) for t, v in list(zip(T, E))[::2]], color=BLUE, lw=2.4, dash="8 4")
d.text(164, 46, "impulsive phase", size=13)
d.text(330, 46, "gradual phase", size=13)
d.text(238, 225, "hard X-rays: heating rate", size=13, color=RED, anchor="start")
d.text(330, 105, "soft X-rays: heat stored in the loops", size=13, color=BLUE, anchor="start")
d.save(__file__)
