"""Kuhn's cycle, and a pair of rival solutions of one anomaly.

Left: the sequence normal science, anomalies, crisis, revolution, new normal science.
Right: extra perihelion advance per century for Mercury, Venus and Earth from general relativity and
from Hall's modified exponent, which is tuned to Mercury; the two part company on the other planets.
Used by content/history-and-philosophy-of-physics/philosophy-of-physics/kuhn-and-scientific-revolutions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/philosophy-of-physics/kuhn-cycle-and-perihelion.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 320
GM, C, ARC = 1.32712440018e20, 299792458, 180 / pi * 3600
PLANETS = [("Mercury", 5.7909e10, 0.2056, 87.969), ("Venus", 1.0821e11, 0.0068, 224.70),
           ("Earth", 1.4960e11, 0.0167, 365.26)]    # semi-major axis (m), eccentricity, period (days)
gr = [6 * pi * GM / (C**2 * a * (1 - e * e)) * ARC * 36525 / t for _, a, e, t in PLANETS]
hall = [gr[0] * PLANETS[0][3] / t for *_, t in PLANETS]     # same advance per orbit for all

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- Left: cycle ---
CX, CY, RX, RY = 178, 158, 112, 104
BOX = [(-90, ["Normal science", "under a paradigm"]), (0, ["Anomalies", "pile up"]),
       (90, ["Crisis: rival", "proposals"]), (180, ["Revolution:", "new paradigm"])]
for i, (deg, _) in enumerate(BOX):
    a0, a1 = (deg + (38, 18)[i % 2]) * pi / 180, (deg + (68, 48)[i % 2]) * pi / 180
    p0, p1 = [(CX + RX * cos(a), CY + RY * sin(a)) for a in (a0, a1)]
    dx, dy = -RX * sin(a1), RY * cos(a1)
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    o.append(f'<path d="M{p0[0]:.1f} {p0[1]:.1f}A{RX} {RY} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
             f'<path d="M{p1[0] + 9 * ux:.1f} {p1[1] + 9 * uy:.1f}L{p1[0] - 5 * uy:.1f} {p1[1] + 5 * ux:.1f}L{p1[0] + 5 * uy:.1f} {p1[1] - 5 * ux:.1f}z"/>')
for deg, lines in BOX:
    x, y = CX + RX * cos(deg * pi / 180), CY + RY * sin(deg * pi / 180)
    o.append(f'<rect x="{x - 62:.1f}" y="{y - 21:.1f}" width="124" height="42" rx="6" fill="white" stroke="{INK}"/>')
    o += [f'<text x="{x:.1f}" y="{y - 3 + 16 * i:.1f}" text-anchor="middle">{s}</text>' for i, s in enumerate(lines)]
# --- Right: bars ---
X0, X1, Y0, Y1 = 420, 706, 262, 62
o.append(f'<path d="M{X0} {Y1 - 8}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')


def py(v):
    return Y0 - v / 45 * (Y0 - Y1)


for v in (0, 10, 20, 30, 40):
    o.append(f'<path d="M{X0} {py(v):.1f}h-5" stroke="{INK}"/><text x="{X0 - 9}" y="{py(v) + 4:.1f}" text-anchor="end">{v}</text>')
for i, (name, *_) in enumerate(PLANETS):
    x = X0 + 14 + 94 * i
    for j, (v, color, dash) in enumerate(((gr[i], RED, ""), (hall[i], BLUE, "4 3"))):
        style = f'fill="{color}"' if not dash else f'fill="white" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"'
        o.append(f'<rect x="{x + 38 * j}" y="{py(v):.1f}" width="32" height="{Y0 - py(v):.1f}" {style}/>'
                 f'<text x="{x + 38 * j + 16}" y="{py(v) - 5:.1f}" text-anchor="middle">{v:.1f}</text>')
    o.append(f'<text x="{x + 35}" y="{Y0 + 18}" text-anchor="middle">{name}</text>')
o.append(f'<text transform="translate(384 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">extra advance (arcsec per century)</text>')
o.append(f'<rect x="530" y="66" width="16" height="12" fill="{RED}"/><text x="553" y="76">general relativity</text>'
         f'<rect x="530" y="88" width="16" height="12" fill="white" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 3"/>'
         f'<text x="553" y="98">Hall: exponent tuned</text><text x="553" y="114">to fit Mercury</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
