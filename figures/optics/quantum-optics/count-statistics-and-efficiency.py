"""Photon counting with an imperfect detector.

Left: distribution of counts for three states of a single mode with 10 photons on average (number
state, coherent state, thermal light), detected with efficiency 0.6. Right: variance of the counts
divided by their mean against the efficiency, for three states with a mean of 2 photons: every
curve is a straight line through 1 at zero efficiency.
Used by content/optics/quantum-optics/photodetection.md.

Run: python figures/optics/quantum-optics/count-statistics-and-efficiency.py
"""
from math import comb, exp, factorial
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

N, ETA = 10, 0.6
M = N * ETA
fock = [comb(N, m) * ETA**m * (1 - ETA) ** (N - m) if m <= N else 0 for m in range(21)]
coherent = [exp(-M) * M**m / factorial(m) for m in range(21)]
thermal = [M**m / (1 + M) ** (m + 1) for m in range(21)]

p = Plot((58, 30, 345, 240), (-0.7, 20.7), (0, 0.3))
p.axes((0, 5, 10, 15, 20), (0, 0.1, 0.2, 0.3), "number of counts m", "probability", dx=42)
for m, v in enumerate(fock):
    if v > 1e-4:
        out.append(f'<rect x="{p.x(m) - 4.5:.1f}" y="{p.y(v):.1f}" width="9" '
                   f'height="{p.y(0) - p.y(v):.1f}" fill="{BLUE}" fill-opacity="0.45"/>')
p.curve(list(enumerate(coherent)), INK, width=1)
for m, v in enumerate(coherent):
    out.append(f'<circle cx="{p.x(m):.1f}" cy="{p.y(v):.1f}" r="3.2" fill="{INK}"/>')
p.curve(list(enumerate(thermal)), RED, "4 3", width=1)
for m, v in enumerate(thermal):
    out.append(f'<rect x="{p.x(m) - 2.8:.1f}" y="{p.y(v) - 2.8:.1f}" width="5.6" height="5.6" '
               f'fill="#fbf8f2" stroke="{RED}" stroke-width="1.4"/>')
out.append(f'<rect x="214" y="35" width="9" height="12" fill="{BLUE}" fill-opacity="0.45"/>')
text(232, 46, "number state")
out.append(f'<circle cx="218.5" cy="61" r="3.2" fill="{INK}"/>')
text(232, 66, "coherent state")
out.append(f'<rect x="215.7" y="78.2" width="5.6" height="5.6" fill="#fbf8f2" stroke="{RED}" '
           f'stroke-width="1.4"/>')
text(232, 86, "thermal light")

q = Plot((430, 30, 640, 240), (0, 1), (0, 3))
q.axes((0, 0.5, 1), (0, 1, 2, 3), "detection efficiency η", "variance / mean of the counts", dx=32)
NBAR = 2
q.curve([(0, 1), (1, 1 + NBAR)], RED, "4 3")
q.curve([(0, 1), (1, 1)], INK)
q.curve([(0, 1), (1, 0)], BLUE, "9 4")
text(q.x(0.52), q.y(2.35), "thermal", "end", RED)
text(q.x(0.97), q.y(1.08), "coherent", "end")
text(q.x(0.56), q.y(0.24), "number state", "end", BLUE)
save(660, 288)
