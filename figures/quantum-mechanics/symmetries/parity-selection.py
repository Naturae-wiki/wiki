"""Parity of the states of a box centred on the origin, and the dipole selection rule.

Left: the three lowest wave functions, even, odd, even. Right: the integrands phi1 x phi2 (even,
the areas add) and phi1 x phi3 (odd, the areas cancel).
Used by content/quantum-mechanics/symmetries/parity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/symmetries/parity-selection.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
N = 40
SUB = {1: "₁", 2: "₂", 3: "₃"}


def phi(n, x):
    """Normalized states of a box of width 1 centred on 0."""
    return sqrt(2) * (cos(n * pi * x) if n % 2 else sin(n * pi * x))


def lx(x):
    return 140 + 200 * x


def rx(x):
    return 520 + 220 * x


XS = [-0.5 + i / N for i in range(N + 1)]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<path d="M{lx(-.5)} 30V276M{lx(.5)} 30V276" stroke="{INK}" stroke-width="3"/>')
o.append(f'<path d="M{lx(0)} 30V276M{rx(0)} 30V276" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>')
for n, y0, col, dash, name in ((3, 72, GREEN, "2 3", "even, +1"), (2, 152, RED, "7 3", "odd, −1"),
                               (1, 238, BLUE, "", "even, +1")):
    pts = " ".join(f"{lx(x):.1f},{y0 - 22 * phi(n, x):.1f}" for x in XS)
    o.append(f'<path d="M{lx(-.5)} {y0}H{lx(.5)}" stroke="{INK}" stroke-width="0.7"/>')
    o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"'
             + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    o.append(f'<text x="{lx(.5) + 10}" y="{y0 - 3}" fill="{col}">φ{SUB[n]}</text>'
             f'<text x="{lx(.5) + 10}" y="{y0 + 14}" fill="{col}">{name}</text>')
o.append('<text x="140" y="18" text-anchor="middle">states of a centred box</text>')
o.append('<text x="520" y="18" text-anchor="middle">integrands of the matrix elements of '
         'x</text>')
for n, y0, col, note in ((2, 112, RED, "same sign on both sides: areas add"),
                         (3, 212, GREEN, "opposite signs: areas cancel")):
    f = [phi(1, x) * x * phi(n, x) for x in XS]
    pts = " ".join(f"{rx(x):.1f},{y0 - 95 * v:.1f}" for x, v in zip(XS, f))
    o.append(f'<polygon points="{pts}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="2"/>')
    o.append(f'<path d="M{rx(-.5)} {y0}H{rx(.5)}" stroke="{INK}" stroke-width="0.8"/>')
    o.append(f'<text x="{rx(-.5) - 8}" y="{y0 + 4}" text-anchor="end" fill="{col}">'
             f'φ₁xφ{SUB[n]}</text>')
    o.append(f'<rect x="405" y="{y0 + 35}" width="230" height="17" fill="white"/>'
             f'<text x="520" y="{y0 + 48}" text-anchor="middle">{note}</text>')
o.append(f'<text x="{lx(0)}" y="294" text-anchor="middle">x = 0</text>')
o.append(f'<text x="{rx(0)}" y="294" text-anchor="middle">x = 0</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
