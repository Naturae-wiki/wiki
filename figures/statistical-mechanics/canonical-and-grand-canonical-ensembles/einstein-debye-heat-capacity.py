"""Heat capacity of a crystal in the Einstein and Debye models, relative to 3 N k.

The horizontal axis is T/theta_D. The Einstein temperature is sqrt(3/5) theta_D, for which the two
models agree at high temperature. Left: linear scales. Right: logarithmic scales, with the T^3 law.
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/einstein-and-debye-solids.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/einstein-debye-heat-capacity.py
"""
from math import exp, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
RATIO = sqrt(3 / 5)                 # theta_E/theta_D
W, H = 680, 310
Y0, Y1 = 256, 26                    # pixel rows of the bottom and the top of both plots
XA, XB, XC, XD = 58, 316, 412, 664  # columns of both plots


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, for the end of a label."""
    return f'<tspan font-size="9" dy="3">{s}</tspan>'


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


def simpson(f, a, b, n=200):
    """Simpson's rule with n (even) intervals."""
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


def mode(x):
    """Heat capacity of one oscillator in units of k, with x = hbar omega/(k T)."""
    return (x / 2) ** 2 / ((exp(x / 2) - exp(-x / 2)) / 2) ** 2 if x else 1.0


def einstein(t):
    return mode(RATIO / t)


def debye(t):
    """C/(3Nk) = 3 t^3 times the integral of x^2 mode(x) from 0 to 1/t."""
    top = min(1 / t, 60.0)
    return 3 * t ** 3 * simpson(lambda x: x * x * mode(x), 0.0, top)


# --- Left: linear scales ---
def lx(t):
    return XA + t / 1.2 * (XB - XA)


def ly(c):
    return Y0 - c / 1.1 * (Y0 - Y1)


out.append(axes(lx, ly, [(v / 5, f"{v / 5:g}") for v in range(7)],
                [(v / 4, f"{v / 4:g}") for v in range(5)], (XA, XB)))
out.append(f'<path d="M{XA} {ly(1):.1f}H{XB}" stroke="{INK}" stroke-width="0.8"/>')
out.append(text(XA + 6, ly(1) - 6, "Dulong–Petit"))
ts = [i / 50 for i in range(1, 61)]
out.append(path([(lx(0), ly(0))] + [(lx(t), ly(debye(t))) for t in ts], RED))
out.append(path([(lx(0), ly(0))] + [(lx(t), ly(einstein(t))) for t in ts], BLUE, "7 4"))
for i, (color, dash, label) in enumerate(((RED, "", "Debye"), (BLUE, "7 4", "Einstein"),
                                          (GREEN, "2 4", f"{it('T')}³ law"))):
    y = 176 + 18 * i
    out.append(path([(208, y), (234, y)], color, dash))
    out.append(text(240, y + 4, label))
out.append(text((XA + XB) / 2 - 16, Y0 + 40, f"T / θ{sub('D')}"))
out.append(vtext(16, "C / 3Nk"))


# --- Right: logarithmic scales ---
def rx(lt):
    return XC + (lt + 2) / 2.3 * (XD - XC)


def ry(lc):
    return Y0 - (lc + 5) / 5.4 * (Y0 - Y1)


out.append(axes(rx, ry, [(log10(v), f"{v:g}") for v in (0.01, 0.03, 0.1, 0.3, 1)],
                [(v, lab) for v, lab in zip(range(-5, 1), ("10⁻⁵", "10⁻⁴", "10⁻³", "0.01", "0.1", "1"))],
                (XC, XD)))
ls = [-2 + i * 2.3 / 60 for i in range(61)]
out.append(path([(rx(v), ry(log10(debye(10 ** v)))) for v in ls], RED))
low = [(v, log10(4 * pi ** 4 / 5) + 3 * v) for v in (-2, -0.55)]
out.append(path([(rx(v), ry(c)) for v, c in low], GREEN, "2 4", 3))
pts = [(v, log10(einstein(10 ** v))) for v in [-1.32 + i * 1.62 / 60 for i in range(61)]]
out.append(path([(rx(v), ry(c)) for v, c in pts if c > -5], BLUE, "7 4"))
out.append(text((XC + XD) / 2 - 16, Y0 + 40, f"T / θ{sub('D')}"))
out.append(vtext(364, "C / 3Nk"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
