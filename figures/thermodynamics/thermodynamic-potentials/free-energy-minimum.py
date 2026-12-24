"""A piston between 1 mol and 2 mol of ideal gas in a closed 30 L cylinder at 300 K.

Left: the cylinder with the piston at the start and at equilibrium. Right: the total Helmholtz
free energy against the piston position; the minimum is where the two pressures are equal.
Used by content/thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-potentials/free-energy-minimum.py
"""
from math import hypot, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def line(points, color=INK, width=2.0, dash="", fill="none"):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash, fill)


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')


def arrow(x1, y1, x2, y2, color=INK, width=2.0):
    """Straight arrow with a filled head at (x2, y2)."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
               f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def plot(box, xr, yr, xticks, yticks, xlabel, ylabel, fx="{:g}", fy="{:g}"):
    """Draw the axes of one panel; return the map from data to pixels."""
    x0, y0, x1, y1 = box

    def at(x, y):
        return (x0 + (x - xr[0]) / (xr[1] - xr[0]) * (x1 - x0),
                y1 - (y - yr[0]) / (yr[1] - yr[0]) * (y1 - y0))

    path(f"M{x0} {y0}V{y1}H{x1}")
    for t in xticks:
        path(f"M{at(t, yr[0])[0]:.1f} {y1}v4")
        text(at(t, yr[0])[0], y1 + 17, fx.format(t).replace("-", "−"), anchor="middle")
    for t in yticks:
        path(f"M{x0} {at(xr[0], t)[1]:.1f}h-4")
        text(x0 - 7, at(xr[0], t)[1] + 4, fy.format(t).replace("-", "−"), anchor="end")
    text((x0 + x1) / 2, y1 + 36, xlabel, anchor="middle")
    text(x0 - 40, (y0 + y1) / 2, ylabel, anchor="middle", rot=-90)
    return at


RT = 8.314 * 300 / 1000      # kJ/mol
V_TOT, V_START, V_EQ = 30.0, 15.0, 10.0   # litres


def free_energy(v):
    """Free energy in kJ, relative to equilibrium; v is the volume of the 1 mol side in litres."""
    return -RT * (log(v / V_EQ) + 2 * log((V_TOT - v) / (V_TOT - V_EQ)))


def cylinder(y, v, title):
    """Closed cylinder at pixel row y with the piston at volume v."""
    x = 24 + v / V_TOT * 240
    path(f"M24 {y}H{x:.1f}V{y + 58}H24Z", "none", 0, fill="#e3ebf0")
    path(f"M{x:.1f} {y}H264V{y + 58}H{x:.1f}Z", "none", 0, fill="#a9c1d1")
    path(f"M24 {y}H264V{y + 58}H24Z", INK, 2)
    path(f"M{x - 4:.1f} {y}h8v58h-8z", INK, 1, fill=INK)
    text((24 + x) / 2, y + 25, "1 mol", anchor="middle")
    text((24 + x) / 2, y + 43, f"{RT / v * 1000:.0f} kPa", anchor="middle")
    text((264 + x) / 2, y + 25, "2 mol", anchor="middle")
    text((264 + x) / 2, y + 43, f"{2 * RT / (V_TOT - v) * 1000:.0f} kPa", anchor="middle")
    text(24, y - 8, title)


cylinder(50, V_START, f'start: {it("V")}₁ = 15 L')
cylinder(172, V_EQ, f'equilibrium: {it("V")}₁ = 10 L')
arrow(144, 120, 104, 120, RED, 2)
text(152, 124, "net push to the left", RED)
text(144, 254, "walls held at 300 K, total volume 30 L", anchor="middle")

at = plot((374, 34, 646, 246), (4, 20), (-0.5, 2), range(4, 21, 4), (0, 0.5, 1, 1.5, 2),
          f'volume of the 1 mol side, {it("V")}₁ (L)', f'{it("F")} − {it("F")}ₘᵢₙ (kJ)')
line([at(4 + 0.5 * i, free_energy(4 + 0.5 * i)) for i in range(33)], BLUE, 2.4)
xs, ys = at(V_START, free_energy(V_START))
xe, ye = at(V_EQ, 0)
path(f"M{xe:.1f} {ys:.1f}H{xs:.1f}", INK, 1, "3 3")
path(f"M{xe:.1f} {ys:.1f}V{ye:.1f}", GREEN, 2)
dot(xs, ys, RED)
out.append(f'<rect x="{xe - 4.5:.1f}" y="{ye - 4.5:.1f}" width="9" height="9" fill="{INK}"/>')
text(xs + 8, ys + 8, "start", RED)
text(xe - 4, ys - 26, "most work available:", GREEN, "middle")
text(xe - 4, ys - 10, f"{free_energy(V_START) * 1000:.0f} J", GREEN, "middle")
text(xe, ye + 22, "equal pressures", anchor="middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
