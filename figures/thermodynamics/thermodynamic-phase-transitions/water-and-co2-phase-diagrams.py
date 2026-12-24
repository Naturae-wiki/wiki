"""Phase diagrams of water and carbon dioxide to scale, with a logarithmic pressure axis.

Water: IAPWS equations for the vaporization and melting curves, Murphy and Koop (2005) for the
sublimation curve. Carbon dioxide: Span and Wagner (1996) equations for all three curves.
Used by content/thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/water-and-co2-phase-diagrams.py
"""
from math import exp, hypot, log, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 360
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


def water_melt(T):
    q = T / 273.16
    return 611.657 * (1 + 1.19539337e6 * (1 - q**3) + 8.08183159e4 * (1 - q**25.75)
                      + 3.3382686e3 * (1 - q**103.75))


def water_sub(T):
    return exp(9.550426 - 5723.265 / T + 3.53068 * log(T) - 0.00728332 * T)


def co2_vap(T):
    t = 1 - T / 304.1282
    return 7.3773e6 * exp(304.1282 / T * (-7.0602087 * t + 1.9391218 * t**1.5
                                          - 1.6463597 * t**2 - 3.2995634 * t**4))


def co2_sub(T):
    q = 1 - T / 216.592
    return 0.51795e6 * exp(216.592 / T * (-14.740846 * q + 2.4327015 * q**1.9 - 5.3061778 * q**2.9))


def co2_melt(T):
    q = T / 216.592 - 1
    return 0.51795e6 * (1 + 1955.539 * q + 2055.4593 * q * q)


Y0, Y1, LO, HI = 305, 34, 1.0, 8.3    # pixel rows and log10(p / Pa) of the bottom and the top


def py(p):
    return Y0 - (log10(p) - LO) / (HI - LO) * (Y0 - Y1)


def grid(a, b, n=30):
    return [a + (b - a) * i / n for i in range(n + 1)]


def panel(x0, x1, T0, T1, title, ticks, sub, melt, vap, triple, crit):
    def px(T):
        return x0 + (T - T0) / (T1 - T0) * (x1 - x0)
    path(f"M{x0} {Y1}V{Y0}H{x1}" + "".join(f"M{px(T):.1f} {Y0}v4" for T in ticks)
         + "".join(f"M{x0} {py(10**k):.1f}h-4" for k in range(1, 9)))
    path(f"M{x0} {py(101325):.1f}H{x1}", OCHRE, 1.5, "6 4")
    for fn, a, b, color, dash in ((sub, *sub_range(T0, triple[0]), BLUE, "8 3 2 3"),
                                  (melt, *melt_range[title], GREEN, "9 4"), (vap, triple[0], crit[0], RED, "")):
        curve([(px(T), py(fn(T))) for T in grid(a, b) if fn(T) >= 10], color, 2.2, dash)
    dot(px(triple[0]), py(triple[1]), 4.5, INK)
    x, y = px(crit[0]), py(crit[1])
    out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{INK}"/>')
    for T in ticks:
        text(px(T), Y0 + 17, T, "middle")
    text((x0 + x1) / 2, Y0 + 37, f'temperature {it("T")} (K)', "middle")
    text((x0 + x1) / 2, 20, title, "middle", INK, ' font-weight="bold"')
    return px


def sub_range(T0, Tt):
    return T0, Tt


melt_range = {"water": (273.16, 252.0), "carbon dioxide": (216.592, 235.0)}
a = panel(62, 340, 200, 700, "water", (200, 300, 400, 500, 600, 700), water_sub, water_melt, p_sat,
          (273.16, 611.657), (647.096, 22.064e6))
b = panel(392, 645, 150, 350, "carbon dioxide", (150, 200, 250, 300, 350), co2_sub, co2_melt, co2_vap,
          (216.592, 0.51795e6), (304.1282, 7.3773e6))
for k in range(1, 9):
    lab = {1: "10 Pa", 2: "100 Pa", 3: "1 kPa", 4: "10 kPa", 5: "100 kPa", 6: "1 MPa", 7: "10 MPa", 8: "100 MPa"}[k]
    text(56, py(10**k) + 4, lab, "end", INK, ' font-size="11"')
text(a(213), py(3e6), "solid")
text(a(370), py(8e6), "liquid", "middle")
text(a(520), py(3000), "gas", "middle")
text(a(290), py(500) + 8, "triple point")
text(a(640), py(22e6) - 10, "critical point", "end")
text(a(693), py(101325) + 15, "1 atm", "end", OCHRE)
text(b(158), py(3e6), "solid")
text(b(262), py(2.6e7), "liquid", "middle")
text(b(290), py(3000), "gas", "middle")
text(b(222), py(0.38e6) + 1, "triple point")
text(b(345), py(7.4e6) - 9, "critical point", "end")
text(b(347), py(101325) + 15, "1 atm", "end", OCHRE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
