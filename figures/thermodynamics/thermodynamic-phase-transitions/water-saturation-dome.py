"""Pressure-volume diagram of water with both axes logarithmic: the saturation dome and three isotherms.

Saturation pressure and densities from the IAPWS auxiliary equations. Outside the dome the liquid
branch is drawn vertical (its compression is invisible at this scale) and the vapour branch uses
p v = R T (1 + B / v), with B fixed so that the curve meets the dome.
The mark on the 200 C isotherm is the worked example: 1 kg in 0.050 m3.
Used by content/thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/water-saturation-dome.py
"""
from math import exp, hypot, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 340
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



def p_sat(T):
    """Vapour pressure of water in Pa, IAPWS auxiliary equation."""
    t = 1 - T / 647.096
    return 22.064e6 * exp(647.096 / T * (
        -7.85951783 * t + 1.84408259 * t**1.5 - 11.7866497 * t**3 + 22.6807411 * t**3.5
        - 15.9618719 * t**4 + 1.80122502 * t**7.5))


def v_liq(T):
    t = 1 - T / 647.096
    return 1 / (322 * (1 + 1.99274064 * t**(1 / 3) + 1.09965342 * t**(2 / 3) - 0.510839303 * t**(5 / 3)
                       - 1.75493479 * t**(16 / 3) - 45.5170352 * t**(43 / 3) - 6.7469445e5 * t**(110 / 3)))


def v_vap(T):
    t = 1 - T / 647.096
    return 1 / (322 * exp(-2.0315024 * t**(1 / 3) - 2.6830294 * t**(2 / 3) - 5.38626492 * t**(4 / 3)
                          - 17.2991605 * t**3 - 44.7586581 * t**(37 / 6) - 63.9201063 * t**(71 / 6)))


X0, X1, Y0, Y1 = 80, 630, 285, 20


def px(v):
    return X0 + (log10(v) + 3.6) / 4.4 * (X1 - X0)


def py(p):
    return Y0 - (log10(p) - 4.5) / 3.2 * (Y0 - Y1)


Tc = 647.096
Ts = [343 + (Tc - 343) * (1 - (1 - i / 45) ** 2) for i in range(46)]
dome = [(px(v_liq(T)), py(p_sat(T))) for T in Ts] + [(px(v_vap(T)), py(p_sat(T))) for T in reversed(Ts)]
out.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in dome) + f'Z" fill="{OCHRE}" fill-opacity="0.13"/>')
curve(dome, INK, 2)
path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(10**k):.1f} {Y0}v4" for k in (-3, -2, -1, 0))
     + "".join(f"M{X0} {py(10**k):.1f}h-4" for k in (5, 6, 7)))
for C, color, dash in ((100, BLUE, "9 4"), (200, RED, ""), (300, GREEN, "3 3")):
    T = C + 273.15
    p, vl, vg = p_sat(T), v_liq(T), v_vap(T)
    RT = 461.52 * T
    B = vg * (p * vg / RT - 1)
    pts = [(px(vl), Y1 + 4), (px(vl), py(p)), (px(vg), py(p))]
    v = vg
    while True:
        v *= 1.12
        q = RT / v * (1 + B / v)
        if px(v) > X1 or q < 10**4.52:
            break
        pts.append((px(v), py(q)))
    curve(pts, color, 2, dash)
    dot(px(vl), py(p), 3.5, color)
    dot(px(vg), py(p), 3.5, color)
text(px(0.03), py(p_sat(373.15)) - 7, "100 °C", "middle", BLUE)
text(px(0.0035), py(p_sat(473.15)) - 7, "200 °C", "middle", RED)
text(px(0.0052), py(p_sat(573.15)) + 16, "300 °C", "middle", GREEN)
x, y = px(1 / 322), py(22.064e6)
out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{INK}"/>')
text(x + 10, y - 6, "critical point")
x, y = px(0.05), py(p_sat(473.15))
path(f"M{x:.1f} {y - 6:.1f}l5 6l-5 6l-5 -6Z", INK, 1, "", INK)
text(x, y + 20, "example", "middle")
text(px(0.0082), py(3.0e5), "liquid + vapour", "middle", INK, ' font-weight="bold"')
text(px(0.45), py(2.2e6), "vapour", "start", INK, ' font-weight="bold"')
text(X0 + 8, py(3.0e5), "liquid", "start", INK, ' font-weight="bold"')
for k, lab in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1")):
    text(px(10**k), Y0 + 17, lab, "middle")
for k, lab in ((5, "0.1"), (6, "1"), (7, "10")):
    text(X0 - 8, py(10**k) + 4, lab, "end")
text((X0 + X1) / 2, Y0 + 40, "volume per kilogram (m³/kg)", "middle")
vtext(28, 152, f'pressure {it("p")} (MPa)')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
