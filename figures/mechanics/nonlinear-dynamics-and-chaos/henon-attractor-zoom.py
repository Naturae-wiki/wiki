"""The Henon attractor, a = 1.4 and b = 0.3, and two magnifications around its unstable fixed point.

Used by content/mechanics/nonlinear-dynamics-and-chaos/strange-attractors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/henon-attractor-zoom.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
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


A, B = 1.4, 0.3
XF = (-(1 - B) + sqrt((1 - B) ** 2 + 4 * A)) / (2 * A)   # fixed point on the attractor
YF = B * XF

# Windows: the whole set, then two boxes centred on the fixed point (half-widths in x and y).
WINDOWS = [((-1.5, 1.5), (-0.45, 0.45), 900),
           ((XF - 0.1, XF + 0.1), (YF - 0.03, YF + 0.03), 480),
           ((XF - 0.01, XF + 0.01), (YF - 0.003, YF + 0.003), 480)]
panels = [Panel(l, l + 190, 36, 236, xl, yl) for l, (xl, yl, _) in zip((36, 247, 458), WINDOWS)]
points = [[], [], []]
x, y = 0.1, 0.1
for n in range(600000):
    x, y = 1 - A * x * x + y, B * x
    if n < 100:
        continue
    for pts, (xl, yl, most) in zip(points, WINDOWS):
        if len(pts) < most and xl[0] < x < xl[1] and yl[0] < y < yl[1]:
            pts.append((x, y))

for k, (p, pts) in enumerate(zip(panels, points)):
    if k == 0:
        p.frame(ticks(-1, 0, 1), ticks(-0.3, 0, 0.3))
    else:
        p.frame([], [])
    p.dots(pts, BLUE, 1.3)
    if k < 2:                            # outline of the next window, and lines leading to it
        (xa, xb), (ya, yb), _ = WINDOWS[k + 1]
        r = p.x(xb), p.y(yb), p.y(ya)
        out.append(f'<path d="M{p.x(xa):.1f} {r[1]:.1f}H{r[0]:.1f}V{r[2]:.1f}H{p.x(xa):.1f}Z" fill="none" stroke="{RED}" stroke-width="1.5"/>')
        q = panels[k + 1].box
        out.append(f'<path d="M{r[0]:.1f} {r[1]:.1f}L{q[0]} {q[2]}M{r[0]:.1f} {r[2]:.1f}L{q[0]} {q[3]}" stroke="{RED}" stroke-width=".8" stroke-dasharray="3 3"/>')
    q = p.x(XF), p.y(YF)
    if k:
        out.append(f'<path d="M{q[0]:.1f} {q[1] - 6:.1f}l6 6l-6 6l-6-6z" fill="{OCHRE}" stroke="#fff"/>')
for p, s in zip(panels, ("whole attractor", "box magnified 15 times", "and 10 times more")):
    text((p.box[0] + p.box[1]) / 2, 26, s, "middle")
text(131, 274, it("x"), "middle")
text(14, 60, it("y"), "middle")
text(342, 254, "0.2 wide, 0.06 high", "middle")
text(553, 254, "0.02 wide, 0.006 high", "middle")
text(447, 274, "diamond: the unstable fixed point (0.631, 0.189)", "middle", OCHRE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
