"""Ideal Bose gas in a box: condensate fraction and heat capacity against T / T_c.

Left: N_0/N = 1 - (T/T_c)^(3/2) in a uniform box, and 1 - (T/T_c)^3 in a harmonic trap.
Right: heat capacity per particle in units of k_B, exact, with its cusp of height 1.926 at T_c
and the classical value 3/2.
Used by content/statistical-mechanics/quantum-statistics/bose-einstein-condensation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/bec-condensate-and-heat-capacity.py
"""
from math import exp, pi, sqrt
from pathlib import Path
from re import sub as replace

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 30                    # pixel rows of the bottom and the top of both plots


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def width(s):
    """Approximate width in pixels of a label at 12 px, without its markup."""
    return 6.9 * len(replace("<[^>]*>|\u200b", "", s))


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    if "<" in s and anchor != "start":  # some viewers misplace anchored text that contains tspans
        x -= width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def axes(xa, xb, fx, fy, xticks, yticks, xlabel, ylabel, yx):
    """Axes of one plot, with ticks, numbers and labels; yx is the column of the vertical label."""
    d = f"M{xa} {Y1 - 8}V{Y0}H{xb}" + "".join(f"M{fx(v):.1f} {Y0}v4" for v in xticks)
    d += "".join(f"M{xa} {fy(v):.1f}h-4" for v in yticks)
    s = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
    s += [text(fx(v), Y0 + 17, f"{v:g}".replace("-", "−"), "middle") for v in xticks]
    s += [text(xa - 8, fy(v) + 4, f"{v:g}".replace("-", "−"), "end") for v in yticks]
    s.append(text((xa + xb) / 2, Y0 + 40, xlabel, "middle"))
    s.append(f'<text transform="translate({yx} {(Y0 + Y1 + width(ylabel)) / 2:.0f}) rotate(-90)">'
             f'{ylabel}</text>')
    return s


def dot(x, y, color, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


XA, XB, XC, XD = 56, 320, 400, 664  # columns of both plots
# Riemann zeta at s, s-1, s-2, ... for the expansion of g_s near z = 1 (s = 1/2, 3/2, 5/2).
ZETA = {2.5: 1.3414873, 1.5: 2.6123753, 0.5: -1.4603545, -0.5: -0.2078862, -1.5: -0.0254852,
        -2.5: 0.0085169, -3.5: 0.0044410}
GAMMA = {2.5: 4 * sqrt(pi) / 3, 1.5: -2 * sqrt(pi), 0.5: sqrt(pi)}  # Gamma(1 - s)


def g(s, a):
    """Bose function g_s(z) = sum of z^k / k^s over k >= 1, at z = exp(-a)."""
    if a > 0.4:
        return sum(exp(-a * k) / k**s for k in range(1, 90))
    total, term = GAMMA[s] * a ** (s - 1), 1.0
    for k in range(4):
        total += ZETA[s - k] * term
        term *= -a / (k + 1)
    return total


def above(a):
    """T/T_c and C_V/(N k_B) above T_c, for mu = -a kT."""
    t = (ZETA[1.5] / g(1.5, a)) ** (2 / 3)
    return t, 3.75 * g(2.5, a) / g(1.5, a) - 2.25 * g(1.5, a) / g(0.5, a)


def lx(t):
    return XA + t / 1.4 * (XB - XA)


def ly(f):
    return Y0 - f / 1.1 * (Y0 - Y1)


def rx(t):
    return XC + t / 2.5 * (XD - XC)


def ry(c):
    return Y0 - c / 2.2 * (Y0 - Y1)


temp = f'temperature {it("T")} / {it("T")}{sub("c")}'
out += axes(XA, XB, lx, ly, (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4), (0, 0.25, 0.5, 0.75, 1), temp,
            f'condensate fraction {it("N")}{sub("0")} / {it("N")}', 16)
out += axes(XC, XD, rx, ry, (0, 0.5, 1, 1.5, 2, 2.5), (0, 0.5, 1, 1.5, 2), temp,
            f'{it("C")}{sub("V")} per particle / {it("k")}{sub("B")}', 366)

# --- Left: condensate fraction ---
ts = [i / 40 for i in range(41)]
out.append(path([(lx(t), ly(1 - t**3)) for t in ts], BLUE, "7 4"))
out.append(path([(lx(t), ly(1 - t**1.5)) for t in ts] + [(XB, Y0)], RED, "", 2.5))
out.append(dot(lx(0.5), ly(1 - 0.5**1.5), RED))
out.append(text(lx(0.5) - 8, ly(0.6465) + 14, "0.646", "end", RED))
out.append(text(lx(0.24), ly(0.36), "uniform box", "start", RED))
out.append(text(lx(0.82), ly(0.62), "harmonic trap", "start", BLUE))

# --- Right: heat capacity ---
top = 3.75 * ZETA[2.5] / ZETA[1.5]
out.append(path([(XC, ry(1.5)), (XD, ry(1.5))], INK, "2 3", 1.5))
out.append(path([(rx(1), ry(0)), (rx(1), ry(top))], INK, "1 3", 1))
hot = [above(a) for a in (0.002, 0.01, 0.03, 0.06, 0.1, 0.16, 0.24, 0.34, 0.5, 0.7, 0.9, 1.1, 1.3, 1.5)]
out.append(path([(rx(t), ry(top * t**1.5)) for t in ts]
                + [(rx(t), ry(c)) for t, c in hot if t <= 2.5], RED))
out.append(dot(rx(1), ry(top), RED))
out.append(text(rx(1) + 8, ry(top) - 4, f"cusp, {top:.3f}", "start", RED))
out.append(text(XD, ry(1.5) + 17, "classical 3/2", "end"))
out.append(text(rx(0.15), ry(0.8), f'∝ {it("T")}<tspan dy="-4" font-size="9">3/2</tspan>', "start", RED))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
