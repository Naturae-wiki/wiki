"""Double-well Duffing oscillator x'' + 0.3 x' - x + x^3 = F cos(1.2 t).

Left: displacement against time for a weak drive (one well, regular) and a strong one (chaos).
Right: the chaotic motion seen once per drive period, a stroboscopic Poincare section.
Used by content/mechanics/nonlinear-dynamics-and-chaos/duffing-oscillator.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/duffing-double-well.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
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


GAMMA, OMEGA = 0.3, 1.2
T = 2 * pi / OMEGA
START = 104                              # first drive period shown on the left
N = 60                                   # integration steps per drive period


def run(force, periods):
    """State at every step, starting at rest in the right-hand well."""
    u, states = [1.0, 0.0], []
    for _ in range(periods):
        for i in range(N):
            states.append(u)
            u = rk4(lambda t, s: [s[1], -GAMMA * s[1] + s[0] - s[0] ** 3 + force * cos(OMEGA * t)],
                    u, i * T / N, T / N)
    return states


weak, strong = run(0.2, 130), run(0.5, 870)
for top, states, color, title in ((36, weak, GREEN, f'{it("F")} = 0.2: stays in one well'),
                                  (182, strong, BLUE, f'{it("F")} = 0.5: hops irregularly')):
    p = Panel(46, 344, top, top + 104, (0, 25), (-1.9, 1.9))
    for well in (-1, 1):
        p.line([(0, well), (25, well)], OCHRE, 1, "2 3")
    p.line([(k / 12, states[START * N + 5 * k][0]) for k in range(25 * 12 + 1)], color, 1.4)
    p.frame(ticks(0, 5, 10, 15, 20, 25), ticks(-1, 0, 1))
    text(46, top - 8, title, color=color)
    text(14, top + 56, f'{it("x")}', "middle", rotate=True)
text(195, 322, "time, in drive periods", "middle")

s = Panel(412, 648, 36, 286, (-1.7, 1.7), (-0.9, 1.3))
s.frame(ticks(-1, 0, 1), ticks(-0.5, 0, 0.5, 1))
s.dots([strong[k * N] for k in range(50, 870)], BLUE, 1.6)
c = weak[100 * N]
out.append(f'<path d="M{s.x(c[0]):.1f} {s.y(c[1]) - 6:.1f}l6 6l-6 6l-6-6z" fill="{GREEN}" stroke="#fff"/>')
text(412, 28, "one point per drive period")
text(530, 322, f'position {it("x")}', "middle")
text(372, 161, f'velocity {it("ẋ")}', "middle", rotate=True)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
