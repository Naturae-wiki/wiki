"""Parametric driving of an oscillator, x'' + w0^2 (1 + h cos(W t)) x = 0 with h = 0.2.

Left: the stiffness, and the displacement for modulation at 2 w0 (growth) and at 1.8 w0 (bounded).
Right: the threshold of modulation depth against modulation frequency, without damping and for Q = 10.
Used by content/mechanics/oscillations/parametric-resonance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/parametric-growth.py
"""
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 360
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


DEPTH = 0.2                              # modulation depth h; time in natural periods, w0 = 1


def motion(w_mod, periods=10, per=80):
    """Displacement at every 1/20 of a natural period, released from rest at x = 1."""
    u, res, dt = [1.0, 0.0], [], 2 * pi / per
    for n in range(periods * per + 1):
        if n % 4 == 0:
            res.append((n / per, u[0]))
        u = rk4(lambda t, s: [s[1], -(1 + DEPTH * cos(w_mod * t)) * s[0]], u, n * dt, dt)
    return res


def label(panel, s, color=INK):
    text(panel.box[0], panel.box[2] - 6, s, color=color)


k = Panel(46, 356, 30, 78, (0, 10), (0.7, 1.3))
k.frame([(v, "") for v in range(0, 11, 2)], ticks(0.8, 1.2))
k.line([(n / 20, 1 + DEPTH * cos(2 * pi * n / 10)) for n in range(201)], OCHRE, 1.4)
label(k, f'stiffness, modulated at 2{it("ω")}₀ (relative to its mean)')
g = Panel(46, 356, 104, 216, (0, 10), (-18, 18))
g.frame([(v, "") for v in range(0, 11, 2)], ticks(-10, 0, 10))
for sign in (1, -1):
    g.line([(n / 4, sign * exp(DEPTH / 4 * 2 * pi * n / 4) / sqrt(2)) for n in range(41)], INK, 1, "3 3")
g.line(motion(2.0), RED, 1.6)
label(g, f'{it("x")}, modulated at 2{it("ω")}₀: grows', RED)
b = Panel(46, 356, 242, 310, (0, 10), (-2, 2))
b.frame(ticks(0, 2, 4, 6, 8, 10), ticks(-1, 0, 1))
b.line(motion(1.8), BLUE, 1.6)
label(b, f'{it("x")}, modulated at 1.8{it("ω")}₀: stays bounded', BLUE)
text(201, 346, "time, in natural periods", "middle")

p = Panel(424, 648, 30, 310, (1.6, 2.4), (0, 0.6))


def threshold(w, q):
    """Smallest h that gives growth at modulation frequency w (units of w0) and quality factor q."""
    return 2 * sqrt((w - 2) ** 2 + 1 / q ** 2)


damped = [(w, threshold(w, 10)) for w in (1.71716 + 0.56568 * n / 40 for n in range(41))]
d = "M" + "L".join(f"{p.x(w):.1f} {p.y(h):.1f}" for w, h in damped) + "Z"
out.append(f'<path d="{d}" fill="#ecd9d5"/>')
p.frame(ticks(1.6, 1.8, 2, 2.2, 2.4), ticks(0, 0.2, 0.4, 0.6))
p.line([(1.7, 0.6), (2, 0), (2.3, 0.6)], INK, 1.3, "5 4")
p.line(damped, RED, 2)
text(p.x(2), p.y(0.44), "grows even", "middle", RED)
text(p.x(2), p.y(0.44) + 16, f'with {it("Q")} = 10', "middle", RED)
for w, color, kind in ((2.0, RED, 0), (1.8, BLUE, 1)):
    x, y = p.x(w), p.y(DEPTH)
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>' if kind == 0 else
               f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{color}"/>')
text(p.x(1.62), p.y(0.06), "bounded")
text(p.x(2.38), p.y(0.06), "bounded", "end")
text(424, 22, f'modulation depth {it("h")} at threshold')
text(536, 346, f'modulation frequency {it("Ω")} / {it("ω")}₀', "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
