"""Mechanical energy of a block that slides down a ramp and stops on the floor.

Block of 2.0 kg, ramp 1.5 m high and 3.0 m long, speed 4.0 m/s at the bottom; the same friction
coefficient acts on the floor. The slope of E against the distance slid is minus the friction force.
Used by content/mechanics/work-and-energy/work-of-non-conservative-forces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/energy-lost-to-friction.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 415


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def curve(points, color=INK, width=2.0, extra=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, extra)


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by, half = x1 - size * ux, y1 - size * uy, 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
M, G, HT, LEN, VB = 2.0, 9.81, 1.5, 3.0, 4.0
E0, EB = M * G * HT, 0.5 * M * VB ** 2
F1 = (E0 - EB) / LEN                       # friction on the ramp
MU = F1 / (M * G * sqrt(1 - (HT / LEN) ** 2))
F2 = MU * M * G                            # friction on the floor
STOP = LEN + EB / F2
X0, SC = 70, 84


def px(s):
    return X0 + SC * s


def py(e):
    return 370 - 7.2 * e


# --- Sketch, to scale (44 pixels per metre) ---
Q, GY = 44, 100
xa = 190
xb = xa + Q * sqrt(LEN ** 2 - HT ** 2)
xc = xb + Q * (STOP - LEN)
out.append(f'<path d="M{xa} {GY - Q * HT:.1f}L{xb:.1f} {GY}H{xa}Z" fill="#e8e0d6"/>')
out.append(line(f"M{xa} {GY - Q * HT:.1f}L{xb:.1f} {GY}H{xc + 40:.1f}", INK, 2.2))
out.append(f'<g transform="translate({xa} {GY - Q * HT:.1f}) rotate(30)">'
           f'<rect x="0" y="-15" width="22" height="14" fill="{OCHRE}" stroke="{INK}"/></g>')
out.append(f'<rect x="{xc - 11:.1f}" y="{GY - 15}" width="22" height="14" fill="none" stroke="{OCHRE}" '
           f'stroke-width="2" stroke-dasharray="4 3"/>')
out.append(arrow(xa - 12, GY, xa - 12, GY - Q * HT, INK, 1.4, 7) + text(xa - 20, GY - 29, "1.5 m", INK, "end"))
out.append(text(xa + 78, GY - 44, "ramp, 3.0 m", INK, "start"))
out.append(text(xb + 24, GY - 9, f"{VB} m/s", RED, "start"))
out.append(text((xb + xc) / 2, GY + 17, f"floor, {STOP - LEN:.1f} m") + text(xc, GY - 22, "stops", OCHRE))

# --- Energies ---
out.append(f'<path d="M{px(0)} {py(E0):.1f}L{px(LEN)} {py(EB):.1f}L{px(STOP):.1f} {py(0)}V{py(E0):.1f}Z" '
           f'fill="{OCHRE}" fill-opacity="0.2"/>')
out.append(line(f"M{px(0)} {py(32.5):.1f}V{py(0)}H{px(6.6):.1f}"))
out.append(line(f"M{px(0)} {py(E0):.1f}H{px(STOP):.1f}V{py(0)}", INK, 1, ' stroke-dasharray="2 4"'))
out.append(line(f"M{px(LEN)} {py(E0):.1f}V{py(0)}", INK, 0.8, ' stroke-dasharray="2 4"'))
out.append(line(f"M{px(0)} {py(E0):.1f}L{px(LEN)} {py(0)}", BLUE, 2.2, ' stroke-dasharray="8 4"'))
out.append(line(f"M{px(0)} {py(0)}L{px(LEN)} {py(EB):.1f}L{px(STOP):.1f} {py(0)}", RED, 2.2, ' stroke-dasharray="2 4"'))
out.append(line(f"M{px(0)} {py(E0):.1f}L{px(LEN)} {py(EB):.1f}L{px(STOP):.1f} {py(0)}", INK, 2.8))
for e in (0, 10, 20, 30):
    out.append(line(f"M{px(0)} {py(e):.1f}h-4") + text(px(0) - 8, py(e) + 4, e, INK, "end"))
for d in range(7):
    out.append(line(f"M{px(d)} {py(0)}v4") + text(px(d), py(0) + 17, d))
out.append(text(px(3.2), 406, "distance slid (m)"))
out.append(text(0, 0, "energy (J)", INK, "middle", ' transform="translate(26 256) rotate(-90)"'))
out.append(text(px(3.9), py(23), "turned into internal energy", OCHRE, "start"))
out.append(text(px(1.0) + 6, py(25.6), f"{it('E')}, slope −{F1:.1f} N", INK, "start"))
out.append(text(px(4.05), py(11.8), f"{it('E')} = {it('K')}, slope −{F2:.1f} N", INK, "start"))
out.append(text(px(0.62), py(21) + 26, it("U"), BLUE, "end"))
out.append(text(px(0.62), py(3.31) - 9, it("K"), RED, "end"))
out.append(text(px(LEN) + 8, py(EB) - 4, f"{EB:.1f} J", INK, "start"))
out.append(text(px(STOP) - 6, py(E0) - 6, f"{E0:.1f} J at the start", INK, "end"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
