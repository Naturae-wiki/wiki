"""Intensity interferometry: fluctuations seen by two detectors, and the correlation of Sirius.

Left: simulated intensity at two points lit by a source of many independent emitters, for two
separations of the detectors (close: the fluctuations agree; at the first zero of the degree of
coherence: they are unrelated). Right: excess intensity correlation |gamma|^2 (solid) and fringe
visibility |gamma| (dashed) for a uniform disc of 6.0 milliarcseconds at 450 nm.
Used by content/optics/coherence/intensity-interferometry.md.

Run: python figures/optics/coherence/intensity-correlation-of-a-star.py
"""
from cmath import exp
from math import cos, pi, sin, sqrt
from pathlib import Path
from random import Random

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

THETA = 6.0e-3 / 3600 * pi / 180   # angular diameter, rad
LAM = 450e-9                       # wavelength, m


def gamma(d):
    """Degree of coherence 2 J1(v)/v of a uniform disc; J1 from its integral representation."""
    v = pi * THETA * d / LAM
    if v < 1e-9:
        return 1.0
    n = 400
    j1 = sum(cos((k + 0.5) * pi / n - v * sin((k + 0.5) * pi / n)) for k in range(n)) / n
    return 2 * j1 / v


def smooth_noise(rng, n, width):
    """Complex Gaussian noise with a Gaussian correlation in time, unit mean square."""
    w = [2.718281828 ** (-(j / width) ** 2) for j in range(-3 * width, 3 * width + 1)]
    norm = sqrt(2 * sum(a * a for a in w))
    raw = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n + 6 * width)]
    return [sum(a * raw[i + j] for j, a in enumerate(w)) / norm for i in range(n)]


rng = Random(7)
N = 131
a, b = smooth_noise(rng, N, 5), smooth_noise(rng, N, 5)
for top, d, label in ((34, 3.0, "3 m apart"), (166, 1.21967 * LAM / THETA, "18.9 m apart")):
    g = gamma(d)
    p = Plot((40, top, 320, top + 96), (0, N - 1), (0, 4.6))
    out.append(f'<path d="M40 {top}V{top + 96}H320" fill="none" stroke="{INK}"/>')
    p.curve([(i, abs(z) ** 2) for i, z in enumerate(a)], BLUE)
    p.curve([(i, abs(g * z + sqrt(1 - g * g) * y) ** 2) for i, (z, y) in enumerate(zip(a, b))],
            RED, "5 3")
    text(318, top - 6, label, "end")
text(40, 14, "intensity at the two detectors")
text(180, 282, "time", "middle")
q = Plot((400, 28, 645, 244), (0, 30), (0, 1.0))
q.axes((0, 10, 20, 30), (0, 0.5, 1), "separation d (m)", "")
q.curve([(k * 0.5, gamma(k * 0.5) ** 2) for k in range(61)], INK)
q.curve([(k * 0.5, abs(gamma(k * 0.5))) for k in range(61)], GREEN, "6 4")
key(505, 44, "|γ|² (intensities)", INK)
key(505, 64, "|γ| (fringes)", GREEN, "6 4")
save(660, 292)
