"""How a spinning rotor answers a push: the axis moves sideways, along the torque.

Used by content/mechanics/rigid-body/gyroscope.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/gyroscope-response.py
"""
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s, sub=""):
    """Italic symbol, with an optional upright subscript."""
    low = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, w=1.5, dash="", fill="none"):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>'


def arrow(a, b, color=INK, w=2, dash="", head=9):
    """Arrow from pixel a to pixel b, with a filled head."""
    t = atan2(b[1] - a[1], b[0] - a[0])
    h = min(head, 0.6 * hypot(b[0] - a[0], b[1] - a[1]))
    base = (b[0] - h * cos(t), b[1] - h * sin(t))
    s = 0.42 * h
    tri = (b, (base[0] - s * sin(t), base[1] + s * cos(t)), (base[0] + s * sin(t), base[1] - s * cos(t)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in tri)
    return line([a, base], color, w, dash) + f'<polygon points="{pts}" fill="{color}"/>'


def curve_arrow(pts, color=INK, w=1.5, dash=""):
    """Curve through pixel points, with a head on its last stretch."""
    return line(pts[:-1], color, w, dash) + arrow(pts[-2], pts[-1], color, w, head=1e-6) + arrow(
        pts[-4], pts[-1], color, 0.1, head=8)


def save(out, w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


W, H = 660, 290
CX, CY, S = 165, 150, 88


def P(x, y, z):
    """Oblique view: x to the right, y away from the reader, z up."""
    return CX + S * (x + 0.45 * y), CY - S * (z + 0.32 * y)


out = [text(CX, 20, "pushing the axle of a spinning rotor", anchor="middle"),
       text(515, 20, "the same, seen from above", anchor="middle")]
end = P(1.3, 0, 0)
out.append(line([P(-1.3, 0, 0), P(0, 0, 0)], w=4))
rim = [P(0, 0.75 * cos(radians(a)), 0.75 * sin(radians(a))) for a in range(0, 361, 12)]
out.append(line(rim, INK, 3, fill="#e6e1d8"))
out.append(line([P(0, 0, 0), end], w=4))
spin = [P(0.1, 0.9 * cos(radians(a)), 0.9 * sin(radians(a))) for a in range(105, 196, 9)]
out.append(curve_arrow(spin, BLUE, 2))
out.append(text(54, 95, "spin", BLUE))
out.append(arrow(end, P(2.0, 0, 0), BLUE, 3))
out.append(text(P(2.0, 0, 0)[0] + 5, CY + 4, it("L"), BLUE))
out.append(arrow((end[0], end[1]), (end[0], end[1] + 62), RED, 2.5))
out.append(text(end[0] + 7, end[1] + 58, f"push {it('F')}", RED))
out.append(arrow(end, P(1.3, 0.95, 0), OCHRE, 2.5, "6 3"))
out.append(text(P(1.3, 0.95, 0)[0] - 25, P(1.3, 0.95, 0)[1] - 21, f"torque {it('τ')}: the end", OCHRE, "middle"))
out.append(text(P(1.3, 0.95, 0)[0] - 25, P(1.3, 0.95, 0)[1] - 7, "moves this way", OCHRE, "middle"))
out.append(text(CX, 262, "the push is down, the motion is away from you", anchor="middle"))

# Seen from above: L turns by the angle Omega * dt.
OX, OY, LEN, ANG = 420, 195, 185, radians(24)
tip, new = (OX + LEN, OY), (OX + LEN * cos(ANG), OY - LEN * sin(ANG))
out.append(arrow((OX, OY), tip, BLUE, 3))
out.append(arrow((OX, OY), new, BLUE, 3, "8 4"))
out.append(arrow(tip, new, OCHRE, 2.5, "6 3"))
out.append(text(OX + 95, OY + 18, f"{it('L')} at time {it('t')}", BLUE, "middle"))
out.append(text(OX + 72, OY - 52, f"{it('L')} at time {it('t')} + Δ{it('t')}", BLUE, "middle",
                f' transform="rotate(-24 {OX + 72} {OY - 42})"'))
out.append(text(tip[0] + 2, OY - 40, f"{it('τ')} Δ{it('t')}", OCHRE))
arc = [(OX + 82 * cos(radians(a)), OY - 82 * sin(radians(a))) for a in range(0, 25, 4)]
out.append(line(arc))
out.append(text(OX + 90, OY - 13, f"{it('Ω')} Δ{it('t')}"))
out.append(text(515, 262, f"{it('L')} {it('Ω')} Δ{it('t')} = {it('τ')} Δ{it('t')}, so {it('Ω')} = {it('τ')}/{it('L')}", anchor="middle"))
save(out, W, H)
