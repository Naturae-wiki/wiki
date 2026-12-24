"""Depth profile of electromagnetic showers and energy resolution of calorimeters.

Left: fraction of the energy deposited per radiation length in lead tungstate (critical energy
9.64 MeV) by electrons of 1, 10, 100 and 1000 GeV: gamma-distribution parametrization with b = 0.5
and maximum at ln(E/Ec) - 0.5. Right: relative resolution, stochastic, constant and noise terms
added in quadrature: crystal (2.8 %, 0.3 %, 0.12 GeV), sampling electromagnetic (10 %, 0.7 %)
and hadronic (50 %, 3 %); typical values.
Used by content/experimental-methods/detectors-and-accelerators/calorimeters.md.
"""

from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="middle", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=1.5, head=8):
    a = atan2(y2 - y1, x2 - x1)
    path(f"M{x1:.1f} {y1:.1f}L{x2 - head * 0.7 * cos(a):.1f} {y2 - head * 0.7 * sin(a):.1f}", color, width)
    p = [(x2 - head * cos(a + s), y2 - head * sin(a + s)) for s in (0.4, -0.4)]
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {p[0][0]:.1f},{p[0][1]:.1f} '
               f'{p[1][0]:.1f},{p[1][1]:.1f}" fill="{color}"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")


EC, B = 9.64, 0.5                     # MeV, 1/X0
Y0, Y1 = 275, 45


def tmax(e_gev):
    return log(e_gev * 1000 / EC) - 0.5


def profile(t, e_gev):
    a = 1 + B * tmax(e_gev)
    return B * (B * t) ** (a - 1) * exp(-B * t) / gamma(a) if t > 0 else 0.0


def X(t):
    return 68 + t / 30 * 240


def Y(f):
    return Y0 - f / 0.16 * (Y0 - Y1)


path(f"M68 {Y1}V{Y0}H308")
for t in range(0, 31, 5):
    path(f"M{X(t):.1f} {Y0}v5")
    text(X(t), Y0 + 19, str(t))
for k in (0, 5, 10, 15):
    path(f"M68 {Y(k / 100):.1f}h-5")
    text(59, Y(k / 100) + 4, f"{k}%", "end")
path(f"M{X(25.8):.1f} 175V{Y0}", INK, 1.2, "2 4")
text(X(25.8), 153, "CMS")
text(X(25.8), 168, "crystal")
for e, color, dash, s in ((1, OCHRE, "2 4", "1 GeV"), (10, RED, "7 4", "10 GeV"),
                          (100, BLUE, "", "100 GeV"), (1000, GREEN, "10 3 2 3", "1 TeV")):
    curve([(X(0.5 * i), Y(profile(0.5 * i, e))) for i in range(61)], color, 2.1, dash)
    y = 55 + 19 * round(log10(e))
    path(f"M208 {y - 4}H244", color, 2.1, dash)
    text(250, y, s, "start", color)
text(188, 20, "energy deposited per radiation length")
text(188, Y0 + 39, "depth (radiation lengths)")


def rx(e):
    return 400 + log10(e) / 3 * 240


def ry(r):
    return Y0 - (log10(r) + 1) / 3 * (Y0 - Y1)


path(f"M400 {Y1}V{Y0}H640")
for e in (1, 10, 100, 1000):
    path(f"M{rx(e):.1f} {Y0}v5")
    text(rx(e), Y0 + 19, str(e))
for r, s in ((0.1, "0.1%"), (1, "1%"), (10, "10%"), (100, "100%")):
    path(f"M400 {ry(r):.1f}h-5")
    text(391, ry(r) + 4, s, "end")
for s, c, n, color, dash in ((50, 3, 0, GREEN, "2 4"), (10, 0.7, 0, RED, "7 4"), (2.8, 0.3, 12, BLUE, "")):
    curve([(rx(e), ry(sqrt(s * s / e + c * c + (n / e) ** 2)))
           for e in (10 ** (i / 10) for i in range(31))], color, 2.2, dash)
text(rx(30), ry(15), "hadronic", "start", GREEN)
text(rx(30), ry(2.9), "sampling", "start", RED)
text(rx(4), ry(0.45), "crystal", color=BLUE)
text(520, 20, "relative energy resolution")
text(520, Y0 + 39, "energy (GeV)")
save(660, 325)
