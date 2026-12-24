"""Mean occupation of a boson mode, and the spread of its occupation number.

Left: mean occupation against x = (epsilon - mu)/kT for bosons, 1/(e^x - 1), and for the
classical limit e^-x. Right: probability of finding exactly n particles in a mode of mean
occupation 3, for bosons (geometric distribution) and for independent classical particles
(Poisson distribution).
Used by content/statistical-mechanics/quantum-statistics/bose-einstein-statistics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/bose-einstein-occupation.py
"""
from math import exp, expm1, factorial, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 26             # pixel rows of the bottom and the top of both plots
XA, XB = 56, 316             # left plot: columns of x = 0 and x = X_MAX
X_MAX, N_MAX = 4.0, 5.0
XC, XD = 398, 664            # right plot
MEAN, P_MAX, N_BARS = 3, 0.3, 13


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


def left(x, n):
    """Left plot: x and mean occupation -> pixels."""
    return XA + x / X_MAX * (XB - XA), Y0 - n / N_MAX * (Y0 - Y1)


def right(n, p):
    """Right plot: occupation number and probability -> pixels."""
    return XC + (n + 0.5) / N_BARS * (XD - XC), Y0 - p / P_MAX * (Y0 - Y1)


# --- Left: mean occupation ---
out.append(f'<path d="M{XA} {Y1}V{Y0}H{XB}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{left(x, 0)[0]:.1f} {Y0}v4" for x in range(5))
ticks += "".join(f"M{XA} {left(0, n)[1]:.1f}h-4" for n in range(6))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for x in range(5):
    out.append(text(left(x, 0)[0], Y0 + 17, x, "middle"))
for n in range(6):
    out.append(text(XA - 8, left(0, n)[1] + 4, n, "end"))
start = log(1 + 1 / N_MAX)   # where the Bose curve leaves the top of the plot
xs = [start + (X_MAX - start) * (i / 50) ** 2 for i in range(51)]
out.append(path([left(x, 1 / expm1(x)) for x in xs], RED))
out.append(path([left(i / 10, exp(-i / 10)) for i in range(41)], BLUE, "7 4"))
mx, my = left(log(2), 1)
out.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4.5" fill="{RED}"/>')
out.append(text(mx + 10, my - 6, "one particle on average"))
out.append(text(left(0.42, 0)[0], left(0, 3.6)[1], "bosons, 1/(e" + '<tspan dy="-4" font-size="9">'
                f'{it("x")}</tspan><tspan dy="4"> − 1)</tspan>', fill=RED))
out.append(path([left(1.5, 2.55), left(1.9, 2.55)], BLUE, "7 4"))
out.append(text(left(2.0, 0)[0], left(0, 2.55)[1] + 4, 'classical, e<tspan dy="-4" font-size="9">'
                f'−{it("x")}</tspan>', fill=BLUE))
out.append(text((XA + XB) / 2, Y0 + 40, "x = (ε − μ) / kT", "middle"))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'mean occupation</text>')

# --- Right: distribution of the occupation number ---
out.append(f'<path d="M{XC} {Y1}V{Y0}H{XD}" fill="none" stroke="{INK}"/>')
for p in (0, 0.1, 0.2, 0.3):
    y = right(0, p)[1]
    out.append(f'<path d="M{XC} {y:.1f}h-4" stroke="{INK}"/>')
    out.append(text(XC - 8, y + 4, f"{p:g}", "end"))
for n in range(N_BARS):
    x, y = right(n, MEAN ** n / (1 + MEAN) ** (n + 1))
    out.append(f'<rect x="{x - 6.5:.1f}" y="{y:.1f}" width="13" height="{Y0 - y:.1f}" fill="{RED}" '
               f'fill-opacity="0.35" stroke="{RED}"/>')
    if n % 2 == 0:
        out.append(text(x, Y0 + 17, n, "middle"))
poisson = [right(n, exp(-MEAN) * MEAN ** n / factorial(n)) for n in range(N_BARS)]
out.append(path(poisson, BLUE, "4 3", 1))
for x, y in poisson:
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{BLUE}"/>')
out.append(f'<rect x="512" y="34" width="13" height="11" fill="{RED}" fill-opacity="0.35" stroke="{RED}"/>')
out.append(text(532, 44, "bosons (geometric)"))
out.append(f'<circle cx="518.5" cy="60" r="3.5" fill="{BLUE}"/>')
out.append(text(532, 64, "classical (Poisson)"))
out.append(text(532, 84, "both with mean 3"))
out.append(text((XC + XD) / 2, Y0 + 40, "particles in the mode, n", "middle"))
out.append(f'<text transform="translate(358 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'probability</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
