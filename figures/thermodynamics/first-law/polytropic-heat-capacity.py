"""Molar heat capacity C_k / R of a diatomic ideal gas along a polytropic path p V^k = const,
against the index k, with the band 1 < k < gamma where it is negative.
Used by content/thermodynamics/first-law/polytropic-process.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/polytropic-heat-capacity.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def rect(x, y, w, h, fill="none", color=INK, extra=""):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{color}"{extra}/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.5, extra=""):
    """Straight arrow with a filled head."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 5 * uy:.1f},{by + 5 * ux:.1f} '
               f'{bx + 5 * uy:.1f},{by - 5 * ux:.1f}" fill="{color}"/>')


def num(v, d=0):
    """Number with an explicit sign (a true minus)."""
    return "0" if abs(v) < 0.5 * 10 ** -d else ("+" if v > 0 else "−") + f"{abs(v):.{d}f}"

G = 1.4
CV = 1 / (G - 1)                    # in units of R


def c(k):
    return CV - 1 / (k - 1)


KM, CM = 3.0, 8.0
Y0, Y1 = 262, 22


def px(k):
    return 60 + (k + 0.5) / (KM + 0.5) * 570


def py(v):
    return (Y0 + Y1) / 2 - v / CM * (Y0 - Y1) / 2


rect(px(1), Y1, px(G) - px(1), Y0 - Y1, "#f1d9d3", "none")
path(f"M60 {Y1}V{Y0}H630M60 {py(0):.1f}H630")
path(f"M60 {py(CV):.1f}H630", OCHRE, 1.2, ' stroke-dasharray="2 4"')
path(f"M{px(1):.1f} {Y1}V{Y0}", INK, 1.2, ' stroke-dasharray="6 4"')
for k in (0, 0.5, 1, 1.4, 2, 2.5, 3):
    path(f"M{px(k):.1f} {Y0}v4")
    text(px(k), Y0 + 18, f"{k:g}")
for v in (-8, -4, 0, 4, 8):
    path(f"M60 {py(v):.1f}h-4")
    text(51, py(v) + 4, str(v).replace("-", "−"), anchor="end")
for a, b in ((-0.5, 1 - 1 / (CM - CV)), (1 + 1 / (CM + CV), KM)):
    ks = [a + (b - a) * (i / 40) ** (0.6 if a < 0 else 1.7) for i in range(41)]
    path("M" + "L".join(f"{px(k):.1f} {py(c(k)):.1f}" for k in ks), BLUE, 2.4)
text(345, Y0 + 36, "polytropic index k")
text(0, 0, "molar heat capacity, in units of R", extra=f' transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
out.append(f'<circle cx="{px(0):.1f}" cy="{py(c(0)):.1f}" r="5"/>')
text(px(0), py(c(0)) - 12, "isobaric: 7/2")
rect(px(G) - 5, py(0) - 5, 10, 10, RED)
text(px(G) + 10, py(0) + 18, "adiabatic: 0", RED, "start")
text(px(1) - 7, py(-6), "isothermal: infinite", anchor="end")
text(px(3), py(CV) - 8, "isochoric limit, large k: 5/2", OCHRE, "end")
text(px(G) + 10, py(-5.6), "shaded: 1 &lt; k &lt; 1.4,", RED, "start")
text(px(G) + 10, py(-5.6) + 16, "heat goes in, temperature falls", RED, "start")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
