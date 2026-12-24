"""Binary collisions and the relaxation they cause.

Left: an elastic collision of equal masses in velocity space. The velocities before (v, v1) and
after (v', v1') are opposite ends of two diameters of the same sphere, centred on the
centre-of-mass velocity. Right: Monte Carlo solution (direct simulation) of the space-uniform
Boltzmann equation for hard spheres of the mass of argon, starting from two beams of temperature
100 K and mean velocities +300 and -300 m/s; it tends to the Maxwell distribution at 244 K.
Used by content/statistical-mechanics/kinetic-theory/boltzmann-equation.md.

Run: python figures/statistical-mechanics/kinetic-theory/boltzmann-collisions.py  (about 5 s)
"""
from math import cos, exp, pi, radians, sin, sqrt
from pathlib import Path

import numpy as np

K_B, M = 1.380649e-23, 39.948 * 1.66053907e-27
T0, U = 100.0, 300.0
T_END = T0 + M * U * U / (3 * K_B)          # energy conservation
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


def simulate(times, n=400_000, dt=0.025, seed=1):
    """Histograms of v_x at the given times, in units of the final mean free time."""
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(n, 3)) * sqrt(K_B * T0 / M)
    v[: n // 2, 0] += U
    v[n // 2 :, 0] -= U
    v_mean = sqrt(8 * K_B * T_END / (pi * M))
    edges = np.arange(-900, 901, 40)
    hists = []
    for step in range(round(max(times) / dt) + 1):
        if any(abs(step * dt - t) < dt / 2 for t in times):
            hists.append(np.histogram(v[:, 0], edges)[0] / (n * 40))
        order = rng.permutation(n)
        a, b = order[: n // 2], order[n // 2 :]
        g = np.linalg.norm(v[a] - v[b], axis=1)
        hit = rng.random(n // 2) < g * dt / (sqrt(2) * v_mean)
        a, b, g = a[hit], b[hit], g[hit]
        z, phi = rng.uniform(-1, 1, a.size), rng.uniform(0, 2 * pi, a.size)
        r = np.sqrt(1 - z * z)
        half = np.stack([z, r * np.cos(phi), r * np.sin(phi)], 1) * g[:, None] / 2
        centre = (v[a] + v[b]) / 2
        v[a], v[b] = centre + half, centre - half
    return (edges[1:] + edges[:-1]) / 2, hists


a = Plot((30, 250, 280, 24), (0, 1), (0, 1))
a.out = []                                    # a drawing, without axes
CX, CY, R, OX, OY = 170, 128, 88, 40, 252     # centre, radius, origin of velocities
ends = [("v", 200, RED, ""), ("v₁", 20, RED, ""), ("v′", 120, BLUE, "6 4"), ("v₁′", 300, BLUE, "6 4")]
a.out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-dasharray="2 3"/>')
a.out.append(f'<path d="M{OX} {OY}L{CX} {CY}" stroke="{INK}"/>')
for ang, c, d in ((20, RED, ""), (120, BLUE, ' stroke-dasharray="6 4"')):
    dx, dy = R * cos(radians(ang)), -R * sin(radians(ang))
    a.out.append(f'<path d="M{CX - dx:.1f} {CY - dy:.1f}L{CX + dx:.1f} {CY + dy:.1f}" stroke="{c}" stroke-width="2"{d}/>')
for s, ang, c, d in ends:
    x, y = CX + R * cos(radians(ang)), CY - R * sin(radians(ang))
    if d:
        a.out.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{c}"/>')
    else:
        a.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}"/>')
    a.text(CX + (R + 17) * cos(radians(ang)), CY - (R + 17) * sin(radians(ang)) + 4, it(s), "middle", c)
arc = [(CX + 26 * cos(radians(t)), CY - 26 * sin(radians(t))) for t in range(120, 201, 10)]
a.out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in arc) + f'" fill="none" stroke="{INK}"/>')
a.text(CX - 38, CY - 9, it("χ"), "middle")
a.out.append(f'<circle cx="{CX}" cy="{CY}" r="3.5" fill="{INK}"/><circle cx="{OX}" cy="{OY}" r="3" fill="{INK}"/>')
a.text(CX + 20, CY + 15, it("V"))
a.text(OX + 8, OY + 4, "zero velocity")
a.key(20, 274, "before", RED)
a.key(110, 274, "after", BLUE, "6 4")
a.text(190, 278, f'diameter = {it("g")}')

b = Plot((370, 250, 650, 24), (-900, 900), (0, 2.2))
b.ticks([(v, str(v).replace("-", "−")) for v in range(-800, 801, 400)],
        [(y, f"{y:g}") for y in (0, 0.5, 1, 1.5, 2)],
        'velocity component vₓ (m/s)',
        "probability density (10⁻³ s/m)")
mid, (h0, h1, h5) = simulate((0, 1, 5))
s2 = K_B * T_END / M
b.line([(v, 1e3 * exp(-v * v / (2 * s2)) / sqrt(2 * pi * s2)) for v in range(-900, 901, 30)], INK)
b.line(list(zip(mid, 1e3 * h0)), RED, "7 4")
b.line(list(zip(mid, 1e3 * h1)), BLUE, "2 3")
for v, y in list(zip(mid, 1e3 * h5))[::2]:
    b.out.append(f'<circle cx="{b.px(v):.1f}" cy="{b.py(y):.1f}" r="3" fill="none" stroke="{GREEN}" stroke-width="1.5"/>')
b.key(386, 32, f'{it("t")} = 0', RED, "7 4")
b.key(386, 50, f'{it("t")} = {it("τ")}', BLUE, "2 3")
b.out.append(f'<circle cx="543" cy="32" r="3" fill="none" stroke="{GREEN}" stroke-width="1.5"/>')
b.text(562, 36, f'{it("t")} = 5{it("τ")}', color=GREEN)
b.key(530, 50, "Maxwell", INK)
save([a, b], 660, 296)
