"""The Fermi-Dirac distribution and the energies where it is neither 0 nor 1.

Left: mean occupation of a state against (epsilon - mu)/kT, f = 1/(e^x + 1), with the classical
limit e^-x, the zero-temperature step and the 90 % and 10 % points at x = -ln 9 and +ln 9.
Right: the variance f(1 - f) of the occupation number of the state, which equals kT times the
slope -df/d(epsilon) and is appreciable only within a few kT of mu.
Used by content/statistical-mechanics/quantum-statistics/fermi-dirac-statistics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/fermi-dirac-occupation.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 34             # pixel rows of the bottom and the top of both plots
XA, XB, XC, XD = 56, 346, 424, 664  # columns of both plots
X_MAX, F_MAX, V_MAX = 6.0, 1.2, 0.3


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def fermi(x):
    """Mean occupation at x = (epsilon - mu)/kT."""
    return 1 / (exp(x) + 1)


def left(x, f):
    """Left plot: x and mean occupation -> pixels."""
    return XA + (x + X_MAX) / (2 * X_MAX) * (XB - XA), Y0 - f / F_MAX * (Y0 - Y1)


def right(x, v):
    """Right plot: x and variance -> pixels."""
    return XC + (x + X_MAX) / (2 * X_MAX) * (XD - XC), Y0 - v / V_MAX * (Y0 - Y1)


xs = [i / 5 - X_MAX for i in range(61)]
for a, b, fun, vals in ((XA, XB, left, (0, 0.5, 1)), (XC, XD, right, (0, 0.1, 0.2, 0.3))):
    out.append(f'<path d="M{a} {Y1 - 8}V{Y0}H{b}" fill="none" stroke="{INK}"/>')
    ticks = "".join(f"M{fun(x, 0)[0]:.1f} {Y0}v4" for x in range(-6, 7, 2))
    ticks += "".join(f"M{a} {fun(0, v)[1]:.1f}h-4" for v in vals)
    out.append(f'<path d="{ticks}" stroke="{INK}"/>')
    for x in range(-6, 7, 2):
        out.append(text(fun(x, 0)[0], Y0 + 17, str(x).replace("-", "−"), "middle"))
    for v in vals:
        out.append(text(a - 8, fun(0, v)[1] + 4, f"{v:g}", "end"))
    out.append(text((a + b) / 2, Y0 + 40, "(ε − μ) / kT", "middle"))

# --- Left: mean occupation ---
lo, hi = left(-log(9), 0)[0], left(log(9), 0)[0]
out.append(f'<rect x="{lo:.1f}" y="{Y1}" width="{hi - lo:.1f}" height="{Y0 - Y1}" fill="{GREEN}" '
           f'fill-opacity="0.12"/>')
out.append(path([left(-6, 1), left(0, 1), left(0, 0)], INK, "2 3", 1.5))
out.append(path([left(x, exp(-x)) for x in (i / 5 - 0.18 for i in range(32))], BLUE, "7 4"))
out.append(path([left(x, fermi(x)) for x in xs], RED))
for x, f, dx, label in ((-log(9), 0.9, -9, "0.9"), (0, 0.5, -9, "0.5"), (log(9), 0.1, 0, "")):
    p = left(x, f)
    out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="{RED}"/>')
    if label:
        out.append(text(p[0] + dx, p[1] + 12, label, "end", RED))
out.append(text(hi - 2, left(0, 0.1)[1] - 10, "0.1", "start", RED))
out.append(text((lo + hi) / 2, 22, "width 4.4 kT", "middle", GREEN))
out.append(text(hi + 6, 66, 'classical', fill=BLUE))
out.append(text(hi + 6, 82, f'e<tspan dy="-4" font-size="9">−({it("ε")}−{it("μ")})/{it("kT")}</tspan>',
                fill=BLUE))
out.append(text(left(-5.7, 0)[0], left(0, 0.62)[1], "fermions", fill=RED))
out.append(text(left(-5.7, 0)[0], left(0, 1.07)[1], f"step at {it('T')} = 0"))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'mean occupation f</text>')

# --- Right: variance ---
area = " ".join(f"{x:.1f},{y:.1f}" for x, y in [right(-6, 0)] + [right(x, fermi(x) * (1 - fermi(x)))
                                                               for x in xs] + [right(6, 0)])
out.append(f'<polygon points="{area}" fill="{RED}" fill-opacity="0.18"/>')
out.append(path([right(x, fermi(x) * (1 - fermi(x))) for x in xs], RED))
out.append(text(right(0, 0)[0], right(0, 0.25)[1] - 10, "maximum 1/4", "middle"))
out.append(text(right(-5.8, 0)[0], right(0, 0.075)[1], "filled"))
out.append(text(right(5.8, 0)[0], right(0, 0.075)[1], "empty", "end"))
out.append(f'<text transform="translate(382 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'variance f (1 − f)</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
