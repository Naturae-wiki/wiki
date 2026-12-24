"""Stable and unstable manifolds of the hyperbolic point of the standard map.

Both panels follow the unstable manifold leaving (0, 0) upwards and the stable manifold entering
(2 pi, 0) from above; these two points are the same state. For K = 0.2 the curves cannot be told
apart; for K = 1.3 they cross at homoclinic points and the lobes stretch near the hyperbolic point.

Used by content/mechanics/nonlinear-dynamics-and-chaos/hamiltonian-chaos.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/homoclinic-tangle.py
"""
from math import cos, floor, hypot, pi, sin, sqrt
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


def unstable(k, steps, start=0.002, density=1.6, scale=30):
    """Unstable manifold on the lifted plane: iterate a short segment, refining it where it stretches."""
    lam = (2 + k + sqrt(k * k + 4 * k)) / 2
    slope = (lam - 1) / lam             # p / theta along the unstable eigenvector

    def image(s):
        """Point at parameter s in [0, steps]: a start on the segment, mapped int(s) times."""
        t = start * lam ** (s - floor(s))
        p = slope * t
        for _ in range(floor(s)):
            p += k * sin(t)
            t += p
        return t, p

    pts, s, ds = [image(0)], 0.0, 0.1
    while s < steps:
        q = image(s + ds)
        dt, dp = q[0] - pts[-1][0], q[1] - pts[-1][1]
        dm = dp + k * (sin(q[0]) - sin(pts[-1][0]))     # the same step on the mirrored curve
        gap = max(hypot(dt, dp), hypot(dt, dm)) * scale
        if gap > density * 2.4 and ds > 1e-6:
            ds /= 2
            continue
        pts.append(q)
        s += ds
        if gap < density:
            ds = min(ds * 1.6, 0.1)
    return pts


def mirror(k, pts):
    """The stable manifold, by the time-reversal symmetry (theta, p) -> (2 pi - theta, p + K sin theta)."""
    return [(2 * pi - t, p + k * sin(t)) for t, p in pts]


out = []
ticks = [(0, "0"), (pi, "π"), (2 * pi, "2π")]
for i, (k, steps, ymax) in enumerate(((0.2, 21, 1.2), (1.3, 9.6, 3.3))):
    left = 56 + 330 * i
    box = Panel((left, 36, left + 262, 272), (-0.1, 2 * pi + 0.1), ((-1.1, -0.4)[i == 0], ymax))
    out.append(box.frame(ticks, [(v, f"{v:g}") for v in ((0, 0.5, 1) if i == 0 else (0, 1, 2, 3))]))
    u = unstable(k, steps)
    clip = f'<clipPath id="c{i}"><path d="M{left} 36h262v236h-262z"/></clipPath>'
    out.append(clip + f'<g clip-path="url(#c{i})">')
    out.append(box.line(u, RED, 1.6))
    out.append(box.line(mirror(k, u), BLUE, 1.6, "5 2.5"))
    out.append("</g>")
    for t in (0, 2 * pi):
        out.append(f'<circle cx="{box.x(t):.1f}" cy="{box.y(0):.1f}" r="4.5" fill="{INK}"/>')
        out.append(text(box.x(t), box.y(0) + 32, it("X"), "middle"))
    if i:
        # The manifolds are mirror images in theta = pi, so they cross there; iterate that point.
        a, b = next((a, b) for a, b in zip(u, u[1:]) if a[0] < pi <= b[0])
        t, p = pi, a[1] + (b[1] - a[1]) * (pi - a[0]) / (b[0] - a[0])
        points = [(t, p)]
        for _ in range(3):
            p += k * sin(t)
            t += p
            points += [(t, p), (2 * pi - t, p + k * sin(t))]
        for a, b in points:
            out.append(f'<circle cx="{box.x(a):.1f}" cy="{box.y(b):.1f}" r="3.6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        out.append(text(box.x(pi) + 8, box.y(points[0][1]) + 14, it("h")))
    out.append(text(left + 131, 20, f"{it('K')} = {k:g}", "middle"))
    out.append(text(left + 131, 311, f"angle {it('θ')}", "middle"))
    out.append(vtext(left - 38, 154, f"momentum {it('p')}"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
