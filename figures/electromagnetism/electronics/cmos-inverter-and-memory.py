"""CMOS inverter, its transfer curve, and the memory made by closing two inverters in a ring.

Left: the circuit. Centre: output against input voltage for matched square-law transistors
(supply 3.3 V, thresholds 0.7 V), with the two points of slope -1. Right: the same curve and its
mirror image, for two inverters each driving the other; they cross at three points.
Used by content/electromagnetism/electronics/digital-electronics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electronics/cmos-inverter-and-memory.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def line(points, color=INK, width=1.5, dash=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="start", size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    text(0, 0, s, anchor="middle", extra=f' transform="translate({x} {y}) rotate(-90)"')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(a, b, after=""):
    """Symbol with a subscript, then more text back on the baseline."""
    return f'{it(a)}<tspan font-size="10" dy="4">{b}</tspan><tspan dy="-4">{after}</tspan>'


def dot(x, y, color=INK, r=3, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def box(x, y, w, h, color=INK):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{color}" '
               f'stroke-width="1.5"/>')


def head(x, y, d, color=INK):
    """Arrowhead with its tip at (x, y), pointing r, l, u or d."""
    p = {"r": "-9 -4v8", "l": "9 -4v8", "u": "-4 9h8", "d": "-4 -9h8"}[d]
    out.append(f'<path d="M{x:.1f} {y:.1f}l{p}z" fill="{color}"/>')


W, H = 660, 285
VDD, VT = 3.3, 0.7


def pull_up(vin, vout):
    """Current of the p-type transistor, in units of k."""
    a, u = VDD - vin - VT, VDD - vout
    return 0 if a <= 0 else a * a / 2 if u >= a else a * u - u * u / 2


def pull_down(vin, vout):
    """Current of the n-type transistor, in units of k: the mirror image."""
    return pull_up(VDD - vin, VDD - vout)


def vout(vin):
    """Output at which the two currents are equal, by bisection."""
    lo, hi = 0.0, VDD
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pull_up(vin, mid) > pull_down(vin, mid) else (lo, mid)
    return (lo + hi) / 2


# --- Left: circuit ---
for y, name, src in ((95, "p", 0), (185, "n", 1)):
    line([(88, y - 20), (88, y + 20)], width=2)                    # channel
    line([(80, y - 14), (80, y + 14)], width=2)                    # gate
    line([(88, y - 14), (110, y - 14)])
    line([(88, y + 14), (110, y + 14)])
    text(118, y + 5, name)
dot(76, 95, r=3.5, fill="#fff")
line([(72.5, 95), (50, 95), (50, 185), (80, 185)])
line([(25, 140), (50, 140)])
line([(110, 81), (110, 50)])
line([(96, 50), (124, 50)], width=2)
line([(110, 109), (110, 171)])
line([(110, 140), (145, 140)])
line([(110, 199), (110, 226)])
for i in range(3):
    line([(98 + 4 * i, 226 + 5 * i), (122 - 4 * i, 226 + 5 * i)])
dot(50, 140)
dot(110, 140)
text(99, 40, sub("V", "DD"))
text(22, 130, sub("V", "in"), RED)
text(124, 132, sub("V", "out"), BLUE)
text(85, 16, "inverter", anchor="middle")


def axes(x0, title, xl, yl):
    line([(x0, 45), (x0, 225), (x0 + 180, 225)], width=1)
    for v in (0, 1, 2, 3):
        line([(x0 + v * S, 225), (x0 + v * S, 229)], width=1)
        line([(x0 - 4, 225 - v * S), (x0, 225 - v * S)], width=1)
        text(x0 + v * S, 243, v, anchor="middle")
        text(x0 - 8, 225 - v * S + 4, v, anchor="end")
    text(x0 + 88, 266, xl, anchor="middle")
    vtext(x0 - 25, 135, yl)
    text(x0 + 88, 16, title, anchor="middle")


S = 52                                                              # pixels per volt
vs = [VDD * i / 60 for i in range(61)]
vs = sorted(vs + [VDD / 2 - 1e-4, VDD / 2 + 1e-4]
            + [VDD / 2 + s * d for s in (1, -1) for d in (0.01, 0.025, 0.04)])
curve = [(v, vout(v)) for v in vs]

# --- Centre: transfer curve ---
X = 210
axes(X, "transfer curve", "input (V)", "output (V)")
line([(X + a * S, 225 - b * S) for a, b in curve], RED, 2.2)
for vin in ((3 * VDD + 2 * VT) / 8, (5 * VDD - 2 * VT) / 8):
    line([(X + vin * S, 225), (X + vin * S, 225 - vout(vin) * S)], BLUE, 1.2, "3 3")
    dot(X + vin * S, 225 - vout(vin) * S, BLUE, 3.5)
text(X + 1.41 * S - 25, 212, sub("V", "IL"), BLUE)
text(X + 1.89 * S + 9, 200, sub("V", "IH"), BLUE)
text(X + 5, 40, "output high")
text(X + 180, 175, "output low", anchor="end")

# --- Right: two inverters in a ring ---
X = 455
axes(X, "two inverters in a ring", "output of inverter 2 (V)", "output of inverter 1 (V)")
line([(X + a * S, 225 - b * S) for a, b in curve], RED, 2.2)
line([(X + b * S, 225 - a * S) for a, b in curve], BLUE, 2.2, "6 4")
dot(X, 225 - VDD * S, INK, 5)
dot(X + VDD * S, 225, INK, 5)
dot(X + VDD / 2 * S, 225 - VDD / 2 * S, INK, 5, "#fff")
text(X + 10, 47, "stores 0")
text(X + VDD * S - 8, 208, "stores 1", anchor="end")
text(X + VDD / 2 * S + 9, 225 - VDD / 2 * S - 9, "unstable")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
