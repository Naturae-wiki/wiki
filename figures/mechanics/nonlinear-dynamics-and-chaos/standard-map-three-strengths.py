"""Orbits of the standard map p' = p + K sin(theta), theta' = theta + p' for K = 0.5, 0.97 and 2.

Regular orbits in blue, the two golden-mean invariant curves as green lines, one chaotic orbit started next to the hyperbolic point (0, 0) in red
(larger dots). The momentum is drawn between -pi and pi, theta between 0 and 2 pi.

Used by content/mechanics/nonlinear-dynamics-and-chaos/standard-map.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/standard-map-three-strengths.py
"""
from math import pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # figures/naturae.py
W, H = 660, 300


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

    def dots(self, pts, color=INK, size=1.5):
        """Many points as one path of zero-length closed strokes, on a half-pixel grid."""
        grid = sorted({(round(2 * self.y(b)) // 8, round(2 * self.x(a)), round(2 * self.y(b)))
                       for a, b in pts})
        d, last = "", (0, 0)
        for _, a, b in grid:
            dx, dy = a - last[0], b - last[1]
            d += f"m{dx}{'' if dy < 0 else ' '}{dy}z"
            last = (a, b)
        return (f'<path transform="scale(.5)" d="{d}" fill="none" stroke="{color}" '
                f'stroke-width="{2 * size}" stroke-linecap="round"/>')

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


def orbit(theta, p, k, n):
    pts = []
    for _ in range(n):
        p += k * sin(theta)
        theta = (theta + p) % (2 * pi)
        pts.append((theta, (p + pi) % (2 * pi) - pi))
    return pts


def golden(k, n=20000):
    """Orbit on the invariant curve whose mean advance is 2 pi (1 - 0.618...), found by bisection."""
    target, lo, hi = pi * (3 - sqrt(5)), 1.8, 2.9
    for _ in range(40):
        theta, p, mid = pi, (lo + hi) / 2, (lo + hi) / 2
        for _ in range(n):
            p += k * sin(theta)
            theta += p
        lo, hi = (mid, hi) if theta - pi < n * target else (lo, mid)
    return sorted(orbit(pi, (lo + hi) / 2, k, 60))


# K, regular starting points, points per regular orbit, points of the chaotic orbit
CASES = [
    (0.5, [(pi, v) for v in (0.4, 0.8, 1.2, 1.9, -1.9)] + [(0, 3.0), (0, 2.6), (0, -2.6)], 36, 40),
    (0.97, [(pi, v) for v in (0.5, 1.0, 1.45)] + [(pi / 2, pi), (0.35, pi)], 40, 360),
    (2.0, [(pi, v) for v in (0.4, 0.8, 1.1)], 40, 500),
]
out = []
for i, (k, starts, n, m) in enumerate(CASES):
    left = 40 + 212 * i
    box = Panel((left, 34, left + 188, 246), (0, 2 * pi), (-pi, pi))
    out.append(box.frame([(0, "0"), (pi, "π"), (2 * pi, "2π")],
                         [(-pi, "−π"), (0, "0"), (pi, "π")] if i == 0 else []))
    out.append(box.dots([pt for t, p in starts for pt in orbit(t, p, k, n)], BLUE, 1.2))
    out.append(box.dots(orbit(0.001, 0.001, k, m + 25)[25:] if i else orbit(0.001, 0.001, k, m), RED, 1.5))
    if k < 0.9716:
        curve = golden(k)
        out.append(box.line(curve, GREEN, 2))
        out.append(box.line([(2 * pi - t, -p) for t, p in curve], GREEN, 2))
    out.append(text(left + 94, 20, f"{it('K')} = {k:g}", "middle"))
    out.append(text(left + 94, 285, f"angle {it('θ')}", "middle"))
out.append(vtext(12, 140, f"momentum {it('p')}"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
