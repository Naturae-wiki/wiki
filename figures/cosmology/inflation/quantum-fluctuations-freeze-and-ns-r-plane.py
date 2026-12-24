"""Quantum fluctuations that freeze outside the horizon, and the predictions of three potentials.

Left: mean square fluctuation per logarithmic interval of wavenumber of a massless field in de
Sitter space, P = (H/2 pi)^2 (1 + k^2 eta^2) with k|eta| = k/(aH), for three comoving
wavenumbers in the ratio 1 : e^2 : e^4, against the number of e-folds.
Right: spectral index n_s and tensor-to-scalar ratio r at first order in slow roll, for 50 and 60
e-folds before the end of inflation. Shaded: n_s = 0.965 +- 0.008 (Planck 2018, two sigma) and
r < 0.036 (BICEP/Keck 2021, 95%).
Used by content/cosmology/inflation/primordial-perturbations-from-inflation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/inflation/quantum-fluctuations-freeze-and-ns-r-plane.py
"""
from math import exp, log, sqrt
from math import log10
from pathlib import Path

W, H = 680, 330
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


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

p = Plot((66, 34, 320, 280), (-4, 8), (0.3, 3000), ylog=True)
for start, color, dash in ((0, RED, ""), (2, BLUE, "8 4"), (4, GREEN, "2 4")):
    # k/(aH) = exp(start - N): the mode leaves the Hubble radius at N = start
    pts = [(n / 5, 1 + exp(2 * (start - n / 5))) for n in range(-20, 41)]
    p.curve([q for q in pts if q[1] < 3000], color, dash)
    out.append(f'<circle cx="{p.x(start):.1f}" cy="{p.y(2):.1f}" r="4.5" fill="{color}"/>')
p.axes({n: str(n).replace("-", "−") for n in (-4, -2, 0, 2, 4, 6, 8)},
       {1: "1", 10: "10", 100: "100", 1000: "1000"}, "e-folds of expansion", "fluctuation, (H/2π)² = 1", 46)
text(66, 18, "(a) Fluctuations that freeze")
text(p.x(-1.3), p.y(5.5), "k", "end", RED)
text(p.x(-0.05), p.y(42), "7.4 k", "end", BLUE)
text(p.x(3.2), p.y(160), "55 k", "start", GREEN)
text(p.x(7.8), p.y(0.48), "frozen", "end")

q = Plot((400, 34, 664, 280), (0.94, 0.99), (0, 0.18))
out.append(f'<rect x="{q.x(0.957):.1f}" y="{q.y(0.036):.1f}" width="{q.x(0.973) - q.x(0.957):.1f}" '
           f'height="{280 - q.y(0.036):.1f}" fill="{OCHRE}" fill-opacity="0.35"/>')
out.append(f'<path d="M400 {q.y(0.036):.1f}H664M{q.x(0.957):.1f} 34V280M{q.x(0.973):.1f} 34V280" '
           f'stroke="{OCHRE}" stroke-dasharray="4 3"/>')
B = sqrt(2 / 3)


def power_law(n, efolds):
    """n_s and r for V ~ phi^n: phi^2 = 2 n N + n^2/2 in units of the reduced Planck mass."""
    phi2 = 2 * n * efolds + n * n / 2
    eps, eta = n * n / 2 / phi2, n * (n - 1) / phi2
    return 1 + 2 * eta - 6 * eps, 16 * eps


def plateau(efolds):
    """The same for V ~ (1 - exp(-B phi))^2, with u = exp(B phi)."""
    def count(u):
        return (u - log(u)) / (2 * B * B)
    end = 1 + sqrt(2) * B                       # epsilon_V = 2 B^2/(u - 1)^2 = 1
    lo, hi = end, 1000.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if count(mid) - count(end) < efolds else (lo, mid)
    eps, eta = 2 * B * B / (lo - 1) ** 2, -2 * B * B * (lo - 2) / (lo - 1) ** 2
    return 1 + 2 * eta - 6 * eps, 16 * eps


for name, model, color in (("V ∝ φ²", lambda n: power_law(2, n), RED), ("V ∝ φ", lambda n: power_law(1, n), BLUE),
                           ("plateau", plateau, GREEN)):
    (x1, y1), (x2, y2) = model(50), model(60)
    out.append(f'<path d="M{q.x(x1):.1f} {q.y(y1):.1f}L{q.x(x2):.1f} {q.y(y2):.1f}" stroke="{color}" stroke-width="3"/>')
    out.append(f'<circle cx="{q.x(x1):.1f}" cy="{q.y(y1):.1f}" r="4" fill="#fff" stroke="{color}" stroke-width="2"/>')
    out.append(f'<circle cx="{q.x(x2):.1f}" cy="{q.y(y2):.1f}" r="6" fill="{color}"/>')
    text(q.x(0.9738) if name == "plateau" else q.x(x2) + 11, q.y(y2) + (-2 if name == "plateau" else 4), name, "start", color)
q.axes({v: f"{v:g}" for v in (0.94, 0.95, 0.96, 0.97, 0.98, 0.99)}, {v: f"{v:g}" for v in (0, 0.05, 0.1, 0.15)},
       "spectral index", "tensor-to-scalar ratio", 42)
text(400, 18, "(b) Models and limits")
text(404, q.y(0.036) - 6, "excluded", "start")
text(404, q.y(0.036) + 17, "allowed", "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
