"""Top: growth rate per individual against temperature, alone and with a competitor, with the
fundamental and realised niche. Bottom: resource use curves of two species and their overlap.
Used by ecology/species-interactions/ecological-niche."""
import sys
from math import exp
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

fig = Svg(660, 560)
alone = lambda T: 0.6 * exp(-(T - 18) ** 2 / 50) - 0.2
both = lambda T: alone(T) - 0.3 * exp(-(T - 26) ** 2 / 32)


def edge(f, lo, hi):
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
    return lo


# top panel
X = lambda T: 80 + (T - 4) * 550 / 28
Y = lambda r: 170 - r * 300
fig.text(355, 20, "Growth rate per individual, r (per year)", weight="bold")
fig.line(80, 32, 80, 296)
fig.line(80, 296, 630, 296)
fig.line(80, Y(0), 630, Y(0), width=1.1)
for r in (-0.4, -0.2, 0, 0.2, 0.4):
    fig.line(75, Y(r), 80, Y(r))
    fig.text(70, Y(r) + 5, f"{r:g}".replace("-", "−"), size=13, anchor="end")
for T in range(5, 31, 5):
    fig.line(X(T), 296, X(T), 301)
    fig.text(X(T), 315, str(T), size=13)
fig.text(355, 334, "temperature (°C)")
Ts = [4 + 28 * i / 70 for i in range(71)]
fig.path([(X(T), Y(alone(T))) for T in Ts], BLUE, 2.4)
fig.path([(X(T), Y(both(T))) for T in Ts], RED, 2.4, dash="7 4")
fig.text(X(21.6), Y(0.36), "alone", color=BLUE, anchor="start")
fig.text(X(17.4), Y(0.13), "with competitor", color=RED)
for f, hi, y, c, s in ((alone, 30, 198, BLUE, "fundamental niche"), (both, 25, 234, RED, "realised niche")):
    a, b = edge(f, 5, 15), edge(f, 18, hi)
    fig.rect(X(a), y, X(b) - X(a), 9, fill=c, stroke=c)
    fig.text(X(15.5), y + 24, f"{s}, {a:.1f} to {b:.1f} °C", size=13, color=c)

# bottom panel
X2 = lambda x: 80 + x * 55
Y2 = lambda u: 505 - 115 * u
u = lambda x, m: exp(-(x - m) ** 2 / 2)
xs = [i / 7 for i in range(71)]
fig.text(355, 364, "Use of the resource", weight="bold")
fig.path([(X2(x), Y2(min(u(x, 4), u(x, 6)))) for x in xs], "none", 0, fill="#ddd3bf", close=True)
fig.path([(X2(x), Y2(u(x, 4))) for x in xs], GREEN, 2.4)
fig.path([(X2(x), Y2(u(x, 6))) for x in xs], OCHRE, 2.4, dash="7 4")
fig.line(80, 505, 630, 505)
for x in range(0, 11, 2):
    fig.line(X2(x), 505, X2(x), 510)
    fig.text(X2(x), 524, str(x), size=13)
fig.text(355, 545, "seed size (mm)")
fig.text(X2(2.6), Y2(0.75), "species 1", color=GREEN, anchor="end")
fig.text(X2(7.4), Y2(0.75), "species 2", color=OCHRE, anchor="start")
fig.arrow(X2(4), Y2(1.07), X2(6), Y2(1.07), both=True)
fig.text(X2(5), Y2(0.9), "d", italic=True)
fig.text(X2(5), Y2(0.2), "overlap", size=13)
fig.save(__file__)
