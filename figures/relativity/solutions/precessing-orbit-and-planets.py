"""Perihelion precession in the Schwarzschild metric.

Left: exact bound orbit with perihelion 12 r_s and aphelion 36 r_s (e = 0.5), three radial periods,
from (du/dphi)^2 = r_s (u - u1)(u2 - u)(u3 - u), u = 1/r, with u1 + u2 + u3 = 1/r_s. Writing
u = (u1+u2)/2 - (u2-u1)/2 cos(x) gives dphi/dx = 1/sqrt(r_s (u3 - u)), integrated numerically.
Right: advance per century, 6 pi GM/(c^2 a (1-e^2)) per orbit, for the four inner planets.
Used by content/relativity/solutions/perihelion-precession.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/precessing-orbit-and-planets.py
"""
from math import cos, degrees, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340
XC, YC, S = 178, 112, 4.6            # centre of the orbit and pixels per r_s
U1, U2 = 1 / 36, 1 / 12              # aphelion and perihelion, in units of 1/r_s
U3 = 1 - U1 - U2
K = 1.32712440e20 / 299792458**2     # GM/c^2 of the Sun, m
AU = 1.495978707e11
# name, semi-major axis (AU), eccentricity, period (days)
PLANETS = [("Mercury", 0.387098, 0.20563, 87.969), ("Venus", 0.723332, 0.006772, 224.701),
           ("Earth", 1.0, 0.0167086, 365.256), ("Mars", 1.52368, 0.0934, 686.98)]


def orbit(turns, start=pi, n=600):
    """Points (r, phi) from one perihelion (x = pi) over a number of radial periods."""
    phi, pts, h = 0.0, [], 2 * pi * turns / n
    for i in range(n + 1):
        x = start + i * h
        pts.append((1 / ((U1 + U2) / 2 - (U2 - U1) / 2 * cos(x)), phi))
        xm = x + h / 2               # midpoint rule
        phi += h / sqrt(U3 - (U1 + U2) / 2 + (U2 - U1) / 2 * cos(xm))
    return pts


def advance(a, e, days):
    return degrees(6 * pi * K / (a * AU * (1 - e * e))) * 3600 * 36525 / days


def rx(a):
    return 420 + (log10(a) - log10(0.3)) / log10(2 / 0.3) * 235


def ry(v):
    return 280 - log10(v) / 2 * 240


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: orbit ---
pts = orbit(3)
STEP = pts[200][1] - 2 * pi          # advance per radial period
xy = [(XC + S * r * cos(f), YC - S * r * sin(f)) for r, f in pts]
out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in xy[::2])}" '
           f'fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-linejoin="round"/>')
out.append(f'<circle cx="{XC}" cy="{YC}" r="{S:.1f}" fill="{INK}"/>')
for k in range(3):
    f = k * STEP
    x, y = XC + S * 12 * cos(f), YC - S * 12 * sin(f)
    out.append(f'<path d="M{XC} {YC}L{x:.1f} {y:.1f}" stroke="{RED}" stroke-dasharray="4 3"/>')
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>')
    out.append(text(XC + S * 15.5 * cos(f), YC - S * 15.5 * sin(f) + 5, str(k + 1), MID + f' fill="{RED}"'))
out.append(text(165, 322, f"advance {degrees(STEP):.0f}° per orbit", MID))
# --- right: planets ---
out.append(f'<path d="M420 280H655M420 280V40" stroke="{INK}" fill="none"/>')
for v in (1, 10, 100):
    out.append(f'<path d="M420 {ry(v):.0f}h-5" stroke="{INK}"/>' + text(411, ry(v) + 5, str(v), END))
for a in (0.3, 0.5, 1, 2):
    out.append(f'<path d="M{rx(a):.1f} 280v5" stroke="{INK}"/>' + text(rx(a), 299, f"{a:g}", MID))
line = [(a, advance(a, 0, 365.256 * a**1.5)) for a in (0.3, 2)]
out.append(f'<path d="M{rx(line[0][0]):.1f} {ry(line[0][1]):.1f}L{rx(1.5237):.1f} '
           f'{ry(advance(1.5237, 0, 365.256 * 1.5237**1.5)):.1f}" stroke="{INK}" stroke-dasharray="6 4"/>')
for name, a, e, days in PLANETS:
    v = advance(a, e, days)
    out.append(f'<circle cx="{rx(a):.1f}" cy="{ry(v):.1f}" r="4.5" fill="{RED}"/>')
    left = name == "Mars"
    out.append(text(rx(a) + (-10 if left else 10), ry(v) + (6 if left else -4), f"{name} {v:.1f}", END if left else ""))
out.append(text(395, 22, "advance, arcseconds per century"))
out.append(text(537, 322, "semi-major axis, AU", MID))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"advance {degrees(STEP):.2f} degrees per orbit")
