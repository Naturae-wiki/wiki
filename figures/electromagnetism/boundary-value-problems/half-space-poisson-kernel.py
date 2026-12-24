"""The Dirichlet Green's function of a half-space at work.

For z > 0 above the plane z = 0, the potential is the boundary potential weighted by
the kernel K(s; z) = z / (2 pi (s^2 + z^2)^(3/2)), where s is the horizontal distance from
the field point to a boundary point.
(a) K against s for field points at heights z = 0.5, 1 and 2 cm: the closer the point,
    the more sharply it samples the boundary right below it. Each curve integrates to 1
    over the plane.
(b) On the axis of a disc of radius a = 1 cm held at V0 in an otherwise grounded plane,
    phi / V0 = 1 - z / sqrt(a^2 + z^2), with its far-field form a^2 / (2 z^2).
Used by content/electromagnetism/boundary-value-problems/greens-functions-in-electrostatics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/boundary-value-problems/half-space-poisson-kernel.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def panel(x0, x1, y0, y1, xmax, ymax, xticks, yticks, xlabel, ylabel, title):
    sx = lambda v: x0 + (x1 - x0) * v / xmax
    sy = lambda v: y1 - (y1 - y0) * v / ymax
    out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for v in xticks:
        out.append(f'<line x1="{sx(v):.1f}" y1="{y1}" x2="{sx(v):.1f}" y2="{y1 + 5}" stroke="{INK}"/>')
        text(sx(v), y1 + 19, f"{v:g}")
    for v in yticks:
        out.append(f'<line x1="{x0 - 5}" y1="{sy(v):.1f}" x2="{x0}" y2="{sy(v):.1f}" stroke="{INK}"/>')
        text(x0 - 9, sy(v) + 4, f"{v:g}", anchor="end")
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 42
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 10, title, size=13)
    return sx, sy


def curve(sx, sy, f, xmax, colour, dash=None, xmin=0.0, n=50):
    pts = []
    for i in range(n + 1):
        x = xmin + (xmax - xmin) * i / n
        pts.append(f"{'M' if i == 0 else 'L'} {sx(x):.1f} {sy(f(x)):.1f}")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="2"{da}/>')


# (a) kernel
sx, sy = panel(80, 330, 40, 260, 4.0, 0.7, [0, 1, 2, 3, 4], [0, 0.2, 0.4, 0.6],
               "horizontal distance s (cm)", "K (1/cm\u00b2)", "(a) weight given to the boundary")
kern = lambda z: (lambda s: z / (2 * math.pi * (s * s + z * z) ** 1.5))
for z, colour, dash, lx, ly in ((0.5, RED, None, 0.55, 0.62), (1.0, BLUE, "7 4", 1.15, 0.2),
                                (2.0, GREEN, "2 3", 2.3, 0.075)):
    curve(sx, sy, kern(z), 4.0, colour, dash)
    text(sx(lx), sy(ly), f"z = {z:g} cm", colour, 12, "start")

# (b) on-axis potential of a disc
sx, sy = panel(450, 690, 40, 260, 5.0, 1.0, [0, 1, 2, 3, 4, 5], [0, 0.5, 1],
               "height on the axis z / a", "\u03c6 / V\u2080", "(b) disc at V\u2080 in a grounded plane")
curve(sx, sy, lambda z: 1 - z / math.sqrt(1 + z * z), 5.0, BLUE)
curve(sx, sy, lambda z: 1 / (2 * z * z), 5.0, OCHRE, "5 4", xmin=0.71)
text(sx(1.6), sy(0.62), "exact", BLUE, 12, "start")
text(sx(1.1), sy(0.93), "far field a\u00b2/(2z\u00b2)", OCHRE, 12, "start")
out.append(f'<circle cx="{sx(1):.1f}" cy="{sy(1 - 1 / math.sqrt(2)):.1f}" r="4" fill="{RED}"/>')
text(sx(1.9), sy(0.36), "z = a: 0.293", RED, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
