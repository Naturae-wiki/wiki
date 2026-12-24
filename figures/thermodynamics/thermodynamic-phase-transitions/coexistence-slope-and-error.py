"""Left: the step (dT, dp) along a coexistence curve used in the derivation.
Right: error of the integrated Clausius-Clapeyron formula for the vapour pressure of water, with
constant L = 40.65 kJ/mol and with L falling linearly by 41.3 J/mol per kelvin, against the
tabulated values (Lide 2005, as listed on Wikipedia, "Vapour pressure of water").
Used by content/thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/coexistence-slope-and-error.py
"""
from math import exp, hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def curve(points, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * v:.1f} {by + 3.5 * u:.1f}'
               f'L{bx + 3.5 * v:.1f} {by - 3.5 * u:.1f}Z" fill="{color}"/>')


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def vtext(x, y, s):
    """Text turned a quarter turn, for vertical axes."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


# --- Left: geometry of the derivation ---
path("M40 30V262H300")


def coexist(x):
    """Schematic coexistence curve in pixels."""
    return 246 - 26 * exp((x - 60) / 105)


curve([(x, coexist(x)) for x in range(60, 281, 10)], INK, 2.4)
xa, xb = 160, 235
ya, yb = coexist(xa), coexist(xb)
path(f"M{xa} {ya:.1f}H{xb}V{yb:.1f}", RED, 1.5, "5 3")
dot(xa, ya, 5)
dot(xb, yb, 5)
text((xa + xb) / 2, ya + 16, f'd{it("T")}', "middle", RED)
text(xb + 7, (ya + yb) / 2 + 4, f'd{it("p")}', "start", RED)
text(xa - 9, ya - 7, f'{it("μ")}₁ = {it("μ")}₂', "end")
text(xb - 9, yb - 16, f'{it("μ")}₁ + d{it("μ")}₁ = {it("μ")}₂ + d{it("μ")}₂', "end")
text(74, 128, "phase 1", "start", BLUE)
text(74, 144, "(liquid)", "start", BLUE)
text(212, 238, "phase 2 (vapour)", "middle", OCHRE)
text(170, 290, f'temperature {it("T")}', "middle")
vtext(26, 146, f'pressure {it("p")}')

# --- Right: error of the formula ---
DATA = ((0, .6113), (10, 1.2281), (20, 2.3388), (30, 4.2455), (40, 7.3814), (50, 12.344), (60, 19.932),
        (70, 31.176), (80, 47.373), (90, 70.117), (100, 101.32))      # Celsius, kPa
R, L, D, T0, P0 = 8.314462618, 40650.0, 41.3, 373.15, 101.325


def constant(T):
    return P0 * exp(-L / R * (1 / T - 1 / T0))


def linear(T):
    return P0 * exp(-(L + D * T0) / R * (1 / T - 1 / T0) - D / R * log(T / T0))


X0, X1, Y0, Y1 = 382, 640, 262, 30


def px(c):
    return X0 + c / 100 * (X1 - X0)


def py(e):
    return Y0 - (e + 2) / 42 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(c):.1f} {Y0}v4" for c in range(0, 101, 20))
     + "".join(f"M{X0} {py(e):.1f}h-4" for e in (0, 10, 20, 30, 40)))
path(f"M{X0} {py(0):.1f}H{X1}", INK, 1, "2 3")
for fn, color, dash, square in ((constant, RED, "", False), (linear, BLUE, "7 4", True)):
    pts = [(px(c), py(100 * (fn(c + 273.15) / p - 1))) for c, p in DATA]
    curve(pts, color, 2, dash)
    for x, y in pts:
        if square:
            out.append(f'<rect x="{x - 3.5:.1f}" y="{y - 3.5:.1f}" width="7" height="7" fill="{color}"/>')
        else:
            dot(x, y, 4, color)
text(px(21), py(24), f'constant {it("L")}', "start", RED)
text(px(3), py(7.5), f'{it("L")} falling with {it("T")}', "start", BLUE)
for c in range(0, 101, 20):
    text(px(c), Y0 + 17, c, "middle")
for e in (0, 10, 20, 30, 40):
    text(X0 - 8, py(e) + 4, e, "end")
text((X0 + X1) / 2, Y0 + 38, "temperature (°C)", "middle")
vtext(345, 146, "error in vapour pressure (%)")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
