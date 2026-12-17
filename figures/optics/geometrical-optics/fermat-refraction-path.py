"""Fermat's principle at a flat interface between air and water.

Left: light goes from A, 1 m above the surface, to B, 1 m below it and 2 m further along. Three
trial paths cross the surface at different points x; the ray actually taken crosses at
x = 1.268 m, where the angles obey Snell's law with n = 1 and 1.33.
Right: the optical path length L(x) = n1 sqrt(a^2 + x^2) + n2 sqrt(b^2 + (d - x)^2) of every
trial path. The ray sits at the minimum, where the curve is flat.
Used by content/optics/geometrical-optics/fermats-principle.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/geometrical-optics/fermat-refraction-path.py
"""
import math
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 680, 290
A_H, B_D, D, N1, N2 = 1.0, 1.0, 2.0, 1.0, 1.33


def opl(x):
    return N1 * math.hypot(A_H, x) + N2 * math.hypot(B_D, D - x)


def ray_x():
    """Crossing point where dL/dx = 0, by bisection."""
    lo, hi = 0.0, D
    for _ in range(60):
        m = (lo + hi) / 2
        slope = N1 * m / math.hypot(A_H, m) - N2 * (D - m) / math.hypot(B_D, D - m)
        lo, hi = (m, hi) if slope < 0 else (lo, m)
    return lo


def main():
    xr = ray_x()
    # (crossing point, colour, dash, width, label) for each trial path.
    trials = [(1.0, OCHRE, "6 4", 1.4, "straight line"), (1.7, INK, "2 3", 1.4, "other path"),
              (xr, RED, "", 2.4, "ray (Snell)")]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # Left: geometry, 1 m = 100 px, surface at y = 140.
    ox, oy, s = 40, 140, 100
    px = lambda x: ox + x * s
    py = lambda y: oy - y * s
    svg.append(f'<rect x="{px(-0.2)}" y="{oy}" width="{2.6 * s}" height="{1.25 * s}" fill="{BLUE}" '
               f'fill-opacity="0.12"/><path d="M{px(-0.2)} {oy}h{2.6 * s}" stroke="{BLUE}" stroke-width="1.5"/>'
               f'<text x="{px(-0.15)}" y="{oy - 8}" font-size="11">air, n = 1</text>'
               f'<text x="{px(-0.15)}" y="{oy + 18}" font-size="11">water, n = 1.33</text>')
    for x, color, dash, width, _ in trials:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        svg.append(f'<path d="M{px(0)} {py(A_H)}L{px(x):.1f} {oy}L{px(D)} {py(-B_D)}" fill="none" '
                   f'stroke="{color}" stroke-width="{width}"{da}/>')
    svg.append(f'<path d="M{px(xr):.1f} {oy - 60}v120" stroke="{INK}" stroke-width="0.8" stroke-dasharray="3 3"/>'
               f'<text x="{px(xr) - 14:.1f}" y="{oy - 12}" text-anchor="end" font-size="11">θ₁</text>'
               f'<text x="{px(xr) + 6:.1f}" y="{oy + 42}" font-size="11">θ₂</text>')
    for (x, y, name) in [(0, A_H, "A"), (D, -B_D, "B")]:
        svg.append(f'<circle cx="{px(x)}" cy="{py(y)}" r="4"/>'
                   f'<text x="{px(x) - 10}" y="{py(y) + 4}" text-anchor="end" font-weight="bold">{name}</text>')
    # Right: L(x).
    x0, x1, y0, y1 = 380, 660, 240, 30
    lmin, lmax = 3.2, 4.0
    qx = lambda x: x0 + x / D * (x1 - x0)
    qy = lambda v: y0 - (v - lmin) / (lmax - lmin) * (y0 - y1)
    svg.append(f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>')
    for x in (0, 0.5, 1, 1.5, 2):
        svg.append(f'<path d="M{qx(x):.1f} {y0}v4" stroke="{INK}"/><text x="{qx(x):.1f}" y="{y0 + 17}" '
                   f'text-anchor="middle" font-size="11">{x:g}</text>')
    for v in (3.2, 3.4, 3.6, 3.8, 4.0):
        svg.append(f'<path d="M{x0} {qy(v):.1f}h-4" stroke="{INK}"/><text x="{x0 - 7}" y="{qy(v) + 4:.1f}" '
                   f'text-anchor="end" font-size="11">{v:.1f}</text>')
    svg.append(f'<text x="{(x0 + x1) / 2}" y="{y0 + 34}" text-anchor="middle">crossing point x (m)</text>'
               f'<text transform="translate({x0 - 42} {(y0 + y1) / 2}) rotate(-90)" text-anchor="middle">'
               f'optical path L (m)</text>')
    pts = " ".join(f"{qx(x):.1f},{qy(opl(x)):.1f}" for x in [i * 0.04 for i in range(51)])
    svg.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
    for k, (x, color, _, _, label) in enumerate(trials):
        svg.append(f'<circle cx="{qx(x):.1f}" cy="{qy(opl(x)):.1f}" r="4.5" fill="{color}"/>'
                   f'<text x="{qx(x) + (-9, 0, 0)[k]:.1f}" y="{qy(opl(x)) + (4, 22, -30)[k]:.1f}" '
                   f'text-anchor="{("end", "middle", "middle")[k]}" '
                   f'font-size="11" fill="{color}">{label}</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
