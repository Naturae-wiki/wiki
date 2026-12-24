"""How the density of dark energy changes for different equations of state, and the effect on distances.

Left: density divided by its present value, rho/rho_0 = a^(-3(1 + w0 + wa)) exp(-3 wa (1 - a)),
against redshift for w = -1, for constant w = -0.9, and for w0 = -0.803, wa = -0.72 (fit of
arXiv:2511.07517 to DESI + microwave background + recalibrated DES supernovae). Matter is shown for comparison.
Right: change of the comoving distance relative to w = -1, in per cent, at fixed H0 and
Omega_m = 0.31 in a flat universe (Simpson's rule).
Used by content/cosmology/dark-matter-and-dark-energy/dark-energy-and-cosmological-constant.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/dark-matter-and-dark-energy/dark-energy-density-and-distances.py
"""
from math import exp, sqrt
from math import log10
from pathlib import Path

W, H = 680, 330
INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"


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


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

OM = 0.31
MODELS = [("w = −1", -1.0, 0.0, INK, ""), ("w = −0.9", -0.9, 0.0, BLUE, "8 4"),
          ("varying w", -0.803, -0.72, RED, "2 4")]


def density(z, w0, wa):
    """Dark energy density in units of its present value."""
    a = 1 / (1 + z)
    return a ** (-3 * (1 + w0 + wa)) * exp(-3 * wa * (1 - a))


def distance(z, w0, wa, n=60):
    """Comoving distance in units of c/H0."""
    s = 0.0
    for i in range(n + 1):
        x = i * z / n
        s += (1 if i in (0, n) else 4 if i % 2 else 2) / sqrt(OM * (1 + x) ** 3 + (1 - OM) * density(x, w0, wa))
    return s * z / n / 3


p = Plot((58, 34, 320, 280), (0, 2.5), (0, 2))
q = Plot((410, 34, 664, 280), (0, 2.5), (-3, 1))
zs = [i / 25 for i in range(63)]
m = [(z, OM / (1 - OM) * (1 + z) ** 3) for z in zs]
p.curve([v for v in m if v[1] < 2], GREEN, "", 1.2)
for name, w0, wa, color, dash in MODELS:
    p.curve([(z, density(z, w0, wa)) for z in zs], color, dash, 2.5)
    q.curve([(z, 100 * (distance(z, w0, wa) / distance(z, -1, 0) - 1) if z else 0) for z in zs], color, dash, 2.5)
ticks = {0: "0", 0.5: "0.5", 1: "1", 1.5: "1.5", 2: "2", 2.5: "2.5"}
p.axes(ticks, {0: "0", 0.5: "0.5", 1: "1", 1.5: "1.5", 2: "2"}, "redshift z", "density / its value today", 40)
q.axes(ticks, {v: str(v).replace("-", "−") for v in (-3, -2, -1, 0, 1)}, "redshift z", "change of distance (%)", 36)
text(58, 18, "(a) Density of dark energy")
text(410, 18, "(b) Effect on distances")
text(p.x(0.85), p.y(1.82), "matter", "start", GREEN)
text(p.x(2.45), p.y(1.52), "w = −0.9", "end", BLUE)
text(p.x(2.45), p.y(1.05), "w = −1", "end")
text(p.x(1.75), p.y(0.5), "varying w", "end", RED)
text(q.x(2.45), q.y(0.15), "w = −1", "end")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
