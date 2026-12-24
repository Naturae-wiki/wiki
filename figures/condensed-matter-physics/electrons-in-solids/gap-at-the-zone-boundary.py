"""Opening of a gap by a weak periodic potential, from the two-wave formula.

Left: E = (e1 + e2)/2 -+ sqrt((e1 - e2)^2/4 + V^2) with e1 = k^2, e2 = (k - G)^2, in units where the
free energy at k = G/2 is 1, for |V_G| = 0.2 (solid), and the free parabola (dashed). Right: electron
densities of the two standing waves at k = G/2 for an attractive potential at the ions.
Used by content/condensed-matter-physics/electrons-in-solids/nearly-free-electron-model.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/gap-at-the-zone-boundary.py
"""
from math import cos, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1, V = 700, 320, 266, 34, 0.2


def level(s, sign):
    """Energy at k = s G/2."""
    a, b = s * s, (2 - s) ** 2
    return (a + b) / 2 + sign * sqrt((a - b) ** 2 / 4 + V * V)


def px(s):
    return 50 + s / 1.55 * 280


def py(e):
    return Y0 - (e + 0.1) / 2.5 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color, width=2.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<rect x="50" y="{py(1 + V):.1f}" width="280" height="{py(1 - V) - py(1 + V):.1f}" fill="{INK}" fill-opacity="0.1"/>',
       '<g fill="none">']
out.append(line([(px(i / 40), py((i / 40) ** 2)) for i in range(61)], INK, 1.2, "5 3"))
out.append(line([(px(i / 40), py(level(i / 40, -1))) for i in range(41)], BLUE))
out.append(line([(px(i / 40), py(level(i / 40, 1))) for i in range(40, 61)], RED))
out.append(f'<path d="M{px(1):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>')
xa, ya, yb = px(1.12), py(1 + V), py(1 - V)
out.append(f'<path d="M{xa:.1f} {ya:.1f}V{yb:.1f}M{xa - 3:.1f} {ya + 6:.1f}L{xa:.1f} {ya:.1f}l3 6M{xa - 3:.1f} {yb - 6:.1f}'
           f'L{xa:.1f} {yb:.1f}l3 -6" stroke="{INK}"/>')
out.append(f'<path d="M50 {Y1 - 6}V{Y0}H336' + "".join(f"M50 {py(e):.1f}h-4" for e in (0, 1, 2)) +
           "".join(f"M{px(s):.1f} {Y0}v4" for s in (0, 0.5, 1, 1.5)) + f'" stroke="{INK}"/>')
# Right: densities over four periods; x in units of the period 2 pi / G
XR, STEP = 385, 72
for yb, sign, color, dash in ((132, 1, BLUE, ""), (236, -1, RED, "7 3")):
    out.append(line([(XR + STEP * i / 20, yb - 27 * (1 + sign * cos(2 * pi * (i / 20 - 0.5)))) for i in range(81)], color, 2.2, dash))
    out.append(f'<path d="M{XR} {yb}h{4 * STEP}" stroke="{INK}" stroke-width="0.8"/>')
out.append(f'<path d="M{XR + STEP / 2} 256h{STEP}m0 -4v8m-{STEP} 0v-8" stroke="{INK}"/>')
out.append("</g>")
for yb in (132, 236):
    out += [f'<circle cx="{XR + STEP * (j + 0.5):.0f}" cy="{yb}" r="5"/>' for j in range(4)]
out += [text(43, py(e) + 4, e, anchor="end") for e in (0, 1, 2)]
out += [text(px(s), Y0 + 18, t) for s, t in ((0, "0"), (0.5, "G/4"), (1, "G/2"), (1.5, "3G/4"))]
SUB = '<tspan font-size="9" dy="3">G</tspan><tspan dy="-3">|</tspan>'
out += [text(190, Y0 + 40, "wave number k"),
        text(0, 0, "energy / free energy at G/2", extra=' transform="translate(16 150) rotate(-90)"'),
        text(xa + 8, py(1) + 4, "2|V" + SUB, anchor="start"), text(px(0.55), py(0.62), "lower band", BLUE),
        text(px(0.95), py(1.45), "upper band", RED, "end"), text(px(0.28), py(1) + 4, "gap"),
        text(XR + 2 * STEP, 14, "electron density at k = G/2"),
        text(XR + 2 * STEP, 62, "lower state: density on the ions", BLUE),
        text(XR + 2 * STEP, 166, "upper state: density between the ions", RED),
        text(XR + STEP, 274, "2π/G"), text(XR + 2 * STEP, Y0 + 40, "dots: ions, where the potential is lowest"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
