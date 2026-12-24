"""Squeezed states: noise in the quadrature plane, and the noise seen by a homodyne detector.

Left: one-standard-deviation ellipses of the vacuum, a squeezed vacuum and two displaced squeezed
states (reduced amplitude noise, reduced phase noise), with 6 dB of squeezing. Right: noise
relative to the vacuum, in decibels, against the measured quadrature angle for 10 dB of squeezing,
with perfect detection and with a total efficiency of 0.9.
Used by content/optics/quantum-optics/squeezed-states.md.

Run: python figures/optics/quantum-optics/squeezed-noise-ellipses.py
"""
from math import cos, exp, log, log10, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{extra}>{s}</text>')


class Plot:
    """A rectangular graph: pixel box (left, top, right, bottom) and data ranges."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def x(self, v):
        (l, _, r, _), (a, b) = self.box, self.xr
        return l + (v - a) / (b - a) * (r - l)

    def y(self, v):
        (_, t, _, b), (lo, hi) = self.box, self.yr
        return b - (v - lo) / (hi - lo) * (b - t)

    def axes(self, xt, yt, xlabel, ylabel, fx="{:g}", fy="{:g}", dx=36):
        l, t, r, b = self.box
        ticks = "".join(f"M{self.x(v):.1f} {b}v4" for v in xt)
        ticks += "".join(f"M{l} {self.y(v):.1f}h-4" for v in yt)
        out.append(f'<path d="M{l} {t}V{b}H{r}{ticks}" fill="none" stroke="{INK}"/>')
        for v in xt:
            text(self.x(v), b + 18, fx.format(v).replace("-", "−"), "middle")
        for v in yt:
            text(l - 7, self.y(v) + 4.5, fy.format(v).replace("-", "−"), "end")
        text((l + r) / 2, b + 38, xlabel, "middle")
        ym = (t + b) / 2
        if ylabel:
            text(l - dx, ym, ylabel, "middle", extra=f' transform="rotate(-90 {l - dx} {ym:.1f})"')

    def curve(self, pts, color, dash="", width=2):
        d = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        style = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{d}" fill="none" stroke="{color}" '
                   f'stroke-width="{width}"{style}/>')


def key(x, y, s, color, dash=""):
    """Legend entry: a piece of line and its label."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y - 4.5}h28" stroke="{color}" stroke-width="2"{style}/>')
    text(x + 34, y, s)


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

S = 46          # pixels per unit of quadrature
OX, OY = 72, 232


def ellipse(x, y, r, angle, color, fill, dash=""):
    """State with variance e^(-2r)/4 along the direction at `angle` (degrees) to the X1 axis."""
    style = f' stroke-dasharray="{dash}"' if dash else ""
    cx, cy = OX + S * x, OY - S * y
    out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{S * exp(-r) / 2:.1f}" '
               f'ry="{S * exp(r) / 2:.1f}" transform="rotate({-angle} {cx:.1f} {cy:.1f})" '
               f'fill="{fill}" fill-opacity="0.3" stroke="{color}" stroke-width="2"{style}/>')


R6 = 6 / (20 * log10(exp(1)))      # squeezing parameter of 6 dB
out.append(f'<path d="M14 {OY}H345M{OX} 285V28M339 {OY - 4}l6 4l-6 4M{OX - 4} 34l4 -6l4 6" '
           f'fill="none" stroke="{INK}"/>')
ellipse(0, 0, R6, 0, BLUE, BLUE)
ellipse(0, 0, 0, 0, INK, "none", "4 3")
A = 3.7
for deg, r, col in ((12, R6, GREEN), (52, -R6, RED)):
    x, y = A * cos(radians(deg)), A * sin(radians(deg))
    out.append(f'<path d="M{OX} {OY}L{OX + S * x:.1f} {OY - S * y:.1f}" stroke="{INK}" '
               f'stroke-width="0.8" stroke-dasharray="2 3"/>')
    ellipse(x, y, r, deg, col, col)
    ellipse(x, y, 0, 0, INK, "none", "4 3")
text(338, OY + 18, "X₁", "end")
text(OX + 8, 36, "X₂")
text(OX + 32, OY + 42, "squeezed vacuum", color=BLUE)
text(345, 124, "less amplitude noise", "end", GREEN)
text(245, 60, "less phase noise", color=RED)

q = Plot((440, 30, 645, 240), (0, 180), (-12, 12))
q.axes((0, 45, 90, 135, 180), (-10, -5, 0, 5, 10), "quadrature angle θ (degrees)",
       "noise relative to vacuum (dB)", dx=38)
r = log(10) / 2


def db(deg, eta):
    v = exp(-2 * r) * cos(radians(deg)) ** 2 + exp(2 * r) * sin(radians(deg)) ** 2
    return 10 * log10(eta * v + 1 - eta)


out.append(f'<path d="M440 {q.y(0):.1f}H645" stroke="{INK}" stroke-dasharray="4 3"/>')
DEG = [*range(0, 20), *range(20, 160, 4), *range(160, 181)]
q.curve([(d, db(d, 1)) for d in DEG], BLUE)
q.curve([(d, db(d, 0.9)) for d in DEG], RED, "6 3")
text(q.x(90), q.y(0) - 6, "vacuum", "middle")
key(498, 176, "η = 1", BLUE)
key(498, 196, "η = 0.9", RED, "6 3")
save(660, 292)
