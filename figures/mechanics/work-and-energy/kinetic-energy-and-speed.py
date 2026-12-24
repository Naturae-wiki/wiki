"""Kinetic energy grows with the square of the speed.

Left: kinetic energy of a 1500 kg car against speed, split into the energy added by each further
25 km/h (ratios 1 : 3 : 5 : 7). Right: braking distance with a constant friction coefficient 0.7.
Used by content/mechanics/work-and-energy/kinetic-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/kinetic-energy-and-speed.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 300


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2.0, extra="", size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by = x1 - size * ux, y1 - size * uy
    half = 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width, extra)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
M, G, MU = 1500.0, 9.81, 0.7
Y0, Y1 = 245, 30                            # rows of the bottom and top of both plots


def kinetic(v):
    """Kinetic energy in kJ at v km/h."""
    return 0.5 * M * (v / 3.6) ** 2 / 1000


def px(v):
    return 60 + v * 2.3


def py(k):
    return Y0 - k / 660 * (Y0 - Y1)


unit = kinetic(25)
for i, color in enumerate([BLUE, GREEN, OCHRE, RED]):
    a, b = kinetic(25 * i), kinetic(25 * (i + 1))
    x = px(25 * (i + 1))
    out.append(line(f"M{px(25 * i):.1f} {py(a):.1f}H{x:.1f}", color, 1, ' stroke-dasharray="4 3"'))
    out.append(arrow(x, py(a), x, py(b), color, 2.5, size=7))
    tx, ty = (x + 6, (py(a) + py(b)) / 2 + (30 if i == 3 else 4)) if i else (68, py(b) - 26)
    out.append(text(tx, ty, f"+{b - a:.0f} kJ (×{(b - a) / unit:.0f})", color, "start"))
curve = " ".join(f"{px(v):.1f},{py(kinetic(v)):.1f}" for v in range(0, 106, 5))
out.append(f'<polyline points="{curve}" fill="none" stroke="{INK}" stroke-width="2"/>')
out.append(line(f"M60 {Y1}V{Y0}H310" + "".join(f"M{px(v):.1f} {Y0}v4" for v in range(0, 101, 25))
                + "".join(f"M60 {py(k):.1f}h-4" for k in range(0, 601, 200))))
for v in range(0, 101, 25):
    out.append(text(px(v), Y0 + 17, v))
for k in range(0, 601, 200):
    out.append(text(52, py(k) + 4, k, INK, "end"))
out.append(text(185, Y0 + 38, f"speed {it('v')} (km/h)"))
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'kinetic energy {it("K")} (kJ)</text>')

# --- Right: braking distances ---
out.append(line(f"M440 {Y1}V{Y0}"))
out.append(text(545, 20, "braking distance"))
for i, v in enumerate([25, 50, 75, 100]):
    d = (v / 3.6) ** 2 / (2 * MU * G)
    y = 50 + 52 * i
    out.append(f'<rect x="440" y="{y}" width="{d * 2.7:.1f}" height="24" fill="{INK}" fill-opacity="0.2" '
               f'stroke="{INK}"/>')
    out.append(text(440 + d * 2.7 + 6, y + 16, f"{d:.1f} m", INK, "start"))
    out.append(text(432, y + 16, f"{v} km/h", INK, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
