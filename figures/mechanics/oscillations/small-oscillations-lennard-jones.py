"""Lennard-Jones well and its parabola, and how the frequency falls with energy.

Left: V(r) = (r0/r)^12 - 2 (r0/r)^6 in units of the well depth, with the parabola of equal
curvature at the minimum. Right: the exact frequency, from the period integral, relative to the
small-oscillation value, against the energy above the bottom of the well; dashed, the first
correction 1 - 22.75 (A/r0)^2 with A^2 = E/36.
Used by content/mechanics/oscillations/small-oscillations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/small-oscillations-lennard-jones.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def poly(points, color=INK, width=2, dash=""):
    path("M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points), color, width, dash)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def v(r):
    return r ** -12 - 2 * r ** -6


def freq(e, n=2000):
    """omega/omega_0 at energy e above the minimum (mass 1, omega_0^2 = 72)."""
    rin, rout = (1 + sqrt(e)) ** (-1 / 6), (1 - sqrt(e)) ** (-1 / 6)
    c, h, total = (rin + rout) / 2, (rout - rin) / 2, 0.0
    for i in range(n):
        a = -pi / 2 + pi * (i + 0.5) / n
        total += h * cos(a) / sqrt(2 * (e - 1 - v(c + h * sin(a))))
    return 2 * pi / (2 * total * pi / n) / sqrt(72)


# --- Left: potential ---
X0, X1, Y0, Y1 = 58, 318, 250, 24


def px(r):
    return X0 + (r - 0.85) / 0.75 * (X1 - X0)


def py(e):
    return Y0 - (e + 1.15) / 1.65 * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(r):.1f} {Y0}v4" for r in (0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5))
     + "".join(f"M{X0} {py(e):.1f}h-4" for e in (-1, -0.5, 0, 0.5)))
path(f"M{X0} {py(0):.1f}H{X1}", INK, 0.7, "2 3")
# Shade the range of motion at energy 0.05 above the bottom.
a, b = (1 + sqrt(0.05)) ** (-1 / 6), (1 - sqrt(0.05)) ** (-1 / 6)
out.append(f'<rect x="{px(a):.1f}" y="{Y1}" width="{px(b) - px(a):.1f}" height="{Y0 - Y1}" '
           f'fill="{OCHRE}" opacity="0.22"/>')
poly([(px(r), py(v(r))) for r in (0.8753 + i * 0.7247 / 120 for i in range(121)) if v(r) <= 0.5], BLUE, 2.2)
q = sqrt(1.5 / 36)
poly([(px(1 + q * i / 20), py(-1 + 36 * (q * i / 20) ** 2)) for i in range(-20, 21) if 1 + q * i / 20 > 0.855], RED, 2, "6 4")
for r in (0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5):
    text(px(r), Y0 + 18, f"{r:.1f}", "middle")
for e, s in ((-1, "−1"), (-0.5, "−0.5"), (0, "0"), (0.5, "0.5")):
    text(X0 - 8, py(e) + 4, s, "end")
text((X0 + X1) / 2, Y0 + 38, f'distance {it("r")} / {it("r")}₀', "middle")
text(0, 0, f'potential energy {it("V")} / {it("ε")}', "middle", INK,
     f' transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)"')
text(px(1.225), py(0.28), "parabola of equal", "start", RED)
text(px(1.225), py(0.28) + 15, "curvature at the minimum", "start", RED)
text(px(1.30), py(-0.66), "Lennard-Jones", "start", BLUE)

# --- Right: frequency against energy ---
U0, U1 = 408, 640


def ux(e):
    return U0 + e / 0.6 * (U1 - U0)


def uy(w):
    return Y0 - (w - 0.5) / 0.55 * (Y0 - Y1)


path(f"M{U0} {Y1}V{Y0}H{U1}" + "".join(f"M{ux(e / 10):.1f} {Y0}v4" for e in range(7))
     + "".join(f"M{U0} {uy(w / 10):.1f}h-4" for w in range(5, 11)))
path(f"M{U0} {uy(1):.1f}H{U1}", INK, 0.7, "2 3")
poly([(ux(0), uy(1))] + [(ux(i / 50), uy(freq(i / 50))) for i in range(1, 30)], BLUE, 2.2)
poly([(ux(0), uy(1)), (ux(0.58), uy(1 - 22.75 * 0.58 / 36))], RED, 2, "6 4")
for e in range(7):
    text(ux(e / 10), Y0 + 18, f"{e / 10:g}", "middle")
for w in range(5, 11):
    text(U0 - 8, uy(w / 10) + 4, f"{w / 10:.1f}", "end")
text((U0 + U1) / 2, Y0 + 38, f'energy above the minimum / {it("ε")}', "middle")
text(0, 0, f'frequency {it("ω")} / {it("ω")}₀', "middle", INK, f' transform="translate(368 {(Y0 + Y1) / 2}) rotate(-90)"')
text(U1, uy(1) - 6, "harmonic", "end")
text(ux(0.33), uy(0.83), "first correction", "start", RED)
text(ux(0.36), uy(0.70), "exact", "end", BLUE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
