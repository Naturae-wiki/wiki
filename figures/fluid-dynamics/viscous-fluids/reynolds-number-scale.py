"""Reynolds numbers of some flows, on a logarithmic scale.

Each value is computed as U L / nu from the typical speed, length and kinematic viscosity in the
list below (orders of magnitude). The bar marks the range where flow in a pipe usually changes
from smooth to turbulent, Re from 2000 to 4000 based on the diameter.
Used by content/fluid-dynamics/viscous-fluids/reynolds-number.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/viscous-fluids/reynolds-number-scale.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py


def text(x, y, s, color=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def line(pts, color=INK, w=1.5, dash=""):
    """Open polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}/>'


def area(pts, color, opacity=0.2, stroke="none"):
    """Filled polygon."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{color}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Arrow from (x0, y0) to (x1, y1) with a filled head at the end."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    head = [(x1, y1), (bx - 3.5 * uy, by + 3.5 * ux), (bx + 3.5 * uy, by - 3.5 * ux)]
    return line([(x0, y0), (bx, by)], color, w, dash) + area(head, color, 1)


def write(parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" stroke-linejoin="round">\n')
    Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


W, H = 660, 370
WATER, AIR = 1.0e-6, 1.5e-5             # kinematic viscosity at 20 C, m^2/s
FLOWS = [                               # name, speed (m/s), length (m), kinematic viscosity
    ("swimming bacterium", 3e-5, 1e-6, WATER, "30 µm/s, 1 µm"),
    ("fog droplet", 1.2e-2, 2e-5, AIR, "12 mm/s, 20 µm"),
    ("oil in a pipe", 1.0, 0.02, 1e-4, "1 m/s, 2 cm"),
    ("water in a garden hose", 1.06, 0.019, WATER, "1.1 m/s, 1.9 cm"),
    ("human swimmer", 1.0, 2.0, WATER, "1 m/s, 2 m"),
    ("fast car", 30.0, 4.0, AIR, "30 m/s, 4 m"),
    ("large ship", 8.0, 300.0, WATER, "8 m/s, 300 m"),
]
X0, X1, LO, HI = 40, 630, -5, 10
T, B = 62, 318


def px(re):
    return X0 + (X1 - X0) * (log10(re) - LO) / (HI - LO)


out = [area([(X0, T - 22), (px(1), T - 22), (px(1), B), (X0, B)], OCHRE, 0.18)]
out.append(area([(px(1), T - 22), (X1, T - 22), (X1, B), (px(1), B)], BLUE, 0.10))
out.append(area([(px(2000), T - 22), (px(4000), T - 22), (px(4000), B), (px(2000), B)], RED, 0.45))
out.append(text((X0 + px(1)) / 2, 24, "friction dominates", OCHRE) + text((px(1) + X1) / 2, 24, "inertia dominates", BLUE))
out.append(line([(X0, B), (X1, B)], INK, 1.3) + line([(px(1), T - 22), (px(1), B)], INK, 1.2, "5 4"))
for e in range(LO, HI + 1):
    x = px(10.0 ** e)
    out.append(line([(x, B), (x, B + 5)], INK, 1.2))
    if e % 2 == 0:
        lab = "1" if e == 0 else f'10<tspan dy="-5" font-size="10">{str(e).replace("-", "−")}</tspan>'
        out.append(text(x, B + 21, lab))
out.append(text(335, B + 42, "Reynolds number UL/ν"))
for k, (name, u, l, nu, how) in enumerate(FLOWS):
    re = u * l / nu
    x, y = px(re), T + 8 + 36 * k
    out.append(f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{INK}"/>')
    left = name[:3] in ("fog", "oil", "lar")
    a, dx = ("end", -11) if left else ("start", 11)
    out.append(text(x + dx, y - 1, name, INK, a) + text(x + dx, y + 14, how, INK, a, 12))
out.append(text(px(4000) + 8, T + 8, "pipes: smooth", RED, "start") + text(px(4000) + 8, T + 23, "to turbulent", RED, "start"))
write(out)
