"""Six classical treatments of a grass coleoptile lit from the left; bent ones are circular arcs
with the angle from the growth model (elongation difference / width).
Used by botany/plant-physiology/tropisms."""
import sys
from math import cos, sin, radians
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN

THETA = 6 * (0.06 - 0.04) / 1.2 * 5   # rad after 5 h: zone 6 mm, width 1.2 mm
fig = Svg(660, 360, font=14)
W, L, BASE = 22, 95, 235
cases = [("intact", "bends", 1, None), ("tip cut off", "straight", 0, "cut"),
         ("gelatin", "bends", 1, "gel"), ("mica, full", "straight", 0, "full"),
         ("mica, shaded", "straight", 0, "right"), ("mica, lit side", "bends", 1, "left")]


def point(s, off, bend, x):
    """Point at height s and offset off (right positive) of an arc bending to the left."""
    a = THETA * s / L if bend else 0
    r = L / THETA
    cx, cy = (x - r * (1 - cos(a)), BASE - r * sin(a)) if bend else (x, BASE - s)
    return cx + off * cos(a), cy - off * sin(a)


fig.text(330, 24, "Light from the left, each case after the same time", 15, weight="bold")
for i, (name, result, bend, mod) in enumerate(cases):
    x = 72 + 108 * i
    P = lambda s, o: point(s, o, bend, x)
    top = L if mod else L + 6
    side = [k * L / 10 for k in range(11)]
    body = [P(s, -W / 2) for s in side] + [P(s, W / 2) for s in reversed(side)]
    fig.path(body, INK, 1.6, fill="#dfeccf", close=True)
    if mod != "cut":
        gap = 5 if mod else 0
        a = THETA if bend else 0
        ex, ey = P(L, 0)
        ux, uy = -sin(a), -cos(a)
        vx, vy = cos(a), -sin(a)
        tip = []
        for k in range(13):
            t = radians(180 * k / 12)
            o, h = W / 2 * cos(t), gap + 24 * sin(t)
            tip.append((ex + o * vx + h * ux, ey + o * vy + h * uy))
        fig.path(tip, INK, 1.6, fill="#a9cf86", close=True)
        if mod:
            lo, hi = {"gel": (-14, 14), "full": (-14, 14), "right": (0, 16), "left": (-16, 0)}[mod]
            q = [(ex + o * vx + 2.5 * ux, ey + o * vy + 2.5 * uy) for o in (lo, hi)]
            fig.line(*q[0], *q[1], BLUE if mod == "gel" else RED, 5, "2 6" if mod == "gel" else None)
    fig.arrow(x - 56, 82, x - 28, 82, "#b07a10", 2)
    fig.line(x - 30, BASE, x + 30, BASE)
    fig.text(x, 262, name, 14)
    fig.text(x, 284, result, 14, GREEN if bend else RED, weight="bold")
fig.line(130, 322, 160, 322, BLUE, 5, "2 6")
fig.text(170, 327, "gelatin: lets solutes pass", 14, anchor="start")
fig.line(380, 322, 410, 322, RED, 5)
fig.text(420, 327, "mica: blocks solutes", 14, anchor="start")
fig.save(__file__)
