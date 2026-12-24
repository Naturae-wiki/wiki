"""Rate code, timing code and population code.

Used by content/neuroscience/circuits-and-plasticity/neural-coding.md.
Top left: random (Poisson) spike trains at 20 and 40 spikes/s for 0.5 s, fixed seed.
Bottom left: trains with the same number of spikes but a different first-spike latency (drawn by hand rule + jitter).
Right: eight cells with rate 20 + 15 cos(60 deg - preferred) and the sum of their vectors.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/circuits-and-plasticity/neural-coding.py
"""
import random
from math import cos, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     "<defs>" + "".join(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="{m}" markerHeight="{m}" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for n, c, m in (("b", BLUE, 6), ("r", RED, 5))) + "</defs>"]
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


X0, PX = 86, 0.44  # px per ms
random.seed(60)  # a seed whose counts are close to the expected 10 and 20


def rows(y, trains, c):
    d = ""
    for k, tr in enumerate(trains):
        yy = y + 15 * k
        o.append(f'<path d="M{X0} {yy + 12}H{round(X0 + 500 * PX)}" stroke="{INK}" stroke-opacity=".25"/>')
        d += "".join(f"M{round(X0 + t * PX)} {yy + 1}v10" for t in tr)
    o.append(f'<path d="{d}" stroke="{c}" stroke-width="1.8"/>')


def poisson(rate):
    t, out = 0, []
    while True:
        t += random.expovariate(rate / 1000)
        if t > 500:
            return out
        out.append(t)


counts = {}
text(10, 18, "Rate code: how many spikes", extra=B)
for y, rate, name, c in ((30, 20, "stimulus A", BLUE), (92, 40, "stimulus B", GREEN)):
    trs = [poisson(rate) for _ in range(3)]
    counts[name] = [len(t) for t in trs]
    rows(y, trs, c)
    text(10, y + 26, name, c=c)
    for k, t in enumerate(trs):
        text(316, y + 11 + 15 * k, str(len(t)), "start", c)
text(316, 24, "spikes")
text(10, 184, "Timing code: when they come", extra=B)
for y, lat, name, c in ((196, 40, "stimulus C", BLUE), (258, 160, "stimulus D", GREEN)):
    trs = []
    for _ in range(3):
        first = lat + random.gauss(0, 4)
        trs.append([first] + [first + g + random.gauss(0, 14) for g in (70, 150, 260)])
    rows(y, trs, c)
    text(10, y + 26, name, c=c)
    for k, t in enumerate(trs):
        text(316, y + 11 + 15 * k, str(len(t)), "start", c)
o.append(f'<path d="M{X0} 314H{X0 + 220}M{X0} 310v8M{X0 + 220} 310v8" stroke="{INK}" fill="none"/>')
text(X0, 332, "stimulus", "middle")
text(X0 + 220, 332, "0.5 s", "middle")
# right
text(380, 18, "Population code: which cells", extra=B)
CX, CY, S = 510, 186, 3.4
th, sx, sy = 60, 0, 0
for k in range(8):
    p = 45 * k
    r = 20 + 15 * cos(radians(th - p))
    ux, uy = cos(radians(p)), sin(radians(p))
    sx, sy = sx + r * ux, sy + r * uy
    o.append(f'<path d="M{CX} {CY}L{round(CX + S * r * ux)} {round(CY - S * r * uy)}" stroke="{BLUE}" stroke-width="2" marker-end="url(#b)"/>')
    q = S * r + 15
    text(round(CX + q * ux), round(CY - q * uy + 4), f"{r:.0f}", "middle", BLUE)
print(counts, hypot(sx, sy), sx, sy)
L = 2.5
o.append(f'<path d="M{CX} {CY}L{round(CX + L * sx)} {round(CY - L * sy)}" stroke="{RED}" stroke-width="5" marker-end="url(#r)"/>')
text(round(CX + L * sx) + 10, round(CY - L * sy) - 2, "sum: 60\u00b0", c=RED)
text(CX, 312, "thin: firing rate of each cell, along the", "middle")
text(CX, 327, "direction it prefers (spikes per second)", "middle")
text(CX, 342, "thick: vector sum (scaled down)", "middle", RED)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
