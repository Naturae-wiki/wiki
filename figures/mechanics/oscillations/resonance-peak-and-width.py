"""Resonance curves: amplitude for several quality factors, and absorbed power with its width.

Left: amplitude over the static displacement F0/k, with a dot at each maximum. Right: mean power
absorbed over its largest value, with the full width at half maximum, exactly omega0/Q.
Used by content/mechanics/oscillations/resonance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/resonance-peak-and-width.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(f, a, b, n, X, Y, color=INK, width=2, dash=""):
    """Polyline of y = f(t) for t from a to b, through the pixel maps X and Y."""
    ts = [a + (b - a) * i / n for i in range(n + 1)]
    path("M" + "L".join(f"{X(t):.1f} {Y(f(t)):.1f}" for t in ts), color, width, dash)


def dot(x, y, color, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

Y0, Y1 = 255, 40


def gain(r, q):
    """Amplitude in units of F0/k at frequency r = omega/omega0."""
    return 1 / hypot(1 - r * r, r / q)


def power(r, q):
    """Mean absorbed power in units of its value at omega0."""
    return (r / q * gain(r, q)) ** 2


def X(r):
    return 50 + r / 2 * 265


def Y(v):
    return Y0 - v / 4.4 * (Y0 - Y1)


path(f"M50 {Y1 - 8}V{Y0}H{X(2):.1f}" + "".join(f"M{X(i / 2):.1f} {Y0}v4" for i in range(5))
     + "".join(f"M50 {Y(v):.1f}h-4" for v in range(5)))
path(f"M{X(1):.1f} {Y0}V{Y1}", INK, 1, "2 3")
for i, (q, name, color, dash) in enumerate(((4, "4", RED, ""), (2, "2", BLUE, "8 3"), (1, "1", GREEN, "3 3"),
                                            (1 / sqrt(2), "0.71", OCHRE, "9 3 2 3"))):
    curve(lambda r: gain(r, q), 0, 2, 100, X, Y, color, 2, dash)
    top = sqrt(max(0, 1 - 1 / (2 * q * q)))
    dot(X(top), Y(gain(top, q)), color)
    path(f"M222 {52 + 18 * i}h28", color, 2, dash)
    text(257, 56 + 18 * i, f'{it("Q")} = {name}', "start", color)
for i in range(5):
    text(X(i / 2), Y0 + 17, f"{i / 2:g}", "middle")
    text(43, Y(i) + 4, str(i), "end")
text(X(1), Y0 + 42, f'driving frequency {it("ω")} / {it("ω")}₀', "middle")
text(16, 18, f'amplitude / ({it("F")}₀/{it("k")})')


def X2(r):
    return 390 + (r - 0.5) * 250


def Y2(v):
    return Y0 - v / 1.1 * (Y0 - Y1)


path(f"M390 {Y1 - 8}V{Y0}H{X2(1.5):.1f}" + "".join(f"M{X2(0.5 + i / 4):.1f} {Y0}v4" for i in range(5))
     + "".join(f"M390 {Y2(v / 2):.1f}h-4" for v in range(3)))
path(f"M390 {Y2(0.5):.1f}H{X2(1.5):.1f}M{X2(1):.1f} {Y0}V{Y2(1):.1f}", INK, 1, "2 3")
for q, color, dash in ((4, BLUE, "8 3"), (10, RED, "")):
    curve(lambda r: power(r, q), 0.5, 1.5, 100, X2, Y2, color, 2, dash)
    c = sqrt(1 + 1 / (4 * q * q))
    a, b = c - 1 / (2 * q), c + 1 / (2 * q)
    for r in (a, b):
        dot(X2(r), Y2(power(r, q)), color, 3.5)
    if q == 10:
        path(f"M{X2(a):.1f} {Y2(0.5):.1f}H{X2(b):.1f}", color, 3)
path(f"M{X2(1.03):.1f} {Y2(0.5) - 3:.1f}L{X2(1.17):.1f} {Y2(0.72):.1f}", RED)
text(X2(1.18), Y2(0.72) - 2, f'width {it("ω")}₀/{it("Q")}', "start", RED)
for i, (q, color, dash) in enumerate(((10, RED, ""), (4, BLUE, "8 3"))):
    path(f"M400 {44 + 18 * i}h28", color, 2, dash)
    text(434, 48 + 18 * i, f'{it("Q")} = {q}', "start", color)
for i in range(5):
    text(X2(0.5 + i / 4), Y0 + 17, f"{0.5 + i / 4:g}", "middle")
for v in range(3):
    text(383, Y2(v / 2) + 4, f"{v / 2:g}", "end")
text(X2(1), Y0 + 42, f'driving frequency {it("ω")} / {it("ω")}₀', "middle")
text(356, 18, "mean power / maximum")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
