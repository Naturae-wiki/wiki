"""Poincare map of the flow r' = mu r (1 - r^2), theta' = 1 with mu = 0.1.

Left: a trajectory started at r = 0.25 spirals out to the limit cycle r = 1; the section is the
half-line theta = 0 and the numbered dots are the successive crossings. Right: the exact map
P(r) = [1 + (r^-2 - 1) exp(-4 pi mu)]^(-1/2) with the staircase through the same points.

Used by content/mechanics/nonlinear-dynamics-and-chaos/poincare-sections.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/poincare-map-limit-cycle.py
"""
from math import cos, exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # figures/naturae.py
W, H = 660, 330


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


MU, R0 = 0.1, 0.25


def radius(r0, t):
    """Exact solution of r' = mu r (1 - r^2)."""
    return 1 / sqrt(1 + (r0 ** -2 - 1) * exp(-2 * MU * t))


HALO = ' stroke="#fff" stroke-width="4" paint-order="stroke"'
hits = [radius(R0, 2 * pi * k) for k in range(6)]
out = []
left = Panel((40, 40, 290, 290), (-1.25, 1.25), (-1.25, 1.25))
orbit = [(radius(R0, t) * cos(t), radius(R0, t) * sin(t)) for t in (2 * pi * i / 40 for i in range(40 * 3 + 1))]
out.append(left.line([(cos(pi * i / 36), sin(pi * i / 36)) for i in range(73)], GREEN, 2.2, "7 4"))
out.append(left.line(orbit, BLUE, 1.6))
out.append(left.line([(0, 0), (1.32, 0)], INK, 2))
out.append(f'<circle cx="{left.x(0)}" cy="{left.y(0)}" r="3.5" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
out.append(text(left.x(1.32) + 6, left.y(0) + 4, "Σ"))
for k, r in enumerate(hits[:4]):
    out.append(f'<circle cx="{left.x(r):.1f}" cy="{left.y(0)}" r="4" fill="{RED}"/>')
    out.append(text(left.x(r) - 8, left.y(0) - 7, str(k), "middle", RED, HALO))
out.append(text(165, 20, "flow in the plane", "middle"))
out.append(text(165, 311, "limit cycle dashed, section Σ along the axis", "middle"))

right = Panel((390, 40, 640, 272), (0, 1.25), (0, 1.25))
ticks = [(v / 4, f"{v / 4:g}") for v in range(0, 6)]
out.append(right.frame(ticks, ticks))
out.append(right.line([(0, 0), (1.25, 1.25)], INK, 1, "2 3"))
out.append(right.line([(0, 0)] + [(i / 40, radius(i / 40, 2 * pi)) for i in range(1, 51)], BLUE, 2.2))
stairs = [(hits[0], 0)]
for a, b in zip(hits, hits[1:]):
    stairs += [(a, b), (b, b)]
out.append(right.line(stairs, RED, 1.3))
for k, (a, b) in enumerate(zip(hits[:3], hits[1:])):
    out.append(f'<circle cx="{right.x(a):.1f}" cy="{right.y(b):.1f}" r="3.5" fill="{RED}"/>')
    out.append(text(right.x(a) - 6, right.y(b) - 7, f"{k}→{k + 1}", "end", RED))
out.append(f'<circle cx="{right.x(1):.1f}" cy="{right.y(1):.1f}" r="5" fill="none" stroke="{GREEN}" stroke-width="2"/>')
out.append(text(right.x(1) + 2, right.y(1) + 24, "fixed point", "start", GREEN))
out.append(text(right.x(0.62), right.y(0.5), "next = this", "start"))
out.append(text(515, 20, "map on the section", "middle"))
out.append(text(515, 311, f"radius at this crossing, {it('r')}", "middle"))
out.append(vtext(344, 156, f"radius at the next crossing, {it('P')}({it('r')})"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
