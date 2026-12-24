"""Gravitational lensing: the angles of the lens equation, and what a lens does to round sources.

Left: observer O, lens L and source S in the thin-lens approximation (angles greatly
exaggerated). The two rays reach O from the directions of the images, given by the point-lens
equation theta = (beta +- sqrt(beta^2 + 4 theta_E^2))/2.
Right: images of round sources of radius 0.13 (in units of the Einstein radius) behind an
isothermal lens, which moves every point of the source radially by one Einstein radius. Each
outline is computed point by point. Small dashed circles show the sources without the lens.
Used by content/cosmology/large-scale-structure/gravitational-lensing.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/large-scale-structure/lens-geometry-and-image-shapes.py
"""
from math import cos, hypot, pi, sin, sqrt
from math import log10
from pathlib import Path

W, H = 680, 330
INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"


class Plot:
    """A small plotting frame: data ranges xr, yr drawn in the pixel box (left, top, right, bottom)."""

    def __init__(self, box, xr, yr, xlog=False, ylog=False):
        self.box, self.xr, self.yr, self.xlog, self.ylog = box, xr, yr, xlog, ylog

    def x(self, v):
        f, (a, b) = (log10 if self.xlog else float), self.xr
        return self.box[0] + (f(v) - f(a)) / (f(b) - f(a)) * (self.box[2] - self.box[0])

    def y(self, v):
        f, (a, b) = (log10 if self.ylog else float), self.yr
        return self.box[3] - (f(v) - f(a)) / (f(b) - f(a)) * (self.box[3] - self.box[1])

    def axes(self, xt, yt, xlab, ylab, ypad=40):
        """Axes with ticks given as {value: label}, and axis titles."""
        l, t, r, b = self.box
        d = f"M{l} {t}V{b}H{r}" + "".join(f"M{self.x(v):.1f} {b}v4" for v in xt)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v in yt)
        out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
        for v, s in xt.items():
            text(self.x(v), b + 18, s, "middle")
        for v, s in yt.items():
            text(l - 7, self.y(v) + 4.5, s, "end")
        text((l + r) / 2, b + 37, xlab, "middle")
        out.append(f'<text transform="translate({l - ypad} {(t + b) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylab}</text>')

    def curve(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>')


def text(x, y, s, anchor="start", color=INK):
    fill = "" if color == INK else f' fill="{color}"'
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, index):
    """Italic symbol with a subscript (dy, because baseline-shift is not supported everywhere)."""
    return f'{it(s)}<tspan font-size="10" dy="3">{index}</tspan><tspan dy="-3">&#8203;</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- (a) geometry: x along the line of sight, angles as slopes ---
XO, XL, XS, Y0 = 30, 200, 335, 190
BETA, THETA_E = 0.16, 0.36                     # slopes in the drawing
t1 = (BETA + sqrt(BETA**2 + 4 * THETA_E**2)) / 2
t2 = (BETA - sqrt(BETA**2 + 4 * THETA_E**2)) / 2
ys = Y0 - BETA * (XS - XO)


def line(x1, y1, x2, y2, color=INK, dash="", width=1.5):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{color}" '
               f'stroke-width="{width}"{style}/>')


line(XO, Y0, XS + 12, Y0, INK, "2 4", 1)
line(XL, 50, XL, 285, INK, "", 1)
line(XS, 40, XS, 285, INK, "", 1)
line(XO, Y0, XS, ys, INK, "7 4", 1)
for t in (t1, t2):
    yl = Y0 - t * (XL - XO)
    line(XS, ys, XL, yl, RED, "", 2)
    line(XL, yl, XO, Y0, RED, "", 2)
    line(XL, yl, XS, Y0 - t * (XS - XO), BLUE, "3 3", 1.5)
    out.append(f'<circle cx="{XS}" cy="{Y0 - t * (XS - XO):.1f}" r="5" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<circle cx="{XL}" cy="{Y0}" r="9"/><circle cx="{XO}" cy="{Y0}" r="4"/>')
out.append(f'<circle cx="{XS}" cy="{ys:.1f}" r="6" fill="{RED}"/>')


def arc(r, slope):
    """Arc of radius r at the observer from the axis up to a line of the given slope."""
    n = hypot(1, slope)
    out.append(f'<path d="M{XO + r} {Y0}A{r} {r} 0 0 0 {XO + r / n:.1f} {Y0 - r * slope / n:.1f}" '
               f'fill="none" stroke="{INK}"/>')


arc(95, BETA)
arc(60, t1)
text(XO + 99, Y0 - 4, "β")
text(XO + 62, Y0 - 18, "θ")
yl = Y0 - t1 * (XL - XO)
text(XL + 44, yl + 1, "α", "start")
text(XO - 4, Y0 + 24, "observer", "start")
text(XL + 12, Y0 + 20, "lens")
text(XS + 11, ys + 5, "S", "start", RED)
text(XS - 6, Y0 - t1 * (XS - XO) - 9, "image", "end", BLUE)
text(XS - 9, Y0 - t2 * (XS - XO) + 16, "image", "end", BLUE)
out.append(f'<path d="M{XO} 300H{XL}M{XL} 300H{XS}M{XO} 296v8M{XL} 296v8M{XS} 296v8" stroke="{INK}"/>')
text((XO + XL) / 2, 319, sub("D", "L"), "middle")
text((XL + XS) / 2, 319, sub("D", "LS"), "middle")
text(10, 18, "(a) Angles in the lens equation")

# --- (b) images behind an isothermal lens ---
CX, CY, SC = 530, 175, 58
text(395, 18, "(b) Images of round sources")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{SC}" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="5"/>')
RS = 0.13
for x, y in ((0.22, 0.12), (-0.95, 0.78), (1.05, 0.75), (-0.42, -1.15), (0.75, -0.95), (-1.35, -0.45)):
    sx, sy = CX + SC * x, CY - SC * y
    out.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{SC * RS:.1f}" fill="none" stroke="{INK}" '
               'stroke-dasharray="3 2"/>')
    outline = [(x + RS * cos(2 * pi * i / 48), y + RS * sin(2 * pi * i / 48)) for i in range(48)]
    outer, inner = [], []
    for u, v in outline:
        b = hypot(u, v)
        outer.append((u * (1 + 1 / b), v * (1 + 1 / b)))        # theta = beta + theta_E
        if b < 1:
            inner.append((u * (1 - 1 / b), v * (1 - 1 / b)))    # theta = beta - theta_E
    for img in (outer, inner):
        if len(img) == 48:
            pts = " ".join(f"{CX + SC * a:.1f},{CY - SC * b:.1f}" for a, b in img)
            out.append(f'<polygon points="{pts}" fill="{BLUE}" fill-opacity="0.55" stroke="{BLUE}"/>')
text(CX, 319, "dotted: Einstein radius", "middle")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
