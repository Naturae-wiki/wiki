"""Edge field of a parallel-plate capacitor, and capacitance of concentric spheres against the gap.

Left: Maxwell's conformal map z = d/(2 pi) (1 + w + exp(w)), with w = u + iv, takes the strip
|v| < pi to the space around two half-infinite plates at y = +-d/2, x < 0. Curves of constant u
are field lines, curves of constant v are equipotentials.
Right: C/(4 pi eps0 a) = 1 + a/g for spheres of radii a and a + g, with its two limits
a/g (parallel plates) and 1 (isolated sphere).
Used by content/electromagnetism/electrostatics-in-vacuum/capacitance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electrostatics-in-vacuum/capacitor-edge-and-spheres.py
"""
from cmath import exp
from math import hypot, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
GAP = 96                         # distance between the plates, pixels
EX, EY = 205, 150                # pixel of the point midway between the two edges
LEFT, RIGHT, TOP, BOTTOM = 8, 340, 8, 292


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def pixel(u, v):
    """Image of w = u + iv, in pixels; v = pi is the upper plate."""
    w = complex(u, v)
    z = (1 + w + exp(w)) / (2 * pi)
    return EX + GAP * z.real, EY - GAP * z.imag


def poly(pts, style):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" {style}/>'


def u_at(x):
    """u of the field line that crosses the mid-plane v = 0 at x (in units of the gap)."""
    lo, hi = -40.0, 5.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (1 + mid + exp(mid).real) / (2 * pi) < x else (lo, mid)
    return lo


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<clipPath id="p"><rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}"/></clipPath>',
       '<g clip-path="url(#p)">']
for i in range(-9, 6):
    u = u_at(0.2 * i + 0.1)
    n = 40 if u > -1 else 16
    pts = [pixel(u, pi * (1 - 2 * j / n)) for j in range(n + 1)]
    out.append(poly(pts, f'stroke="{BLUE}" stroke-width="1.5"'))
    x, y = pixel(u, 0)
    out.append(f'<polygon points="{x:.1f},{y + 6:.1f} {x - 4:.1f},{y - 4:.1f} {x + 4:.1f},{y - 4:.1f}" fill="{BLUE}"/>')
for v in (-pi / 2, pi / 2):
    pts = [pixel(-14 + 0.25 * j, v) for j in range(71)]
    out.append(poly(pts[:44:6] + pts[44:], f'stroke="{INK}" stroke-width="1" stroke-dasharray="5 4"'))
out.append("</g>")
for s, color, q in ((1, RED, "+Q"), (-1, BLUE, "−Q")):
    y = EY - s * GAP / 2
    out.append(f'<path d="M{LEFT} {y}H{EX}" stroke="{color}" stroke-width="6"/>')
    out.append(text(24, y - 12 if s > 0 else y + 22, q, color))
out.append(text(174, 318, "edge of two plates; dashed: equipotentials"))

# --- Right: concentric spheres ---
X0, X1, YB, YT = 414, 644, 272, 20
GMAX, CMAX = 4.0, 5.0


def px(g):
    return X0 + g / GMAX * (X1 - X0)


def py(c):
    return YB - c / CMAX * (YB - YT)


def curve(f, first):
    return [(px(g), py(f(g))) for g in (first * (GMAX / first) ** (i / 40) for i in range(41))]


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(g):.1f} {YB}v4" for g in range(5))
           + "".join(f"M{X0} {py(c):.1f}h-4" for c in range(6)) + f'" fill="none" stroke="{INK}"/>')
out.append(poly([(X0, py(1)), (X1, py(1))], f'stroke="{INK}" stroke-width="2" stroke-dasharray="2 4"'))
out.append(poly(curve(lambda g: 1 / g, 1 / CMAX), f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"'))
out.append(poly(curve(lambda g: 1 + 1 / g, 1 / (CMAX - 1)), f'stroke="{RED}" stroke-width="2.4"'))
out.append(text(px(0.75), py(2.55), "two spheres: 1 + a/g", RED, "start"))
out.append(text(px(0.95), py(0.13), "plates: a/g", BLUE, "start"))
out.append(text(px(2.15), py(0.72), "isolated sphere", anchor="start"))
for g in range(5):
    out.append(text(px(g), YB + 18, str(g)))
for c in range(6):
    out.append(text(X0 - 8, py(c) + 4.5, str(c), anchor="end"))
out.append(text((X0 + X1) / 2, YB + 40, "gap over inner radius, g / a"))
out.append(f'<text transform="translate(378 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'capacitance C / (4πε₀a)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
