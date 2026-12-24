"""Cavity quantum electrodynamics: decay of an excited atom and transmission of the cavity.

Left: probability that an initially excited atom is still excited, against time, in free space,
in a cavity with weak coupling (faster decay) and with strong coupling (damped oscillation).
Right: transmission of a weak probe against its frequency, for the empty cavity and with one
atom in resonance, for the optical cavity of the page (g, kappa, gamma)/2pi = (35, 8.3, 5.2) MHz.
Used by content/optics/quantum-optics/cavity-qed.md.

Run: python figures/optics/quantum-optics/cavity-qed-regimes.py
"""
from cmath import exp, sqrt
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

def excited(t, g, kappa, gamma=1.0):
    """|c_e|^2 for c_e' = -i g c_1 - gamma/2 c_e, c_1' = -i g c_e - kappa/2 c_1, c_e(0) = 1."""
    s = sqrt((kappa - gamma) ** 2 / 16 - g * g)
    m = (kappa + gamma) / 4
    lp, lm = -m + s, -m - s
    # c_e = A e^(lp t) + B e^(lm t) with A + B = 1 and derivative -gamma/2 at t = 0
    a = (-gamma / 2 - lm) / (lp - lm)
    return abs(a * exp(lp * t) + (1 - a) * exp(lm * t)) ** 2


ts = [i / 45 for i in range(136)]
p = Plot((58, 30, 320, 236), (0, 3), (0, 1))
p.axes((0, 1, 2, 3), (0, 0.5, 1), "time × γ", "probability of excited atom", dx=40)
p.curve([(t, excited(t, 0, 1.0001)) for t in ts], INK, "2 3")
p.curve([(t, excited(t, 3, 20)) for t in ts[::3]], BLUE, "8 4")
p.curve([(t, excited(t, 8, 1.6)) for t in ts], RED)
key(150, 44, "free space", INK, "2 3")
key(150, 64, "weak: g=3γ, κ=20γ", BLUE, "8 4")
key(150, 84, "strong: g=8γ, κ=1.6γ", RED)

G, K, GA = 35.0, 8.3, 5.2


def transmission(d, g):
    """Relative to the peak of the empty cavity; d is the detuning of the probe."""
    return abs((K / 2) / (K / 2 - 1j * d + g * g / (GA / 2 - 1j * d))) ** 2


q = Plot((420, 30, 645, 236), (-60, 60), (0, 1))
q.axes((-60, -30, 0, 30, 60), (0, 0.5, 1), "probe detuning (MHz)", "transmission", dx=40)
xs = [float(i) for i in range(-60, 61)]
q.curve([(x, transmission(x, 0)) for x in xs], INK, "5 3")
q.curve([(x, transmission(x, G)) for x in xs], RED)
text(q.x(6), q.y(0.88), "empty")
text(q.x(35), q.y(0.42), "one atom", "middle", RED)
save(660, 284)
