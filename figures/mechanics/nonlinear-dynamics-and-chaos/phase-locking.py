"""Two oscillators with a detuning of 0.02 Hz, described by the Adler equation.

Left: phase difference against time for three couplings K. Right: difference of the actual
frequencies against the detuning, zero on the whole locked interval.
Used by content/mechanics/nonlinear-dynamics-and-chaos/synchronization.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/phase-locking.py
"""
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


class Panel:
    """Plot area: maps data to pixels and draws the frame, ticks and labels."""

    def __init__(self, left, right, top, bottom, xlim, ylim):
        self.box = left, right, top, bottom
        self.xlim, self.ylim = xlim, ylim

    def x(self, v):
        a, b = self.xlim
        return self.box[0] + (v - a) / (b - a) * (self.box[1] - self.box[0])

    def y(self, v):
        a, b = self.ylim
        return self.box[3] - (v - a) / (b - a) * (self.box[3] - self.box[2])

    def frame(self, xticks, yticks):
        l, r, t, b = self.box
        d = "".join(f"M{self.x(v):.1f} {b}v4" for v, _ in xticks)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v, _ in yticks)
        out.append(f'<path d="M{l} {t}V{b}H{r}V{t}Z{d}" fill="none" stroke="{INK}"/>')
        for v, s in xticks:
            text(self.x(v), b + 17, s, "middle")
        for v, s in yticks:
            text(l - 7, self.y(v) + 4, s, "end")

    def line(self, pts, color, width=1.6, dash=""):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        s = " ".join(f"{self.x(a):.1f},{self.y(b):.1f}" for a, b in pts)
        out.append(f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')

    def dots(self, pts, color, size=1.5):
        """Many small dots, as one path with relative moves on a half-pixel grid."""
        grid = sorted({(round(2 * self.x(a)), round(2 * self.y(b))) for a, b in pts})
        d, px, py = "", 0, 0
        for a, b in grid:
            d += f"m{a - px} {b - py}h0"
            px, py = a, b
        out.append(f'<path transform="scale(.5)" d="{d}" fill="none" stroke="{color}" '
                   f'stroke-width="{2 * size}" stroke-linecap="round"/>')


def text(x, y, s, anchor="start", color=INK, size=None, rotate=False):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    c = f' fill="{color}"' if color != INK else ""
    f = f' font-size="{size}"' if size else ""
    p = f'transform="translate({x:.1f} {y:.1f}) rotate(-90)"' if rotate else f'x="{x:.1f}" y="{y:.1f}"'
    out.append(f'<text {p}{a}{c}{f}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def num(v):
    return f"{v:g}".replace("-", "−")


def ticks(*vals):
    return [(v, num(v)) for v in vals]


def rk4(f, u, t, dt):
    """One Runge-Kutta step for du/dt = f(t, u)."""
    k1 = f(t, u)
    k2 = f(t + dt / 2, [a + dt / 2 * b for a, b in zip(u, k1)])
    k3 = f(t + dt / 2, [a + dt / 2 * b for a, b in zip(u, k2)])
    k4 = f(t + dt, [a + dt * b for a, b in zip(u, k3)])
    return [a + dt / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(u, k1, k2, k3, k4)]


DW = 2 * pi * 0.02                       # detuning in rad/s


def phase(k, t_max=250, dt=0.05):
    """Phase difference in turns, every 2 s, from d(phi)/dt = DW - k sin(phi), phi(0) = 0."""
    phi, res = [0.0], []
    for n in range(round(t_max / dt) + 1):
        if n % 40 == 0:
            res.append((n * dt, phi[0] / (2 * pi)))
        phi = rk4(lambda t, u: [DW - k * sin(u[0])], phi, 0, dt)
    return res


p = Panel(46, 338, 36, 262, (0, 250), (0, 5))
p.frame(ticks(0, 50, 100, 150, 200, 250), ticks(0, 1, 2, 3, 4, 5))
p.line([(0, 0), (250, 5)], INK, 1.3, "2 3")
p.line(phase(0.1), BLUE, 1.9)
p.line(phase(0.2), RED, 1.9, "8 4")
text(46, 26, "phase difference, in turns")
text(118, 112, "uncoupled", "middle")
text(332, 200, f'{it("K")} = 0.1 s⁻¹: slips', "end", BLUE)
text(332, 246, f'{it("K")} = 0.2 s⁻¹: locked', "end", RED)
text(192, 298, "time (s)", "middle")

q = Panel(414, 648, 36, 262, (-2.5, 2.5), (-2.5, 2.5))
a, b = q.x(-1), q.x(1)
out.append(f'<rect x="{a:.1f}" y="36" width="{b - a:.1f}" height="226" fill="#efe2cd"/>')
q.frame(ticks(-2, -1, 0, 1, 2), ticks(-2, -1, 0, 1, 2))
q.line([(-2.5, -2.5), (2.5, 2.5)], INK, 1.3, "2 3")
edge = [(1 + 1.5 * (k / 24) ** 2) for k in range(25)]
right = [(d, sqrt(d * d - 1)) for d in edge]
q.line([(-d, -w) for d, w in reversed(right)] + right, BLUE, 2.2)
for k, color in ((0.2, RED), (0.1, BLUE)):
    d = DW / k
    out.append(f'<circle cx="{q.x(d):.1f}" cy="{q.y(sqrt(max(d * d - 1, 0))):.1f}" r="4.5" fill="{color}"/>')
text(q.x(0), 54, "locked", "middle", OCHRE)
text(q.x(0.63), q.y(0) + 20, f'{it("K")} = 0.2', "middle", RED)
text(q.x(1.26) + 8, q.y(0.76) + 9, f'{it("K")} = 0.1', "start", BLUE)
text(414, 26, f'actual frequency difference / {it("K")}')
text(531, 298, f'detuning Δ{it("ω")} / {it("K")}', "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
