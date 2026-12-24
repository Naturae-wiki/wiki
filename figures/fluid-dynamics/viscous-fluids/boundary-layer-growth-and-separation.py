"""Boundary layers: growth along a flat plate, and separation where the pressure rises.

Left: Blasius velocity profiles, from a numerical solution of f''' + f f''/2 = 0, at three
stations of a plate, and the edge of the layer (99 per cent of the stream speed), which grows as
the square root of the distance. Right: model profiles (Pohlhausen's quartic polynomials, with
Lambda = 0, -12, -24) before, at and after the point where the friction at the wall vanishes.
Used by content/fluid-dynamics/viscous-fluids/boundary-layer.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
DS = 0.02


def blasius(curvature=0.332057, s_max=9.0):
    """f'(s) on a grid of step DS, by the midpoint rule from the wall."""
    f, g, h, out = 0.0, 0.0, curvature, [0.0]
    for _ in range(int(s_max / DS)):
        fm, gm, hm = f + g * DS / 2, g + h * DS / 2, h - f * h * DS / 4
        f, g, h = f + gm * DS, g + hm * DS, h - fm * hm * DS / 2
        out.append(g)
    return out


U = blasius()
S99 = next(i for i, u in enumerate(U) if u >= .99) * DS


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def harrow(x0, x1, y, color, width=1.5, s=7):
    d = 1 if x1 > x0 else -1
    if abs(x1 - x0) < s + 1:
        return ""
    return (f'<path d="M{x0:.1f} {y:.1f}H{x1 - d * s:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x1:.1f},{y:.1f} {x1 - d * s:.1f},{y - .4 * s:.1f} '
            f'{x1 - d * s:.1f},{y + .4 * s:.1f}" fill="{color}"/>')


def profile(x, wall, speed, top, scale, steps):
    """Velocity profile: speed(z) for heights z in pixels up to top, drawn from column x."""
    pts = " ".join(f"{x + scale * speed(i * top / 24):.1f},{wall - i * top / 24:.1f}" for i in range(25))
    s = [f'<path d="M{x} {wall}V{wall - top}" stroke="{INK}" stroke-width=".8"/>',
         f'<polyline points="{pts}" stroke="{RED}" stroke-width="2"/>']
    s += [harrow(x, x + scale * speed(z), wall - z, RED) for z in steps]
    return "".join(s)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none">']

# --- Left: flat plate ---
XL, WALL, LEN = 50, 236, 280
EDGE = 104                                  # pixels of the 99% thickness at the end of the plate


def delta(x):
    return EDGE * sqrt((x - XL) / LEN)


out.append(text(185, 20, "Along a flat plate"))
for z in (20, 60, 100, 140):
    out.append(harrow(8, 40, WALL - z, BLUE, 1.6, 8))
out.append(text(24, WALL - 154, "U", BLUE))
edge = " ".join(f"{XL + LEN * (i / 30) ** 2:.1f},{WALL - EDGE * i / 30:.1f}" for i in range(31))
out.append(f'<polyline points="{edge}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
for x in (90, 170, 262):
    d = delta(x)
    n = 3 if d < 50 else 5
    out.append(profile(x, WALL, lambda z, d=d: U[min(int(z / d * S99 / DS), len(U) - 1)], d * 1.25, 46,
                       [d * 1.2 * k / n for k in range(1, n + 1)]))
out.append(f'<path d="M{XL} {WALL + 2}H{XL + LEN}" stroke="{INK}" stroke-width="4"/>')
out.append(text(200, 108, "edge of the layer", BLUE, "end"))
out.append(harrow(XL, XL + 90, WALL + 22, INK, 1) + text(XL + 98, WALL + 27, "x", INK, "start"))
out.append(text(190, 290, "thickness grows as √x"))

# --- Right: separation ---
XR = 372
out.append(text(515, 20, "Where the pressure rises"))


def quartic(q, lam):
    q = min(q, 1.0)
    return 2 * q - 2 * q ** 3 + q ** 4 + lam / 6 * q * (1 - q) ** 3


for x, lam, d, name in ((384, 0, 70, "attached"), (474, -12, 100, "separation"), (572, -24, 138, "reversed")):
    out.append(profile(x, WALL, lambda z, d=d, lam=lam: quartic(z / d, lam), d * 1.12, 58,
                       [d * q for q in (.14, .36, .58, .8, 1.02)]))
    out.append(text(x + 22, WALL + 22, name))
out.append(f'<path d="M{XR} {WALL + 2}H650" stroke="{INK}" stroke-width="4"/>')
out.append(f'<path d="M{384 - 12} {WALL - 66}C430 {WALL - 82} 500 {WALL - 108} 650 {WALL - 154}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(harrow(420, 600, 52, INK, 1.2) + text(510, 44, "pressure increases"))
out.append(text(515, 290, "wall friction: forward, zero, backward"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
