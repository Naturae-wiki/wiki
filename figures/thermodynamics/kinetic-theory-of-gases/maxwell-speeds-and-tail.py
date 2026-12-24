"""Characteristic speeds and high-speed tail of the Maxwell distribution for nitrogen.

Left: the distribution at 300 K with its most probable, mean and rms speeds; the molecules
faster than 1000 m/s are shaded. Right: the fraction of molecules faster than v, on a
logarithmic scale, at 300 K and 600 K.
Used by content/thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/kinetic-theory-of-gases/maxwell-speeds-and-tail.py
"""
from math import erfc, exp, log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 320
R, M = 8.314462618, 28.014e-3           # J/(mol K); molar mass of nitrogen, kg/mol
Y0, Y1 = 262, 34                        # pixel rows of the bottom and the top of both plots
F_MAX = 2.4                             # left plot: 1e-3 s/m
DECADES = 9                             # right plot: from 1 down to 1e-9


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>'


def line(points, *style):
    """Polyline through pixel points, with the style arguments of path()."""
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style)


out = []

def v_p(T):
    """Most probable speed."""
    return sqrt(2 * R * T / M)


def f(v, T):
    """Maxwell speed distribution."""
    x = v / v_p(T)
    return 4 / sqrt(pi) * x * x * exp(-x * x) / v_p(T)


def faster(v, T):
    """Fraction of molecules with speed above v."""
    x = v / v_p(T)
    return erfc(x) + 2 / sqrt(pi) * x * exp(-x * x)


def left(v, y):
    """Speed (up to 1400 m/s) and density in 1e-3 s/m -> pixels."""
    return 44 + v / 1400 * 280, Y0 - y / F_MAX * (Y0 - Y1)


def right(v, frac):
    """Speed (up to 2000 m/s) and fraction -> pixels."""
    return 404 + v / 2000 * 230, Y1 - log10(frac) / DECADES * (Y0 - Y1)


# --- Left: distribution at 300 K ---
tail = [left(v, 1e3 * f(v, 300)) for v in range(1000, 1401, 40)]
pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in tail)
out.append(f'<polygon points="{tail[0][0]:.1f},{Y0} {pts} {tail[-1][0]:.1f},{Y0}" fill="{RED}" fill-opacity="0.45"/>')
out.append(line([left(v, 1e3 * f(v, 300)) for v in range(0, 1401, 20)], INK, 2.2))
d = f"M44 {Y1}V{Y0}H324"
for v in range(0, 1401, 200):
    d += f"M{left(v, 0)[0]:.1f} {Y0}v4"
    out.append(text(left(v, 0)[0], Y0 + 18, v, "middle"))
for y in (0, 0.5, 1, 1.5, 2):
    d += f"M44 {left(0, y)[1]:.1f}h-4"
    out.append(text(37, left(0, y)[1] + 4, y, "end"))
out.append(path(d))
for name, c, color, dash, row in (("most probable 422", 2, BLUE, "", 52), ("mean 476", 8 / pi, GREEN, "7 4", 72),
                                  ("rms 517", 3, OCHRE, "2 3", 92)):
    v = sqrt(c * R * 300 / M)
    x, y = left(v, 1e3 * f(v, 300))
    out.append(line([(x, Y0), (x, row - 4), (x + 32 - (x - 128) * 0.6, row - 4)], color, 1.6, dash))
    out.append(text(x + 36 - (x - 128) * 0.6, row, f"{name} m/s", "start", color))
x = left(1100, 0)[0]
out.append(text(x, 208, "1.05 % faster", "middle", RED) + text(x, 224, "than 1000 m/s", "middle", RED))
out.append(path(f"M{left(1050, 0)[0]:.1f} 229V{left(0, 0.06)[1]:.1f}", RED))
out.append(text(36, 20, f'{it("f")}({it("v")}) for N₂ at 300 K (10⁻³ s/m)'))
out.append(text(184, Y0 + 40, "speed v (m/s)", "middle"))

# --- Right: fraction above v ---
d = f"M404 {Y1}V{Y0}H634"
for v in range(0, 2001, 500):
    d += f"M{right(v, 1)[0]:.1f} {Y0}v4"
    out.append(text(right(v, 1)[0], Y0 + 18, v, "middle"))
for n, lab in ((0, "1"), (3, "10⁻³"), (6, "10⁻⁶"), (9, "10⁻⁹")):
    d += f"M404 {right(0, 10.0**-n)[1]:.1f}h-4"
    out.append(text(397, right(0, 10.0**-n)[1] + 4, lab, "end"))
out.append(path(d))
out.append(line([right(v, faster(v, 300)) for v in range(0, 1981, 60)], INK, 2.2))
out.append(line([right(v, faster(v, 600)) for v in range(0, 2001, 80)], RED, 2.2, "7 4"))
x, ya = right(1000, faster(1000, 300))
yb = right(1000, faster(1000, 600))[1]
out.append(f'<circle cx="{x:.1f}" cy="{ya:.1f}" r="4" fill="{INK}"/><rect x="{x - 4:.1f}" y="{yb - 4:.1f}" width="8" height="8" fill="{RED}"/>')
out.append(text(x - 9, ya + 14, "1.05 %", "end") + text(x + 8, yb - 8, "13.2 %", "start", RED))
out.append(text(right(1500, 1)[0] - 4, 208, "300 K", "end") + text(right(1750, 1)[0], 98, "600 K", "start", RED))
out.append(text(384, 20, f'fraction faster than {it("v")} (log scale)'))
out.append(text(519, Y0 + 40, "speed v (m/s)", "middle"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
