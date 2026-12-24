"""Two arguments from evidence of the scientific revolution.

Left: period against mean distance for the six planets known to Kepler, with the values he used in
1618, on logarithmic axes; the solid line has slope 3/2, the dashed and dotted ones slopes 1 and 2.
Right: Newton's Moon test. The fall of a body in one second at the Earth's surface and the fall of
the Moon in one minute, computed from modern values, are nearly the same length.
Used by content/history-and-philosophy-of-physics/history-of-physics/scientific-revolution.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/harmonic-law-and-moon-test.py
"""
from math import log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 320
X0, X1, Y0, Y1 = 56, 340, 266, 26           # left plot, pixels
A0, A1, T0, T1 = log10(0.3), log10(14), log10(0.15), log10(50)
# Planet, mean distance (Earth = 1), period in days: Kepler's values of 1618.
PLANETS = [("Mercury", 0.389, 87.77), ("Venus", 0.724, 224.70), ("Earth", 1, 365.25),
           ("Mars", 1.524, 686.95), ("Jupiter", 5.20, 4332.62), ("Saturn", 9.510, 10759.2)]
G_SURFACE = 9.81                            # m/s^2
R_MOON, T_MOON = 3.844e8, 27.322 * 86400    # m, s

fall_apple = 0.5 * G_SURFACE                                    # m, in 1 s
fall_moon = 0.5 * 4 * pi**2 * R_MOON / T_MOON**2 * 60**2        # m, in 60 s


def px(a):
    return X0 + (log10(a) - A0) / (A1 - A0) * (X1 - X0)


def py(t):
    return Y0 - (log10(t) - T0) / (T1 - T0) * (Y0 - Y1)


def line(slope, a, b, style):
    """Straight line T = a^slope through the Earth, between distances a and b."""
    return (f'<path d="M{px(a):.1f} {py(a**slope):.1f}L{px(b):.1f} {py(b**slope):.1f}" '
            f'fill="none" {style}/>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
for a in (0.5, 1, 2, 5, 10):
    o.append(f'<path d="M{px(a):.1f} {Y0}v4" stroke="{INK}"/>'
             f'<text x="{px(a):.1f}" y="{Y0 + 17}" text-anchor="middle">{a:g}</text>')
for t in (0.2, 0.5, 1, 2, 5, 10, 20):
    o.append(f'<path d="M{X0} {py(t):.1f}h-4" stroke="{INK}"/>'
             f'<text x="{X0 - 7}" y="{py(t) + 4:.1f}" text-anchor="end">{t:g}</text>')
o.append(line(1, 0.32, 4.7, f'stroke="{BLUE}" stroke-width="1.4" stroke-dasharray="7 4"'))
o.append(line(2, 0.52, 5.8, f'stroke="{GREEN}" stroke-width="1.4" stroke-dasharray="2 4"'))
o.append(line(1.5, 0.32, 12.5, f'stroke="{RED}" stroke-width="2"'))
for name, a, days in PLANETS:
    x, y = px(a), py(days / 365.25)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>')
    o.append(f'<text x="{x + 11:.1f}" y="{y + 15:.1f}">{name}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}" text-anchor="middle">'
         f'mean distance a (Earth = 1)</text>')
o.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         f'period T (years)</text>')
KEY = [(RED, 'stroke-width="2"', f'{it("T")} ∝ {it("a")}<tspan dy="-4" font-size="9">3/2</tspan>'),
       (BLUE, 'stroke-width="1.4" stroke-dasharray="7 4"', f'{it("T")} ∝ {it("a")}'),
       (GREEN, 'stroke-width="1.4" stroke-dasharray="2 4"', f'{it("T")} ∝ {it("a")}²')]
for i, (color, style, label) in enumerate(KEY):
    y = 36 + 19 * i
    o.append(f'<path d="M70 {y}h28" stroke="{color}" {style}/><text x="104" y="{y + 4}">{label}</text>')

# --- Right: Moon test. The two falls are drawn to one common scale. ---
S = 24                                      # pixels per metre of fall
TOP = 128
for x, fall, color, head, sub, where, dash in (
        (430, fall_apple, RED, "Stone", "falls for 1 s", "1 Earth radius", ""),
        (580, fall_moon, BLUE, "Moon", "falls for 60 s", "60 Earth radii", ' stroke-dasharray="6 3"')):
    yb = TOP + S * fall
    o.append(f'<g text-anchor="middle"><text x="{x}" y="42" font-weight="bold">{head}</text>'
             f'<text x="{x}" y="60">{where}</text><text x="{x}" y="76">from the centre,</text>'
             f'<text x="{x}" y="92">{sub}</text></g>')
    o.append(f'<path d="M{x - 40} {TOP}h80M{x - 40} {yb:.1f}h80" stroke="{INK}"/>')
    o.append(f'<path d="M{x} {TOP}V{yb - 9:.1f}" stroke="{color}" stroke-width="2.5"{dash}/>'
             f'<path d="M{x - 5} {yb - 10:.1f}h10l-5 10z" fill="{color}"/>')
    o.append(f'<circle cx="{x}" cy="{TOP}" r="{5 if head == "Stone" else 9}" fill="{color}"/>')
    o.append(f'<text x="{x + 10}" y="{(TOP + yb) / 2 + 4:.1f}">{fall:.2f} m</text>')
o.append(f'<text x="505" y="{Y0 + 12}" text-anchor="middle">force 60² times weaker,</text>'
         f'<text x="505" y="{Y0 + 28}" text-anchor="middle">time 60 times longer: same fall</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
