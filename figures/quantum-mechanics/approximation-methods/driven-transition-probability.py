"""Transition 1 -> 2 of an electron in a 1 nm infinite well under V = e F (x - L/2) cos(w t).

F = 1e7 V/m, so e F |x21| = 1.801 meV; the level spacing is 1.1281 eV.
Left: first-order (resonant) probability against the detuning of the photon energy, after 50 and
100 fs. Right: probability against time on resonance and 2 meV away from it: first order (dashed)
and Runge-Kutta solution of the coupled equations for the two levels (solid).
Used by content/quantum-mechanics/approximation-methods/time-dependent-perturbation-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/approximation-methods/driven-transition-probability.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


class Axes:
    """A plot area: maps data to pixels and collects SVG elements."""

    def __init__(self, box, xlim, ylim):
        self.x0, self.y0, self.x1, self.y1 = box  # left, bottom, right, top in pixels
        self.xlim, self.ylim = xlim, ylim

    def px(self, x):
        a, b = self.xlim
        return self.x0 + (x - a) / (b - a) * (self.x1 - self.x0)

    def py(self, y):
        a, b = self.ylim
        return self.y0 + (y - a) / (b - a) * (self.y1 - self.y0)

    def line(self, xs, ys, color=INK, width=2, dash=""):
        pts = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in zip(xs, ys))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')

    def frame(self, xt, yt, xlabel, ylabel, fmt="{:g}"):
        d = f"M{self.x0} {self.y1}V{self.y0}H{self.x1}"
        d += "".join(f"M{self.px(x):.1f} {self.y0}v4" for x in xt)
        d += "".join(f"M{self.x0} {self.py(y):.1f}h-4" for y in yt)
        out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
        for x in xt:
            text(self.px(x), self.y0 + 17, f"{x:g}".replace("-", "−"), "middle")
        for y in yt:
            text(self.x0 - 7, self.py(y) + 4, fmt.format(y).replace("-", "−"), "end")
        text((self.x0 + self.x1) / 2, self.y0 + 36, xlabel, "middle")
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylabel}</text>')


def text(x, y, s, anchor="start", color=INK, size=12):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def key(x, y, s, color=INK, dash="", width=2):
    """Legend entry: a short line sample followed by its label."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y - 4}h28" stroke="{color}" stroke-width="{width}"{d}/>')
    text(x + 34, y, s)


W, H = 680, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

HBAR = 658.2120  # meV fs
V21 = -1.801265  # meV
GAP = 1128.0905  # meV


def first_order(detuning, t):
    """|V21/(2 hbar)|^2 [sin(d t/2)/(d/2)]^2, with d = (gap - photon energy)/hbar."""
    d = np.asarray(detuning, dtype=float) / HBAR
    return (V21 / (2 * HBAR)) ** 2 * (t * np.sinc(d * t / (2 * np.pi))) ** 2


def solve(photon, times, dt=0.04):
    """RK4 for i hbar dc1/dt = V12 cos(wt) e^(-i w0 t) c2 and its partner; returns |c2|^2."""
    w, w0 = photon / HBAR, GAP / HBAR

    def rhs(t, c1, c2):
        f = -1j * V21 / HBAR * np.cos(w * t) * np.exp(1j * w0 * t)
        return -f.conjugate() * c2, f * c1

    c1, c2, t, result = 1.0 + 0j, 0j, 0.0, []
    for target in times:
        while t < target - dt / 2:
            k1 = rhs(t, c1, c2)
            k2 = rhs(t + dt / 2, c1 + dt / 2 * k1[0], c2 + dt / 2 * k1[1])
            k3 = rhs(t + dt / 2, c1 + dt / 2 * k2[0], c2 + dt / 2 * k2[1])
            k4 = rhs(t + dt, c1 + dt * k3[0], c2 + dt * k3[1])
            c1 += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            c2 += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            t += dt
        result.append(abs(c2) ** 2)
    return np.array(result)


# --- Left: line shape ---
ax = Axes((66, 256, 322, 26), (-120, 120), (0, 2))
d = np.linspace(-120, 120, 161)
ax.line(d, 100 * first_order(d, 100), RED)
ax.line(d, 100 * first_order(d, 50), BLUE, 2, "6 4")
ax.frame([-100, -50, 0, 50, 100], [0, 0.5, 1, 1.5, 2],
         'photon energy − level spacing (meV)', 'probability P₁→₂ (%)')
key(76, 46, 't = 100 fs', RED)
key(76, 64, 't = 50 fs', BLUE, "6 4")

# --- Right: growth in time ---
bx = Axes((398, 256, 664, 26), (0, 1600), (0, 1.2))
ts = np.linspace(0, 1600, 65)
for det, color in ((0, RED), (2, BLUE)):
    bx.line(ts, solve(GAP - det, ts), color)
    p1 = first_order(det, ts)
    bx.line(ts[p1 <= 1.2], p1[p1 <= 1.2], color, 1.8, "6 4")
bx.line([0, 1600], [1, 1], INK, 0.8)
bx.frame([0, 500, 1000, 1500], [0, 0.5, 1], 'time t (fs)', 'probability P₁→₂')
text(bx.px(1230), bx.py(1.05), "on resonance", "middle", RED, 11)
text(bx.px(770), bx.py(0.32), "2 meV off", "middle", BLUE, 11)
key(406, 40, "numerical")
key(406, 58, "first order", dash="6 4")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
