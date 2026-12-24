"""Three adiabatic routes for one mole of diatomic ideal gas from A (300 K, 10 L) to B (350 K, 20 L).

Left: the routes on the p-V diagram. Right: work put in by stirring and work given back by the gas
as it expands. The net work done on the gas is the same, 5/2 R (350 - 300) K = 1039 J.
Used by content/thermodynamics/first-law/internal-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/adiabatic-work-routes.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", fill="none", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def head(x, y, dx, dy, color=INK, size=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    a = atan2(dy, dx)
    pts = " ".join(f"{x - size * cos(a + s):.1f},{y - size * sin(a + s):.1f}" for s in (-0.42, 0.42))
    out.append(f'<polygon points="{x:.1f},{y:.1f} {pts}" fill="{color}"/>')


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')


def hatch(name, color, angle):
    """Define a hatching pattern, used as fill="url(#name)"."""
    out.append(f'<pattern id="{name}" width="6" height="6" patternUnits="userSpaceOnUse" '
               f'patternTransform="rotate({angle})"><rect width="6" height="6" fill="#fff"/>'
               f'<path d="M0 0V6" stroke="{color}" stroke-width="2"/></pattern>')


def axes(x0, x1, y0, y1, xticks, yticks):
    """Axes with the corner at (x0, y0); ticks are (pixel, label) pairs."""
    path(f"M{x0} {y1}V{y0}H{x1}" + "".join(f"M{x:.1f} {y0}v4" for x, _ in xticks)
         + "".join(f"M{x0} {y:.1f}h-4" for y in (t[0] for t in yticks)))
    for x, s in xticks:
        text(x, y0 + 17, s, "middle")
    for y, s in yticks:
        text(x0 - 8, y + 4, s, "end")


BOLD = ' font-weight="bold"'
R, CV, G = 8.314, 2.5 * 8.314, 1.4
TA, TB, VA, VB = 300.0, 350.0, 10.0, 20.0
TC = TA * (VA / VB) ** (G - 1)      # route 1: after the adiabatic expansion
TD = TB * (VB / VA) ** (G - 1)      # route 2: after the stirring
L, RR, T, B = 52, 312, 40, 280


def px(v):
    return L + (v - 8) / 15 * (RR - L)


def py(t, v):
    """Pixel row of the pressure (bar) at temperature t and volume v in litres."""
    return B - R * t / v / 100 / 4.2 * (B - T)


def adiabat(t0, v0):
    vs = [VA + (VB - VA) * i / 20 for i in range(21)]
    return [(px(v), py(t0 * (v0 / v) ** (G - 1), v)) for v in vs]


text((L + RR) / 2, 18, "Three adiabatic routes from A to B", "middle", extra=BOLD)
axes(L, RR, B, T, [(px(v), v) for v in (10, 15, 20)], [(B - p / 4.2 * (B - T), p) for p in range(5)])
text((L + RR) / 2, B + 36, f'volume {it("V")} (L)', "middle")
vtext(20, (T + B) / 2, f'pressure {it("p")} (bar)')
# Route 1: expand, then stir. Route 2: stir, then expand. Route 3: free expansion, then stir.
curve(adiabat(TA, VA) + [(px(VB), py(TB, VB))], BLUE, 2)
curve([(px(VA), py(TA, VA))] + adiabat(TD, VA), RED, 2, "8 4")
xf, yf = px(VB) + 9, py(TA, VB)
curve([(px(VA), py(TA, VA)), (xf - 1, yf)], GREEN, 2, "2 5")
curve([(xf, yf), (xf, py(TB, VB) + 5)], GREEN, 2, "2 3")
head(px(VA), (py(TA, VA) + py(TD, VA)) / 2 - 4, 0, -1, RED)
i = 9
for (t0, color) in ((TA, BLUE), (TD, RED)):
    pts = adiabat(t0, VA)
    head(*pts[i + 1], pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1], color)
dot(px(VA), py(TA, VA))
dot(px(VB), py(TB, VB))
text(px(VA) - 9, py(TA, VA) + 5, "A", "end", extra=BOLD)
text(px(VB) + 8, py(TB, VB) - 7, "B", extra=BOLD)
text(px(15.2), py(TD * (10 / 15.2) ** 0.4, 15.2) - 10, "2", color=RED, extra=BOLD)
text(px(13.8), py(TA * (10 / 13.8) ** 0.4, 13.8) + 20, "1", "end", BLUE, BOLD)
text(px(16.3), B - 1.37 / 4.2 * (B - T), "3", color=GREEN, extra=BOLD)

L2, R2, Y0, TOP = 402, 650, 280, 40
hatch("back", OCHRE, 45)


def wy(w):
    return Y0 - w / 3600 * (Y0 - TOP)


text((L2 + R2) / 2 - 10, 18, "Work done on the gas (J)", "middle", extra=BOLD)
xs = [L2 + 45 + 82 * k for k in range(3)]
axes(L2, R2, Y0, TOP, [], [(wy(w), w) for w in (0, 1000, 2000, 3000)])
NET = CV * (TB - TA)
for x, stir, name, color in zip(xs, (CV * (TB - TC), CV * (TD - TA), NET), "123", (BLUE, RED, GREEN)):
    path(f"M{x - 38} {wy(stir):.1f}h37V{Y0}h-37z", color, 1, fill=color, extra=' fill-opacity="0.8"')
    if stir > NET + 1:
        text(x - 20, wy(stir) - 5, f"{stir:.0f}", "middle", extra=' font-size="11"')
        path(f"M{x + 1} {wy(stir):.1f}h37V{wy(NET):.1f}h-37z", OCHRE, 1, fill="url(#back)")
        text(x + 20, wy(stir) - 5, f"−{stir - NET:.0f}", "middle", extra=' font-size="11"')
    text(x, Y0 + 17, f"route {name}", "middle", color, BOLD)
path(f"M{L2} {wy(NET):.1f}H{R2}", INK, 1.5, "5 3")
text(xs[2] - 38, wy(NET) - 7, f"net {NET:.0f} J")
text((L2 + R2) / 2, Y0 + 36, "solid: stirring; hatched: given back", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
