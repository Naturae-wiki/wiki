"""How a gas transports momentum, and the viscosity of helium against temperature.

Left: molecules crossing a plane bring the drift velocity of the layer where they last collided,
on average two thirds of a mean free path away. Right: tabulated viscosity of helium at 1 bar
(Wikipedia, List of viscosities), the hard-sphere law sqrt(T) through the 300 K point, and a
power law fitted to all six points.
Used by content/statistical-mechanics/kinetic-theory/transport-coefficients.md.

Run: python figures/statistical-mechanics/kinetic-theory/momentum-transport-and-helium.py
"""
from math import exp, log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


class Plot:
    """One pair of axes: maps data to pixels and collects SVG elements."""

    def __init__(self, box, xr, yr):
        self.x0, self.y0, self.x1, self.y1 = box  # left, bottom, right, top in pixels
        self.xr, self.yr = xr, yr
        self.out = [f'<path d="M{self.x0} {self.y1}V{self.y0}H{self.x1}" fill="none" stroke="{INK}"/>']

    def px(self, x):
        return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0)

    def py(self, y):
        return self.y0 - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y0 - self.y1)

    def text(self, x, y, s, anchor="start", color=INK, extra=""):
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')

    def ticks(self, xs, ys, xlabel, ylabel):
        for v, s in xs:
            self.out.append(f'<path d="M{self.px(v):.1f} {self.y0}v4" stroke="{INK}"/>')
            self.text(self.px(v), self.y0 + 17, s, "middle")
        for v, s in ys:
            self.out.append(f'<path d="M{self.x0} {self.py(v):.1f}h-4" stroke="{INK}"/>')
            self.text(self.x0 - 7, self.py(v) + 4, s, "end")
        self.text((self.x0 + self.x1) / 2, self.y0 + 36, xlabel, "middle")
        x, y = self.x0 - 38, (self.y0 + self.y1) / 2
        self.out.append(f'<text transform="translate({x} {y:.0f}) rotate(-90)" text-anchor="middle">{ylabel}</text>')

    def line(self, pts, color=INK, dash="", width=2):
        p = " ".join(f"{self.px(x):.1f},{self.py(y):.1f}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')

    def key(self, x, y, s, color, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.out.append(f'<path d="M{x} {y}h26" stroke="{color}" stroke-width="2"{d}/>')
        self.text(x + 32, y + 4, s, color=color)


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def save(plots, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">')
    body = "\n".join(e for p in plots for e in p.out)
    Path(__file__).with_suffix(".svg").write_text(f"{head}\n{body}\n</svg>\n", encoding="utf-8")



def arrow(x, y, dx, dy, color, dash=""):
    """Straight arrow from (x, y) by (dx, dy), in pixels."""
    r = sqrt(dx * dx + dy * dy)
    ux, uy, ex, ey = dx / r, dy / r, x + dx, y + dy
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x:.1f} {y:.1f}L{ex:.1f} {ey:.1f}" stroke="{color}" stroke-width="2"{d}/>'
            f'<path d="M{ex:.1f} {ey:.1f}l{-8 * ux - 4 * uy:.1f} {-8 * uy + 4 * ux:.1f}'
            f'l{8 * uy:.1f} {-8 * ux:.1f}z" fill="{color}"/>')


a = Plot((30, 250, 300, 24), (0, 1), (0, 1))
a.out = []                                       # a drawing, without axes
for k in range(7):                               # drift velocity grows linearly with height
    y = 240 - 34 * k
    a.out.append(arrow(20, y, 22 + 11 * k, 0, INK))
a.out.append(f'<path d="M20 254V24" stroke="{INK}"/>')
a.out.append(f'<path d="M120 138H318" stroke="{INK}" stroke-dasharray="3 3"/>')
a.text(14, 16, f'height {it("z")}')
a.text(20, 274, f'drift velocity {it("u")}({it("z")})')
a.out.append(arrow(150, 78, 58, 102, RED))
a.out.append(arrow(212, 198, 50, -102, BLUE, "7 4"))
a.out.append(f'<circle cx="150" cy="78" r="5" fill="{RED}"/>')
a.out.append(f'<rect x="207.5" y="193.5" width="9" height="9" fill="{BLUE}"/>')
a.text(126, 62, "from above: more momentum", color=RED)
a.text(148, 222, "from below: less", color=BLUE)
a.out.append(f'<path d="M290 78V138M286 78h8M286 138h8" stroke="{INK}"/>')
a.text(298, 112, f'⅔{it("λ")}')
a.text(124, 132, "plane")

DATA = [(100, 9.6), (200, 15.1), (300, 19.9), (400, 24.3), (500, 28.3), (600, 32.2)]
lx, ly = [log(t) for t, _ in DATA], [log(e) for _, e in DATA]
mx, my = sum(lx) / 6, sum(ly) / 6
slope = sum((x - mx) * (y - my) for x, y in zip(lx, ly)) / sum((x - mx) ** 2 for x in lx)
print("fitted exponent", round(slope, 3))
b = Plot((400, 250, 650, 24), (0, 650), (0, 36))
b.ticks([(t, str(t)) for t in range(0, 601, 100)], [(e, str(e)) for e in range(0, 36, 10)],
        'temperature T (K)', 'viscosity of helium (µPa s)')
b.line([(t, 19.9 * sqrt(t / 300)) for t in range(0, 651, 10)], INK, "6 4")
b.line([(t, exp(my + slope * (log(t) - mx))) for t in range(10, 651, 10)], RED)
for t, e in DATA:
    b.out.append(f'<circle cx="{b.px(t):.1f}" cy="{b.py(e):.1f}" r="4" fill="white" stroke="{BLUE}" stroke-width="2"/>')
b.key(412, 32, 'fit, power 0.68 of T', RED)
b.key(412, 52, 'hard spheres, √T', INK, "6 4")
b.out.append(f'<circle cx="425" cy="72" r="4" fill="white" stroke="{BLUE}" stroke-width="2"/>')
b.text(444, 76, "measured", color=BLUE)
save([a, b], 660, 292)
