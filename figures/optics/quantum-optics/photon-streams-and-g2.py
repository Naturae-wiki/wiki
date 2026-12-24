"""Second-order correlation of light against delay, and streams of detected photons.

Left: simulated arrival times with the same mean rate for bunched (thermal), random (coherent) and
antibunched (single emitter) light. Right: the normalized correlation g2 against the delay for
thermal light with a Gaussian spectrum, coherent light, a weakly pumped two-level emitter and the
same emitter driven by a strong resonant laser. Time unit: coherence time of the thermal light,
or lifetime of the emitter.
Used by content/optics/quantum-optics/photon-correlations.md.

Run: python figures/optics/quantum-optics/photon-streams-and-g2.py
"""
from math import cos, exp, pi, sin, sqrt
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

rng = Random(123)
T = 50.0       # length of each stream, in time units
RATE = 0.5     # mean number of photons per time unit


def random_stream():
    t, ev = 0.0, []
    while (t := t + rng.expovariate(RATE)) < T:
        ev.append(t)
    return ev


def antibunched():
    """Emitter: wait for excitation, then for emission (two exponential steps, equal means)."""
    t, ev = 0.0, []
    while (t := t + rng.expovariate(2 * RATE) + rng.expovariate(2 * RATE)) < T:
        ev.append(t)
    return ev


def bunched():
    """Thermal light: rate |E|^2 with E a sum of 40 waves with a Gaussian spread of frequency."""
    waves = [(rng.gauss(0, 0.9), rng.uniform(0, 2 * pi)) for _ in range(40)]
    ev, t, dt = [], 0.0, 0.01
    while t < T:
        re = sum(cos(w * t + p) for w, p in waves)
        im = sum(sin(w * t + p) for w, p in waves)
        if rng.random() < RATE * dt * (re * re + im * im) / len(waves):
            ev.append(t)
        t += dt
    return ev


for y, name, ev, color in ((62, "thermal: bunched", bunched(), RED),
                           (138, "coherent: random", random_stream(), INK),
                           (214, "one emitter: antibunched", antibunched(), BLUE)):
    text(20, y - 24, name, color=color)
    d = "".join(f"M{20 + t / T * 280:.1f} {y - 14}v28" for t in ev)
    out.append(f'<path d="M20 {y}h280" stroke="{INK}" stroke-width="0.7"/>'
               f'<path d="{d}" stroke="{color}" stroke-width="1.5"/>')
text(160, 268, "time of detection", "middle")


def driven(t, om=5.0):
    """Resonance fluorescence, Rabi frequency om in units of the decay rate, exact resonance."""
    o = sqrt(om * om - 1 / 16)
    return 1 - exp(-0.75 * t) * (cos(o * t) + 0.75 / o * sin(o * t))


xs = [i / 40 for i in range(161)]
q = Plot((375, 30, 645, 230), (0, 4), (0, 2))
q.axes((0, 1, 2, 3, 4), (0, 1, 2), "delay τ (in units of the characteristic time)", "", fx="{:g}")
q.curve([(t, 1 + exp(-pi * t * t)) for t in xs], RED, "7 3")
q.curve([(0, 1), (4, 1)], INK, width=1.3)
q.curve([(t, 1 - exp(-1.05 * t)) for t in xs], BLUE)
q.curve([(t, driven(t)) for t in xs], GREEN, "2 3")
text(q.x(0.5), q.y(1.75), "thermal", color=RED)
text(q.x(3.98), q.y(1.15), "coherent", "end")
text(q.x(1.15), q.y(0.38), "emitter, weak pump", color=BLUE)
text(q.x(1.02), q.y(1.5), "emitter, strong laser", color=GREEN)
out.append(f'<text x="347" y="16" font-size="13" fill="{INK}">g⁽²⁾(τ)</text>')
save(660, 280)
