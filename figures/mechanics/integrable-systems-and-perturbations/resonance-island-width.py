"""A single resonance is a pendulum; two resonances side by side.

Left: level curves of H = I^2/2 - V cos(phi) with V = 0.01, whose separatrix is an island of full
width 4 sqrt(V) = 0.4. Right: a particle in two waves, H = p^2/2 - V cos(x) - V cos(x - t), same V,
recorded once per period 2 pi, with the two pendulum separatrices drawn on top (dashed).

Used by content/mechanics/integrable-systems-and-perturbations/resonances-in-hamiltonian-systems.md. Hand-built SVG, no matplotlib.
Run: python figures/mechanics/integrable-systems-and-perturbations/resonance-island-width.py
"""
from math import acos, cos, pi, sin, sqrt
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


V = 0.01


def level(h, sign, n=48):
    """The branch I(phi) of the level curve H = h."""
    top = pi if h >= V else acos(-h / V)
    pts = []
    for i in range(n + 1):
        phi = -top * cos(pi * i / n)
        pts.append((phi, sign * sqrt(max(0.0, 2 * (h + V * cos(phi))))))
    return pts


def section(x, p, turns, steps=60):
    """States (x, p) at t = 0, 2 pi, 4 pi, ... by a leapfrog integrator."""
    dt, pts = 2 * pi / steps, []
    for _ in range(turns):
        pts.append(((x + pi) % (2 * pi) - pi, p))
        for i in range(steps):
            x += p * dt / 2
            p -= V * (sin(x) + sin(x - (i + 0.5) * dt)) * dt
            x += p * dt / 2
    return pts


out = []
ticks = [(-pi, "−π"), (0, "0"), (pi, "π")]
left = Panel((62, 36, 300, 272), (-pi, pi), (-0.35, 0.35))
out.append(left.frame(ticks, [(v / 10, f"{v / 10:.1f}".replace("-", "−")) for v in range(-3, 4)]))
for h in (-0.0075, -0.002, 0.005):
    out.append(left.line(level(h, 1) + level(h, -1)[::-1], BLUE, 1.4))
for h in (0.02, 0.035):
    out += [left.line(level(h, s, 24), GREEN, 1.4, "2 3") for s in (1, -1)]
out += [left.line(level(V, s), RED, 2.2, "7 4") for s in (1, -1)]
cx, a, b = left.x(0), left.y(0.2), left.y(-0.2)
out.append(f'<path d="M{cx} {a + 2:.1f}V{b - 2:.1f}M{cx - 4} {a + 9:.1f}l4 -7l4 7M{cx - 4} {b - 9:.1f}l4 7l4 -7" '
           f'fill="none" stroke="{INK}" stroke-width="1.3"/>')
out.append(f'<rect x="{cx + 5}" y="{left.y(0) - 10:.1f}" width="50" height="19" fill="#fff" fill-opacity=".85"/>')
out.append(text(cx + 8, left.y(0) + 4, "4√(<tspan font-style='italic'>V</tspan>/<tspan font-style='italic'>G</tspan>)"))
out.append(text(181, 20, "pendulum model", "middle"))
out.append(text(181, 311, f"slow angle {it('φ')}", "middle"))
out.append(vtext(18, 154, f"action deviation {it('I')}"))

right = Panel((400, 36, 640, 272), (-pi, pi), (-0.4, 1.4))
out.append(right.frame(ticks, [(v / 2, f"{v / 2:.1f}") for v in range(0, 3)]))
regular = []
for x, p in [(0, 0.06), (0, 0.13), (0, 1.06), (0, 1.13), (0, 0.26), (0, 0.33), (0, 0.4), (0, 0.6), (0, 0.67),
             (0, 0.74), (0, -0.27), (0, 1.27), (pi, 0.5), (pi, 0.52), (0, 0.46), (0, 0.54)]:
    regular += section(x, p, 52)
out.append(right.dots(regular, BLUE, 1.4))
for centre in (0, 1):
    out += [right.line([(f, centre + i) for f, i in level(V, s, 24)], RED, 1.6, "7 4") for s in (1, -1)]
out.append(text(520, 20, "two waves, once per period", "middle"))
out.append(text(520, 311, f"position {it('x')}", "middle"))
out.append(vtext(362, 154, f"momentum {it('p')}"))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
