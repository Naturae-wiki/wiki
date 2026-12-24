"""Ideal paramagnet: magnetization curves and entropy of independent moments.

Left: M/M_s against x = (saturation moment) B/(k T) for spin 1/2 (tanh x), J = 7/2 (Brillouin
function) and classical moments (Langevin function). Right: entropy per spin-1/2 moment against
temperature at 1.0 T and 0.25 T, with an adiabatic demagnetization from 1.0 K.
Used by content/statistical-mechanics/canonical-and-grand-canonical-ensembles/ideal-paramagnet.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/canonical-and-grand-canonical-ensembles/paramagnet-magnetization-entropy.py
"""
from math import cosh, log, tanh
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
MU_K = 9.2740100657e-24 / 1.380649e-23  # Bohr magneton over Boltzmann constant, K/T
W, H = 680, 310
Y0, Y1 = 256, 26                    # pixel rows of the bottom and the top of both plots
XA, XB, XC, XD = 58, 316, 404, 664  # columns of both plots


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


# --- Left: magnetization ---
def lx(x):
    return XA + x / 6 * (XB - XA)


def ly(m):
    return Y0 - m / 1.1 * (Y0 - Y1)


def brillouin(j, x):
    """Brillouin function of x = g mu_B J B/(k T)."""
    a, b = (2 * j + 1) / (2 * j), 1 / (2 * j)
    return a / tanh(a * x) - b / tanh(b * x) if x else 0.0


def langevin(x):
    return 1 / tanh(x) - 1 / x if x else 0.0


out.append(axes(lx, ly, [(v, v) for v in range(7)], [(v / 4, f"{v / 4:g}") for v in range(5)],
                (XA, XB)))
out.append(f'<path d="M{XA} {ly(1):.1f}H{XB}" stroke="{INK}" stroke-width="0.8"/>')
out.append(path([(lx(0), ly(0)), (lx(1.05), ly(1.05))], INK, "2 3", 1.2))
out.append(text(lx(1.15), ly(1.04), "Curie, slope 1"))
xs = [i / 10 for i in range(61)]
curves = ((lambda x: brillouin(0.5, x), RED, "", f"{it('J')} = 1/2"),
          (lambda x: brillouin(3.5, x), BLUE, "7 4", f"{it('J')} = 7/2"),
          (langevin, GREEN, "2 4", "classical"))
for i, (f, color, dash, label) in enumerate(curves):
    out.append(path([(lx(x), ly(f(x))) for x in xs], color, dash))
    y = 186 + 18 * i
    out.append(path([(206, y), (232, y)], color, dash))
    out.append(text(238, y + 4, label))
out.append(text((XA + XB) / 2, Y0 + 40, "x = μB / kT", "middle"))
out.append(vtext(16, "M / saturation value"))


# --- Right: entropy ---
def rx(t):
    return XC + t / 1.5 * (XD - XC)


def ry(s):
    return Y0 - s / 0.8 * (Y0 - Y1)


def entropy(b, t):
    """Entropy per moment in units of k, field b in T, temperature t in K."""
    x = MU_K * b / t
    return log(2 * cosh(x)) - x * tanh(x)


out.append(axes(rx, ry, [(v / 2, f"{v / 2:g}") for v in range(4)],
                [(v / 5, f"{v / 5:g}") for v in range(5)], (XC, XD)))
out.append(f'<path d="M{XC} {ry(log(2)):.1f}H{XD}" stroke="{INK}" stroke-width="0.8"/>')
out.append(text(XD, ry(log(2)) - 6, "ln 2", "end"))
ts = [i / 50 for i in range(1, 76)]
for b, color, dash in ((1.0, RED, ""), (0.25, BLUE, "7 4")):
    out.append(path([(rx(0), ry(0))] + [(rx(t), ry(entropy(b, t))) for t in ts], color, dash))
s = ry(entropy(1.0, 1.0))
out.append(f'<path d="M{rx(1) - 6:.1f} {s:.1f}H{rx(0.25) + 6:.1f}m8 -4l-8 4l8 4" fill="none" '
           f'stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<circle cx="{rx(1):.1f}" cy="{s:.1f}" r="4.5" fill="{RED}"/>')
out.append(f'<rect x="{rx(0.25) - 4.5:.1f}" y="{s - 4.5:.1f}" width="9" height="9" fill="{BLUE}"/>')
out.append(text(rx(1) + 4, s + 18, "1.0 K, 1.0 T"))
out.append(text(rx(0.25) + 12, s + 20, "0.25 K, 0.25 T"))
out.append(path([(540, 216), (566, 216)], RED))
out.append(text(572, 220, "1.0 T"))
out.append(path([(540, 234), (566, 234)], BLUE, "7 4"))
out.append(text(572, 238, "0.25 T"))
out.append(text((XC + XD) / 2, Y0 + 40, "temperature (K)", "middle"))
out.append(vtext(362, "entropy per moment / k"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
