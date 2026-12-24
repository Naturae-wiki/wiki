"""Phonons: dispersion of a chain of atoms, and how the thermal energy is spread over frequency.

Left: omega/omega_max = |sin(ka/2)| for a chain of identical atoms with nearest-neighbour springs,
with the sound-wave line omega = v k that has the same slope at k = 0. Right: thermal energy per
unit frequency in the Debye spectrum, divided by 9 N k T/omega_D, at three temperatures; the
classical value is (omega/omega_D)^2, equal to the mode count.
Used by content/statistical-mechanics/quantum-statistics/phonon-gas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/phonon-dispersion-and-energy.py
"""
from math import expm1, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 26                    # pixel rows of the bottom and the top of both plots
XA, XB, XC, XD = 58, 306, 396, 660  # columns of both plots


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


# --- Left: dispersion ---
def lx(q):
    """q = k a/pi."""
    return XA + q * (XB - XA)


def ly(w):
    return Y0 - w / 1.3 * (Y0 - Y1)


out.append(axes(lx, ly, [(v / 4, f"{v / 4:g}") for v in range(5)],
                [(v / 4, f"{v / 4:g}") for v in range(5)], (XA, XB)))
out.append(path([(lx(0), ly(0)), (lx(0.8), ly(0.8 * pi / 2))], BLUE, "7 4"))
out.append(path([(lx(i / 40), ly(sin(pi * i / 80))) for i in range(41)], RED))
out.append(text(lx(0.68), ly(1.15), "sound, ω = vk", "end", BLUE))
out.append(text(lx(0.99), ly(0.62), "chain of atoms", "end", RED))
out.append(text((XA + XB) / 2, Y0 + 40, "wave number ka / π", "middle"))
out.append(vtext(16, "frequency ω / maximum value"))


# --- Right: thermal energy per unit frequency ---
def rx(y):
    return XC + y / 1.1 * (XD - XC)


def ry(u):
    return Y0 - u / 1.1 * (Y0 - Y1)


def energy(y, t):
    """y^2 times the thermal energy of the mode over k T; y = omega/omega_D, t = T/theta_D."""
    return y * y * (y / t) / expm1(y / t) if y else 0.0


out.append(axes(rx, ry, [(v / 4, f"{v / 4:g}") for v in range(5)],
                [(v / 4, f"{v / 4:g}") for v in range(5)], (XC, XD)))
ys = [i / 40 for i in range(41)]
out.append(f'<path d="M{rx(1):.1f} {Y0}V{ry(1):.1f}" stroke="{INK}" stroke-width="0.8"/>')
out.append(path([(rx(y), ry(y * y)) for y in ys], INK, "", 1))
rows = (("classical", INK, "", 1), (f"{it('T')} = {it('θ')}{sub('D')}", RED, "", 2.5),
        (f"{it('T')} = 0.4 {it('θ')}{sub('D')}", BLUE, "7 4", 2),
        (f"{it('T')} = 0.2 {it('θ')}{sub('D')}", GREEN, "2 4", 2))
for t, (_, color, dash, width) in zip((1.0, 0.4, 0.2), rows[1:]):
    out.append(path([(rx(y), ry(energy(y, t))) for y in ys], color, dash, width))
for i, (label, color, dash, width) in enumerate(rows):
    y = 60 + 18 * i
    out.append(path([(414, y), (440, y)], color, dash, width))
    out.append(text(446, y + 4, label))
out.append(text((XC + XD) / 2 - 54, Y0 + 40, f"frequency ω / ω{sub('D')}"))
out.append(vtext(354, "thermal energy per frequency"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
