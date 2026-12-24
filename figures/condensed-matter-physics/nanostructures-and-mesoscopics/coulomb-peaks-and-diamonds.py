"""Coulomb blockade of a small metallic island between two tunnel junctions, with a gate.

Left: conductance at small bias against the gate voltage, from the rate equation for tunnelling
between a continuum of levels on each side, at three temperatures (in units of e^2/C).
Right: regions of gate voltage and bias where the number N of extra electrons is fixed, for
C_S = 40 aF, C_D = 50 aF, C_G = 10 aF.
Used by content/condensed-matter-physics/nanostructures-and-mesoscopics/coulomb-blockade.md.

Run: python figures/condensed-matter-physics/nanostructures-and-mesoscopics/coulomb-peaks-and-diamonds.py
"""
import re
from math import expm1
from pathlib import Path

W, H = 660, 330
Y0, Y1 = 278, 24
INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript: smaller and lower, then back to the line."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">&#8203;</tspan>'


def label_width(s):
    """Rough width in pixels of a 12 px label that contains tspans."""
    small = sum(len(t) for t in re.findall(r'font-size="9">([^<]*)<', s))
    plain = re.sub(r"<[^>]*>|&#8203;", "", s)
    return 0.6 * 12 * (len(plain) - 0.45 * sum(c in " ,.()/|ijlt:" for c in plain) - 0.25 * small)


def text(x, y, s, color=INK, anchor="start", extra=""):
    if "<" in s and anchor != "start":      # some viewers misplace anchored text with tspans
        x -= label_width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def boxed(x, y, s, width, color=INK):
    """Label centred at x with a white rectangle behind it."""
    return (f'<rect x="{x - width / 2:.1f}" y="{y - 12:.1f}" width="{width}" height="16" fill="white"/>'
            + text(x, y, s, color, "middle"))


def path(d, color=INK, width=1.0, dash="", fill="none", opacity=1):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    style += f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def curve(points, color=INK, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def rotated(x, y, s):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90)">{text(0, 0, s, anchor="middle")}</g>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def rate(cost, t):
    """Tunnelling rate for an electron whose move costs this energy, in units of e^2/C."""
    v = cost / t
    return t if abs(v) < 1e-9 else cost / expm1(v) if v < 500 else 0.0


def conductance(q, t):
    """Conductance times (R_S + R_D), equal junctions, gate charge q = C_G V_G / e."""
    dv = 1e-4 * t
    mu = [n + 0.5 - q for n in range(round(q) - 3, round(q) + 3)]      # energy to go from n to n + 1 electrons
    p, cur = [1.0], 0.0
    for m in mu:
        p.append(p[-1] * (rate(m - dv, t) + rate(m, t)) / (rate(dv - m, t) + rate(-m, t)) if p[-1] else 0.0)
    for i, m in enumerate(mu):
        cur += p[i] * rate(m - dv, t) - p[i + 1] * rate(dv - m, t)
    return 2 * cur / dv / sum(p)


def x(q):
    return 55 + q / 3 * 255


def y(g):
    return Y0 - g / 0.7 * (Y0 - Y1)


# --- Left ---
out.append(path(f"M55 {Y1}V{Y0}H310" + "".join(f"M55 {y(g / 10):.1f}h-4" for g in range(0, 7, 1))
                + "".join(f"M{x(q / 2):.1f} {Y0}v4" for q in range(7))))
for t, color, dash in ((0.25, GREEN, "2 3"), (0.1, BLUE, "8 4"), (0.02, RED, "")):
    step = 120 if t > 0.05 else 300
    out.append(curve([(x(3 * i / step), y(conductance(3 * i / step, t))) for i in range(step + 1)], color, 2, dash))
for i, (t, color, dash) in enumerate(((0.02, RED, ""), (0.1, BLUE, "8 4"), (0.25, GREEN, "2 3"))):
    xx = 58 + 86 * i
    out.append(path(f"M{xx} 20h22", color, 2.2, dash))
    out.append(text(xx + 27, 24, f"{t:g}", color))
out.append(text(58, 10, f"{it('k')}{sub('B')}{it('T')} / ({it('e')}²/{it('C')}):", extra=' font-size="11"'))
for g in range(0, 7, 1):
    out.append(text(48, y(g / 10) + 4, f"{g / 10:g}", anchor="end"))
for q in range(7):
    if q % 2 == 0:
        out.append(text(x(q / 2), Y0 + 17, str(q // 2), anchor="middle"))
    else:
        out.append(text(x(q / 2), Y0 + 17, f"{q / 2}", anchor="middle"))
for n in range(4):
    xx = x(n) + (12 if n == 0 else -12 if n == 3 else 0)
    out.append(boxed(xx, y(0.03), str(n), 13, RED))
out.append(text(182, Y0 + 38, f"gate charge {it('C')}{sub('G')}{it('V')}{sub('G')} / {it('e')}", anchor="middle"))
out.append(rotated(16, 150, f"conductance × ({it('R')}{sub('S')} + {it('R')}{sub('D')})"))

# --- Right: diamonds ---
CS, CD, CG = 40.0, 50.0, 10.0
C, E = CS + CD + CG, 160.21766               # charge in aF mV


def xv(v):
    return 400 + v / 48.5 * 235


def yv(v):
    return 151 - v / 2.2 * 127


out.append(path(f"M400 {Y1}V{Y0}H635M400 {yv(0)}H635" + "".join(f"M400 {yv(v):.1f}h-4" for v in range(-2, 3))
                + "".join(f"M{xv(v):.1f} {Y0}v4" for v in range(0, 49, 16))))
top = E / C                                  # largest blocked bias, e/C
for n, (color, dash) in enumerate(((GREEN, "2 3"), (RED, ""), (BLUE, "8 4"), (GREEN, "2 3"))):
    a, b = (n - 0.5) * E / CG, (n + 0.5) * E / CG    # tips on the axis of zero bias
    apex = a + top * (C - CS) / CG           # where the lines from both tips meet, V = +e/C
    low = b - top * (C - CS) / CG            # and V = -e/C
    pts = [(a, 0), (apex, top), (b, 0), (low, -top)]
    if n == 0:
        pts = [(0, -top * a / (apex - a)), (apex, top), (b, 0), (0, -top * b / (b - low))]
    if n == 3:
        pts = [(48, -top * (b - 48) / (b - low)), (low, -top), (a, 0), (48, top * (48 - a) / (apex - a))]
    d = "M" + "L".join(f"{xv(u):.1f} {yv(v):.1f}" for u, v in pts) + ("Z" if n in (1, 2) else "")
    out.append(path(d, color, 2, dash, color, 0.18))
    out.append(text(xv(n * 16.02) + (16 if n == 0 else -14 if n == 3 else 0), yv(0) - 6,
                    f"{it('N')} = {n}" if n in (1, 2) else str(n), color, "middle"))
for v in range(-2, 3):
    out.append(text(392, yv(v) + 4, str(v).replace("-", "−"), anchor="end"))
for v in range(0, 49, 16):
    out.append(text(xv(v), Y0 + 17, str(v), anchor="middle"))
out.append(text(517, 16, "current flows outside the shaded regions", anchor="middle"))
out.append(text(517, Y0 + 38, f"gate voltage {it('V')}{sub('G')} (mV)", anchor="middle"))
out.append(rotated(366, 151, f"bias {it('V')} (mV)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
