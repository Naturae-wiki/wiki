"""Mandelstam variables: the three exchange channels and the physical regions for equal masses.

Left: one-particle exchange in the s, t and u channels of 1 + 2 -> 3 + 4. Right: the Mandelstam
plane in units of m^2. The height is s and the horizontal coordinate is (t - u) / sqrt(3), so that
s, t and u are the signed distances from three lines and s + t + u = 4 m^2 holds everywhere.
Used by content/particle-physics/overview/mandelstam-variables.md.
Run: python figures/particle-physics/overview/mandelstam-channels-and-plane.py
"""

from math import log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


class Axes:
    """Linear or logarithmic plot frame mapping data to pixels."""

    def __init__(self, box, xlim, ylim, logx=False, logy=False):
        self.x0, self.y0, self.x1, self.y1 = box  # left, top, right, bottom
        self.fx = log10 if logx else float
        self.fy = log10 if logy else float
        self.xlim, self.ylim = [self.fx(v) for v in xlim], [self.fy(v) for v in ylim]

    def x(self, v):
        a, b = self.xlim
        return self.x0 + (self.fx(v) - a) / (b - a) * (self.x1 - self.x0)

    def y(self, v):
        a, b = self.ylim
        return self.y1 - (self.fy(v) - a) / (b - a) * (self.y1 - self.y0)

    def curve(self, f, xs, color, dash="", width=2):
        """Curve y = f(x), keeping the points inside the frame."""
        pts = [(self.x(v), self.y(f(v))) for v in xs]
        return line([p for p in pts if self.y0 - 1 <= p[1] <= self.y1 + 1], color, dash, width)

    def frame(self, xticks, yticks, xlabel, ylabel):
        """Axes with (value, label) ticks."""
        out = [line([(self.x0, self.y0), (self.x0, self.y1), (self.x1, self.y1)], width=1)]
        for v, s in xticks:
            out.append(line([(self.x(v), self.y1), (self.x(v), self.y1 + 4)], width=1))
            out.append(text(self.x(v), self.y1 + 17, s, "middle"))
        for v, s in yticks:
            out.append(line([(self.x0 - 4, self.y(v)), (self.x0, self.y(v))], width=1))
            out.append(text(self.x0 - 7, self.y(v) + 4, s, "end"))
        out.append(text((self.x0 + self.x1) / 2, self.y1 + 36, xlabel, "middle"))
        out.append(f'<text transform="translate({self.x0 - 42} {(self.y0 + self.y1) / 2:.0f}) '
                   f'rotate(-90)" text-anchor="middle">{ylabel}</text>')
        return "\n".join(out)


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


out = []

# --- Left: the three exchange diagrams ---
def wavy(a, b):
    """Exchanged particle: a wavy line from a to b."""
    n = 40
    (xa, ya), (xb, yb) = a, b
    d = sqrt((xb - xa) ** 2 + (yb - ya) ** 2)
    ux, uy = (xb - xa) / d, (yb - ya) / d
    return line([(xa + ux * d * k / n - uy * 3.5 * sin(8 * pi * k / n),
                  ya + uy * d * k / n + ux * 3.5 * sin(8 * pi * k / n)) for k in range(n + 1)], INK)


CHANNELS = [("s", RED, "", (75, 125)), ("t", BLUE, "8 4", (100, 100)), ("u", GREEN, "2 3", (100, 100))]
for row, (name, color, dash, (xa, xb)) in enumerate(CHANNELS):
    yc = 62 + 108 * row
    if name == "s":
        a, b = (xa, yc), (xb, yc)
        ends = {1: a, 2: a, 3: b, 4: b}
    else:
        a, b = (xa, yc - 18), (xb, yc + 18)
        ends = {1: a, 2: b, 3: a, 4: b} if name == "t" else {1: a, 2: b, 3: b, 4: a}
    corner = {1: (38, yc - 32), 2: (38, yc + 32), 3: (162, yc - 32), 4: (162, yc + 32)}
    for k, p in corner.items():
        out.append(line([p, ends[k]], color, dash))
        out.append(text(p[0] + (-7 if k < 3 else 7), p[1] + 4, str(k), "end" if k < 3 else "start"))
    out.append(wavy(a, b))
    out.append(text(192, yc - 4, f'{name} channel', color=color))
    who = {"s": "₁ + ₂", "t": "₁ − ₃", "u": "₁ − ₄"}[name].split()
    out.append(text(192, yc + 13, f'p{who[0]} {who[1]} p{who[2]}'))

# --- Right: the Mandelstam plane, equal masses ---
R = Axes((300, 30, 650, 330), (-9.8, 9.8), (-5.8, 11))
r3 = sqrt(3)


def pt(s, t):
    """Pixel position of the point with the given s and t (u follows from the sum)."""
    return R.x((2 * t + s - 4) / r3), R.y(s)


def region(corners, color, dash):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in corners)
    return (f'<polygon points="{p}" fill="{color}" fill-opacity="0.18" stroke="{color}" '
            f'stroke-width="2" stroke-dasharray="{dash}"/>')


out.append(region([pt(4, 0), pt(10, 0), pt(10, -6)], RED, "none"))
out.append(region([pt(0, 4), pt(0, 10), pt(-5, 11.5), pt(-5, 9)], BLUE, "8 4"))
out.append(region([pt(0, 0), pt(0, -6), pt(-5, -2.5), pt(-5, 0)], GREEN, "2 3"))
for (a, b) in ((pt(0, -6.4), pt(0, 10.4)), (pt(-5.4, 0), pt(10.7, 0)), (pt(-5.4, 9.4), pt(10.7, -6.7))):
    out.append(line([a, b], INK, width=1))
out.append(text(*pt(8.2, -2.1), "s channel", "middle", RED))
x, y = pt(-2.6, 8.3)
out.append(text(x, y, "t channel", "middle", BLUE))
x, y = pt(-2.6, -1.7)
out.append(text(x, y, "u channel", "middle", GREEN))
x, y = pt(0, -6.4)
out.append(text(x + 2, y - 6, "s = 0"))
x, y = pt(10.7, 0)
out.append(text(x + 6, y + 6, "t = 0"))
x, y = pt(10.7, -6.7)
out.append(text(x - 6, y + 6, "u = 0", "end"))
x, y = pt(4, 0)
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>')
out.append(text(x + 14, y + 4, "threshold, s = 4m²"))
out.append(text(475, 346, "height above the line s = 0 is s", "middle", size=11))
save(out, 660, 355)
