"""Kepler's second and third laws: equal areas on an ellipse, and T against a for the planets.
Used by content/mechanics/gravitation-and-central-forces/keplers-laws.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/kepler-areas-and-periods.py
"""
from math import cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

# --- Left: ellipse of eccentricity 0.5 with three sectors, each swept in T / 12 ---
E, A = 0.5, 124             # eccentricity and semi-major axis in pixels
CX, CY = 142, 158
B = A * sqrt(1 - E * E)


def anomaly(m):
    """Solve Kepler's equation m = u - E sin u for the eccentric anomaly u (Newton's method)."""
    u = m
    for _ in range(30):
        u -= (u - E * sin(u) - m) / (1 - E * cos(u))
    return u


def at(t):
    """Position at time t (fraction of the period, 0 at perihelion). The Sun is at (CX + A E, CY)."""
    u = anomaly(2 * pi * t)
    return CX + A * cos(u), CY - B * sin(u)


SUN = (CX + A * E, CY)
for t0, color in ((-1 / 24, RED), (0.2, GREEN), (11 / 24, BLUE)):
    pts = [SUN] + [at(t0 + i / 12 / 12) for i in range(13)]
    out.append(line(pts, color, 1.2, "", color, True).replace("<path", '<path fill-opacity="0.3"'))
out.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{A}" ry="{B:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
out.append(line([(CX - A, CY), (CX + A, CY)], width=0.8, dash="2 4"))
for i in range(12):
    x, y = at(i / 12 - 1 / 24)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{INK}"/>')
out.append(f'<circle cx="{SUN[0]}" cy="{SUN[1]}" r="8" fill="{OCHRE}" stroke="{INK}"/>')
out.append(text(SUN[0] - 2, CY + 24, "Sun", anchor="middle"))
out.append(text(CX + 0.95 * A, CY + 0.95 * B, "perihelion", RED, "middle"))
out.append(text(CX - 0.88 * A, CY - 0.92 * B, "aphelion", BLUE, "middle"))
out.append(line([(CX - A, CY + B + 14), (CX, CY + B + 14)], width=1))
out.append(line([(CX - A, CY + B + 9), (CX - A, CY + B + 19)], width=1))
out.append(line([(CX, CY + B + 9), (CX, CY + B + 19)], width=1))
out.append(text(CX - A / 2, CY + B + 29, f"semi-major axis {it('a')}", anchor="middle"))
out.append(text(CX, 20, "shaded sectors: equal areas, equal times", anchor="middle"))

# --- Right: periods of the planets ---
PLANETS = [("Mercury", 0.38710, 87.9693), ("Venus", 0.72333, 224.7008), ("Earth", 1, 365.2564),
           ("Mars", 1.52366, 686.9796), ("Jupiter", 5.20336, 4332.8201), ("Saturn", 9.53707, 10775.599),
           ("Uranus", 19.1913, 30687.153), ("Neptune", 30.0690, 60190.03)]


def px(a):
    return 372 + (log10(a) + 0.7) / 2.4 * 274


def py(t):
    return 278 - (log10(t) + 1) / 3.6 * 262


out.append(line([(px(0.2), 16), (px(0.2), 278), (px(50), 278)], width=1))
for a in (0.3, 1, 3, 10, 30):
    out.append(line([(px(a), 278), (px(a), 283)], width=1))
    out.append(text(px(a), 297, a, anchor="middle"))
for t in (0.1, 1, 10, 100):
    out.append(line([(px(0.2), py(t)), (px(0.2) - 5, py(t))], width=1))
    out.append(text(px(0.2) - 8, py(t) + 4, t, anchor="end"))
out.append(line([(px(0.25), py(0.25**1.5)), (px(45), py(45**1.5))], BLUE, 1.8))
for name, a, days in PLANETS:
    x, y = px(a), py(days / 365.25)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{RED}"/>')
    if name == "Neptune":
        out.append(text(x - 9, y - 1, name, anchor="end"))
    else:
        out.append(text(x + 9, y + 10, name))
out.append(text(px(2.6), py(38), f"{it('T')} = {it('a')}", BLUE, "end")
           .replace("</text>", '<tspan dy="-5" font-size="11">3/2</tspan></text>'))
out.append(text(509, 318, f"semi-major axis {it('a')} (AU)", anchor="middle"))
out.append(f'<text transform="translate(328 147) rotate(-90)" text-anchor="middle" fill="{INK}">period {it("T")} (years)</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
