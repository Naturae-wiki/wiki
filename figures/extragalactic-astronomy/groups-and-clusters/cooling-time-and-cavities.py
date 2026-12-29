"""Two panels on cool cores.

(a) Bremsstrahlung cooling time against radius for a model cool-core cluster (n = 6e4 [1+(r/25 kpc)^2]^(-3/4)
per cubic metre, 3 keV rising to 7 keV) and for the isothermal 7 keV beta model of the intracluster-medium page.
(b) Section through the cool core, to scale: two cavities 10 kpc in radius, centred 20 kpc from the nucleus.
Used by content/extragalactic-astronomy/groups-and-clusters/cool-cores-and-cooling-flows.md.
"""
import sys
from math import log10, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, PALE

KEV, KB, YEAR = 1.602e-16, 1.381e-23, 3.156e7


def tcool(n, kt):
    """Cooling time in billions of years; helium factor 1.14 and Gaunt factor 1.2."""
    power = 1.43e-40 * sqrt(kt * KEV / KB) * 1.14 * 1.2 * n**2
    return 1.5 * 1.92 * n * kt * KEV / power / YEAR / 1e9


def cool(r):
    return tcool(6e4 * (1 + (r / 25) ** 2) ** -0.75, 3 + 4 * (r / 80) ** 2 / (1 + (r / 80) ** 2))


def broad(r):
    return tcool(4e3 / (1 + (r / 250) ** 2), 7)


d = Diagram(740, 360)
d.text(20, 18, "(a) Cooling time", size=14, anchor="start", bold=True)
fx = lambda r: log10(r / 5) / log10(80)
fy = lambda t: log10(t / 0.3) / log10(200)
at = d.axes(60, 300, 290, 225, [(fx(r), str(r)) for r in (5, 10, 30, 100, 400)],
            [(fy(t), str(t)) for t in (0.3, 1, 3, 10, 30)], "radius (kpc)", "cooling time (billion years)")
rs = [5 * 80 ** (i / 50) for i in range(51)]
d.line([at(fx(r), fy(cool(r))) for r in rs if cool(r) < 60], color=BLUE, lw=2.4)
d.line([at(fx(r), fy(broad(r))) for r in rs], color=RED, lw=2.4, dash="8 4")
d.line([at(0, fy(7.7)), at(1, fy(7.7))], lw=1.2, dash="2 3")
d.line([at(fx(104.9), fy(7.7)), at(fx(104.9), 0)], lw=1.2, dash="2 3")
x, y = at(0.03, fy(7.7))
d.text(x, y + 12, "7.7 billion years", size=12, anchor="start")
x, y = at(0.03, fy(14.5))
d.text(x, y - 13, "no cool core", size=13, color=RED, anchor="start")
x, y = at(fx(30), fy(0.75))
d.text(x, y, "cool core", size=13, color=BLUE)
x, y = at(fx(104.9), fy(0.62))
d.text(x + 6, y, "cooling", size=12, anchor="start")
d.text(x + 6, y + 15, "radius", size=12, anchor="start")

d.text(400, 18, "(b) Bubbles in the core, to scale", size=14, anchor="start", bold=True)
CX, CY, K = 530, 192, 3.2                                    # K pixels per kpc
for r, f in ((44, "#f8f0e2"), (37, PALE["ochre"]), (29, "#e6cf9f")):
    d.node(CX, CY, r=r * K, fill=f, stroke="none")
for s in (-1, 1):
    d.node(CX, CY + s * 20 * K, r=10 * K, fill="#ffffff", stroke=BLUE, lw=2)
    d.shapes.append(f'<path d="M{CX} {CY} L{CX - 3} {CY + s * 10 * K} L{CX + 3} {CY + s * 10 * K} Z" fill="{RED}"/>')
    d.text(CX, CY + s * 20 * K, "cavity", size=13)
    y0 = CY + s * 31 * K
    d.shapes.append(f'<path d="M{CX} {y0:.1f} L{CX} {y0 + s * 22:.1f}" stroke="{INK}" stroke-width="1.8"/>')
    d._head(CX, y0 + s * 30, s * 1.5708, INK)
d.node(CX, CY, r=5, fill=INK)
d.text(CX + 12, CY, "black hole", size=13, anchor="start")
d.text(CX - 12, CY - 14, "jet", size=13, color=RED, anchor="end")
d.text(CX + 12, CY + 31 * K + 14, "rises", size=13, anchor="start")
d.text(CX - 46, CY + 16, "hot gas", size=13)
d.shapes.append(f'<path d="M{680 - 10 * K} 338 L{680 + 10 * K} 338" stroke="{INK}" stroke-width="2"/>')
d.text(680, 325, "20 kpc", size=12)
d.save(__file__)
