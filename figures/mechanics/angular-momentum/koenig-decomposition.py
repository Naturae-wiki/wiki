"""A dumbbell in flight split into the motion of the center of mass and the motion about it.

Used by content/mechanics/angular-momentum/koenigs-theorems.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/angular-momentum/koenig-decomposition.py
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


W, H = 660, 320
M, R, VX, OMEGA = (1.0, 3.0), (0.6, -0.2), 4.0, 5.0    # masses, heights above the cm, cm speed, spin
S, V = 100, 20                                         # pixels per metre, pixels per m/s
HCM = 1.5
YC = 128
YF = YC + HCM * S * 0.8


def dot(p, r, color):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{color}"/>'


rel = [-OMEGA * r for r in R]          # horizontal velocities about the cm
tot = [VX + v for v in rel]
k = lambda vs: sum(m * v * v / 2 for m, v in zip(M, vs))
lz = lambda vs, ys: -sum(m * y * v for m, v, y in zip(M, vs, ys))
ys = [HCM + r for r in R]
PANELS = [(105, "actual motion", tot, k(tot), lz(tot, ys)),
          (325, "all with the center of mass", [VX, VX], k([VX, VX]), lz([VX, VX], ys)),
          (560, "about the center of mass", rel, k(rel), lz(rel, R))]
out = []
for i, (cx, title, vs, kin, ang) in enumerate(PANELS):
    x = cx - (30 if i < 2 else 0)
    out.append(text(cx, 20, title, anchor="middle"))
    out.append(line([(x, YC - R[0] * S), (x, YC - R[1] * S)], INK, 3))
    out.append(line([(x - 6, YC), (x + 6, YC)], INK, 2))
    for m, r, v, c, rad in zip(M, R, vs, (RED, BLUE), (7, 10)):
        p = (x, YC - r * S)
        out.append(arrow(p, (x + v * V, p[1]), c, 3) + dot(p, rad, c))
        sgn = "−" if v < 0 else ""
        out.append(text(x + v * V + (6 if v > 0 else -6), p[1] + 4, f"{sgn}{abs(v):g} m/s", c, "start" if v > 0 else "end"))
    out.append(text(x - 9 if i < 2 else x + 9, YC + 4, "cm", anchor="end" if i < 2 else "start"))
    if i < 2:
        out.append(dot((x, YF), 3.5, INK) + text(x - 8, YF + 4, it("O"), anchor="end"))
        out.append(line([(x, YC + 34), (x, YF)], INK, 1, "2 4"))
    out.append(text(cx, 278, f"{it('K')} = {kin:g} J", anchor="middle"))
    out.append(text(cx, 298, f"{it('L')} = " + f"{ang:+.1f} kg m²/s".replace("-", "−"), anchor="middle"))
for x, s in ((215, "="), (443, "+")):
    out.append(text(x, 278, s, anchor="middle", extra=' font-size="16"') + text(x, 298, s, anchor="middle", extra=' font-size="16"'))
out.append(text(105 - 62, YC - 60 + 4, "1 kg", RED, "middle") + text(105 - 64, YC + 24, "3 kg", BLUE, "middle"))
save(out, W, H)
