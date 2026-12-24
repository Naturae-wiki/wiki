"""Quartic oscillator H = p^2/2 + q^2/2 + beta q^4/4 (unit mass and frequency, beta = 0.1).

Left: along one exact orbit (amplitude 2) the old action J wiggles with the angle, while the
first-order new action J' is almost constant. Right: exact frequency against the exact action,
with the first- and second-order results of canonical perturbation theory.

Used by content/mechanics/integrable-systems-and-perturbations/canonical-perturbation-theory.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/integrable-systems-and-perturbations/quartic-oscillator-new-action.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # figures/naturae.py
W, H = 660, 310


class Panel:
    """Maps data coordinates to pixels in the box (left, top, right, bottom)."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def x(self, v):
        l, _, r, _ = self.box
        return l + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (r - l)

    def y(self, v):
        _, t, _, b = self.box
        return b - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (b - t)

    def line(self, pts, color=INK, width=1.5, dash=""):
        """Polyline through data points, rounded to 0.1 px."""
        d = "M" + "L".join(f"{self.x(a):.1f} {self.y(b):.1f}" for a, b in pts)
        d = d.replace(".0 ", " ").replace(".0L", "L")
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'

    def frame(self, xticks, yticks):
        """Axes on the left and bottom, with (value, label) ticks."""
        l, t, r, b = self.box
        d = f"M{l} {t}V{b}H{r}"
        d += "".join(f"M{self.x(v):.1f} {b}v4" for v, _ in xticks)
        d += "".join(f"M{l} {self.y(v):.1f}h-4" for v, _ in yticks)
        out = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
        out += [text(self.x(v), b + 17, s, "middle") for v, s in xticks]
        out += [text(l - 7, self.y(v) + 4, s, "end") for v, s in yticks]
        return "\n".join(out)


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


BETA, AMP = 0.1, 2.0


def exact(a, n=400):
    """Exact action and frequency at amplitude a, from integrals over q = a sin u."""
    period = area = 0.0
    for i in range(n):
        u = 2 * pi * (i + 0.5) / n
        g = sqrt(1 + BETA * a * a * (1 + sin(u) ** 2) / 2)
        period += 1 / g
        area += (a * cos(u)) ** 2 * g
    return area / n, n / period


def old_action(theta):
    """J on the exact orbit at angle theta: J + beta J^2 sin^4(theta) = E."""
    energy, c = AMP ** 2 / 2 + BETA * AMP ** 4 / 4, BETA * sin(theta) ** 4
    return 2 * energy / (1 + sqrt(1 + 4 * c * energy))


def new_action(theta):
    """J' that solves J = J' + beta J'^2 (3/8 - sin^4 theta)."""
    c = BETA * (3 / 8 - sin(theta) ** 4)
    return 2 * old_action(theta) / (1 + sqrt(1 + 4 * c * old_action(theta)))


out = []
left = Panel((62, 36, 310, 258), (0, 2 * pi), (1.9, 2.5))
out.append(left.frame([(0, "0"), (pi / 2, "π/2"), (pi, "π"), (1.5 * pi, "3π/2"), (2 * pi, "2π")],
                      [(v / 10, f"{v / 10:.1f}") for v in range(19, 26)]))
grid = [2 * pi * i / 72 for i in range(73)]
out.append(left.line([(0, exact(AMP)[0]), (2 * pi, exact(AMP)[0])], INK, 1, "2 3"))
out.append(left.line([(t, old_action(t)) for t in grid], RED, 2, "7 4"))
out.append(left.line([(t, new_action(t)) for t in grid], BLUE, 2.2))
out.append(text(left.x(pi), left.y(2.43), f"old action {it('J')}", "middle", RED))
out.append(text(left.x(pi), left.y(2.12), f"new action {it('J')}′", "middle", BLUE))
out.append(text(186, 20, "one orbit, amplitude 2", "middle"))
out.append(text(186, 297, f"angle {it('θ')}", "middle"))
out.append(vtext(18, 147, "action"))

right = Panel((400, 36, 640, 258), (0, 4), (1.0, 1.3))
out.append(right.frame([(v, str(v)) for v in range(5)],
                       [(1 + v / 20, f"{1 + v / 20:.2f}") for v in range(7)]))
out.append(right.line([(j / 8, 1 + 0.75 * BETA * j / 8) for j in range(0, 33, 32)], RED, 2, "7 4"))
out.append(right.line([(j / 10, 1 + 0.75 * BETA * j / 10 - 51 / 64 * (BETA * j / 10) ** 2)
                       for j in range(41)], GREEN, 2, "2 3"))
out.append(right.line([(0, 1)] + [exact(k / 10) for k in range(1, 27) if exact(k / 10)[0] < 4], BLUE, 2.2))
out.append(text(right.x(2.3), right.y(1.225), "first order", "end", RED))
out.append(text(right.x(3.72), right.y(1.198), "exact", "start", BLUE))
out.append(text(right.x(2.75), right.y(1.125), "second order", "start", GREEN))
out.append(text(520, 20, "frequency of the motion", "middle"))
out.append(text(520, 297, f"exact action {it('J')}", "middle"))
out.append(vtext(352, 147, f"angular frequency {it('ω')}"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
