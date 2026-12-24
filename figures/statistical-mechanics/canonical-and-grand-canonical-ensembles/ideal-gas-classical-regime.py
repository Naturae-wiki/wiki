"""Classical ideal gas: the single-particle partition function and the range of validity.

Left: exact sum over the quantum levels of a particle in a one-dimensional box of length L,
divided by the classical value L/lambda, against L/lambda (lambda is the thermal wavelength).
Right: number density against temperature on logarithmic scales, with the lines
n lambda^3 = 1 for helium-4 atoms and for electrons, and three real systems.
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/classical-ideal-gas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/ideal-gas-classical-regime.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
PLANCK, KB = 6.62607015e-34, 1.380649e-23  # exact SI values
M_E, M_HE = 9.1093837e-31, 4.002602 * 1.66053907e-27  # masses of electron and helium atom, kg
W, H = 680, 310
Y0, Y1 = 256, 26                    # pixel rows of the bottom and the top of both plots
XA, XB, XC, XD = 58, 300, 392, 664  # columns of both plots


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def vtext(x, s):
    """Axis title written upwards at column x."""
    return (f'<text transform="translate({x} {(Y0 + Y1) / 2:.0f}) rotate(-90)" '
            f'text-anchor="middle">{s}</text>')


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def axes(fx, fy, xs, ys, x_range):
    """Frame with ticks; xs and ys are lists of (value, label), fx and fy map to pixels."""
    a, b = x_range
    d = f"M{a} {Y1}V{Y0}H{b}" + "".join(f"M{fx(v):.1f} {Y0}v4" for v, _ in xs)
    d += "".join(f"M{a} {fy(v):.1f}h-4" for v, _ in ys)
    s = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
    s += [text(fx(v), Y0 + 17, lab, "middle") for v, lab in xs]
    s += [text(a - 8, fy(v) + 4, lab, "end") for v, lab in ys]
    return "\n".join(s)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


# --- Left: exact box sum over classical value ---
def lx(q):
    return XA + q / 10 * (XB - XA)


def ly(r):
    return Y0 - r / 1.1 * (Y0 - Y1)


def box_ratio(q):
    """Sum over levels E_n = n^2 h^2/(8 m L^2) divided by q = L/lambda."""
    return sum(exp(-pi / 4 * (n / q) ** 2) for n in range(1, 200)) / q


out.append(axes(lx, ly, [(v, v) for v in range(0, 11, 2)],
                [(v / 4, f"{v / 4:g}") for v in range(5)], (XA, XB)))
out.append(path([(XA, ly(1)), (XB, ly(1))], BLUE, "7 4"))
out.append(path([(lx(q / 10), ly(box_ratio(q / 10))) for q in range(1, 101)], RED))
out.append(text(XB, ly(1) - 7, "classical integral", "end", BLUE))
out.append(text(lx(3.4), ly(0.72), "sum over quantum levels", fill=RED))
out.append(text((XA + XB) / 2, Y0 + 40, "box length L / λ", "middle"))
out.append(vtext(16, "Z relative to classical value"))


# --- Right: map of the classical regime ---
def rx(lt):
    return XC + lt / 8 * (XD - XC)


def ry(ln):
    return Y0 - (ln - 16) / 16 * (Y0 - Y1)


def critical(lt, m):
    """log10 of the density at which n lambda^3 = 1, for log10(T) = lt."""
    return 3 * log10(sqrt(2 * pi * m * KB * 10 ** lt) / PLANCK)


SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
out.append(axes(rx, ry, [(v, "10" + str(v).translate(SUP)) for v in range(0, 9, 2)],
                [(v, "10" + str(v).translate(SUP)) for v in range(16, 33, 4)], (XC, XD)))
for m, color, dash in ((M_HE, RED, ""), (M_E, BLUE, "7 4")):
    top = min(8.0, next(t / 100 for t in range(1200) if critical(t / 100, m) >= 32))
    out.append(path([(rx(0), ry(critical(0, m))), (rx(top), ry(critical(top, m)))], color, dash))
out.append(text(rx(2.05), ry(30.9), "helium", "end", RED))
out.append(text(rx(5.6), ry(28.3), "electrons", "start", BLUE))
out.append(text(rx(4.7), ry(17.6), "classical below each line", "middle"))
x, y = rx(log10(300)), ry(log10(2.41e25))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{RED}"/>')
out.append(text(x + 9, y + 14, "He gas, 300 K"))
x, y = rx(log10(2.17)), ry(log10(2.18e28))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" stroke="{RED}" stroke-width="2"/>')
out.append(text(x + 12, y + 18, "liquid He"))
x, y = rx(log10(300)), ry(log10(8.49e28))
out.append(f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="#fff" '
           f'stroke="{BLUE}" stroke-width="2"/>')
out.append(text(x + 10, y + 14, "e⁻ in Cu"))
out.append(text((XC + XD) / 2, Y0 + 40, "temperature (K)", "middle"))
out.append(vtext(344, "number density (m⁻³)"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
