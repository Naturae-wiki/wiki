"""The van der Pol oscillator with mu = 1: two starts, one limit cycle.

Left: phase plane; right: the displacement against time for the same two starts.
Used by content/mechanics/nonlinear-dynamics-and-chaos/limit-cycles.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/van-der-pol-cycle.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=None, extra=""):
    fill = f' fill="{color}"' if color else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}{extra}>{s}</text>')


def line(pts, color=INK, w=1.6, dash="", extra=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def head(x, y, dx, dy, color=INK, s=5):
    """Arrowhead at pixel (x, y) pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<path d="M{x + a:.1f} {y + b:.1f}L{x - a - b * .8:.1f} {y - b + a * .8:.1f}'
               f'L{x - a + b * .8:.1f} {y - b - a * .8:.1f}z" fill="{color}"/>')


def dot(x, y, color=INK, filled=True, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else "#fff"}" '
               f'stroke="{color}" stroke-width="1.6"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


def rk4(f, s, h):
    """One fourth-order Runge-Kutta step."""
    a = f(s)
    b = f([x + h / 2 * k for x, k in zip(s, a)])
    c = f([x + h / 2 * k for x, k in zip(s, b)])
    d = f([x + h * k for x, k in zip(s, c)])
    return [x + h / 6 * (p + 2 * q + 2 * r + t) for x, p, q, r, t in zip(s, a, b, c, d)]


MU = 1.0
CX, Y0, S = 172, 168, 45       # left panel: pixel centre and scale
TX, ST, SV = 366, 11.8, 45     # right panel: origin of time, pixels per unit time and per unit x


def f(s):
    return [s[1], MU * (1 - s[0] ** 2) * s[1] - s[0]]


def run(s, t, every=10, h=.01):
    pts = [tuple(s)]
    for k in range(1, int(t / h) + 1):
        s = rk4(f, s, h)
        if k % every == 0:
            pts.append(tuple(s))
    return pts


def to(q):
    return CX + S * q[0], Y0 - S * q[1]


out.append(f'<rect x="{CX - S}" y="28" width="{2 * S}" height="280" fill="{OCHRE}" fill-opacity=".18"/>')
out.append(f'<path d="M42 28V308H302V28z" fill="none" stroke="{INK}"/>')
text(CX, 20, "energy fed in", "middle", OCHRE)
text(50, 46, "taken out")
text(293, 300, "taken out", "end")
for v in range(-2, 3):
    text(CX + S * v, 324, str(v).replace("-", "−"), "middle")
    text(35, Y0 - S * v + 4, str(v).replace("-", "−"), "end")
    out.append(f'<path d="M{CX + S * v} 308v4M42 {Y0 - S * v}h-4" stroke="{INK}"/>')
text(CX, 342, f"displacement {it('x')}", "middle")
out.append(f'<text transform="translate(14 {Y0}) rotate(-90)" text-anchor="middle">velocity {it("x")}′</text>')
STARTS = (([.15, 0.0], BLUE, "", "inside"), ([-2.6, 2.2], RED, "6 3", "outside"))
cyc = run(run([2, 0], 40)[-1], 6.6633, 14)
line([to(q) for q in cyc + cyc[:1]], INK, 4, extra=' stroke-opacity=".35"')
for s, c, d, _ in STARTS:
    pts = run(s, 11 if c == BLUE else 7, 11)
    line([to(q) for q in pts], c, 1.6, d)
    for k in ((36, 58) if c == BLUE else (3, 9)):
        a, b = to(pts[k]), to(pts[k + 1])
        head(*b, b[0] - a[0], b[1] - a[1], c)
    dot(*to(s), c, r=3.5)
dot(CX, Y0, INK, False, 4)

# --- Right: time series ---
x1 = TX + 24 * ST
out.append(f'<path d="M{TX} 28V308H{x1}V28z" fill="none" stroke="{INK}"/>')
for v in (-2, 2):
    line([(TX, Y0 - SV * v), (x1, Y0 - SV * v)], INK, 1, "2 4")
for v in range(-2, 3):
    text(TX - 7, Y0 - SV * v + 4, str(v).replace("-", "−"), "end")
for t in range(0, 25, 4):
    out.append(f'<path d="M{TX + ST * t} 308v4" stroke="{INK}"/>')
    text(TX + ST * t, 324, str(t), "middle")
for s, c, d, _ in STARTS:
    line([(TX + ST * .15 * k, Y0 - SV * q[0]) for k, q in enumerate(run(s, 24, 15))], c, 1.6, d)
text((TX + x1) / 2, 342, f"time {it('t')}", "middle")
line([(TX + 12, 20), (TX + 40, 20)], BLUE)
text(TX + 45, 24, "from inside")
line([(TX + 140, 20), (TX + 168, 20)], RED, 1.6, "6 3")
text(TX + 173, 24, "from outside")
out.append(f'<text transform="translate({TX - 28} {Y0}) rotate(-90)" text-anchor="middle">{it("x")}</text>')
save(660, 352)
