"""Stages of an inertial-confinement implosion, and the burned fraction of the fuel.

Left: four stages of a capsule, not to scale. Right: burned fraction of an equimolar
deuterium-tritium sphere, f = x / (x + H_B) with x = rho R, for two burn temperatures.
H_B = 8 m c_s / <sigma v> uses the Bosch-Hale reactivity and the isothermal speed of sound.
Used by content/plasma-physics/fusion-and-space-plasmas/inertial-confinement-fusion.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/fusion-and-space-plasmas/implosion-and-burn-fraction.py
"""
from math import cos, exp, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 350
KEV, MBAR = 1.602177e-16, 2.5145 * 1.66054e-27  # J; mean ion mass of D-T, kg


def reactivity(t):
    """Bosch-Hale (1992) fit for D-T, m^3/s, with t in keV."""
    c = (1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2, -1.0675e-4, 1.366e-5)
    th = t / (1 - t * (c[1] + t * (c[3] + t * c[5])) / (1 + t * (c[2] + t * (c[4] + t * c[6]))))
    xi = (34.3827 ** 2 / (4 * th)) ** (1 / 3)
    return 1e-6 * c[0] * th * sqrt(xi / (1124656 * t ** 3)) * exp(-3 * xi)


def h_b(t):
    """Burn parameter in g/cm^2 (1 g/cm^2 = 10 kg/m^2)."""
    return 8 * MBAR * sqrt(2 * t * KEV / MBAR) / reactivity(t) / 10


def arrows(cx, cy, r0, r1, n, color, w=1.6, off=0.0):
    """n radial arrows from radius r0 to r1."""
    d = ""
    for i in range(n):
        a = 2 * pi * i / n + off
        u, v = cos(a), sin(a)
        s = 1 if r1 > r0 else -1
        x, y = cx + r1 * u, cy + r1 * v
        d += f"M{cx + r0 * u:.1f} {cy + r0 * v:.1f}L{x:.1f} {y:.1f}"
        for k in (1, -1):
            d += f"M{x:.1f} {y:.1f}l{-s * 5 * u - k * 3 * v:.1f} {-s * 5 * v + k * 3 * u:.1f}"
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"/>'


def circ(cx, cy, r, fill="none", stroke=INK, w=1.2, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
    c = [(85, 78), (240, 78), (85, 246), (240, 246)]
    # 1 heating of the surface
    x, y = c[0]
    o += [circ(x, y, 42, "#e3ddd2"), circ(x, y, 34, "#a9c0cf"), circ(x, y, 27, "#fff"),
          arrows(x, y, 66, 47, 12, OCHRE, 2)]
    # 2 implosion: ablated gas out, shell in
    x, y = c[1]
    o += [circ(x, y, 27, "#a9c0cf"), circ(x, y, 18, "#fff"),
          arrows(x, y, 34, 62, 12, OCHRE, 1.3), arrows(x, y, 17, 7, 6, BLUE, 1.6)]
    # 3 stagnation: hot spot in dense shell
    x, y = c[2]
    o += [circ(x, y, 19, "#2F5D7C"), circ(x, y, 9, "#f0c9a0", RED, 1.5),
          f'<path d="M{x + 7} {y - 6}L{x + 30} {y - 34}" stroke="{INK}"/>',
          f'<text x="{x + 8}" y="{y - 40}">hot spot</text>',
          f'<path d="M{x - 15} {y + 11}L{x - 30} {y + 30}" stroke="{INK}"/>',
          f'<text x="{x - 76}" y="{y + 44}">dense, cold fuel</text>']
    # 4 burn and disassembly
    x, y = c[3]
    o += [circ(x, y, 30, "#f0c9a0", RED, 1.5), circ(x, y, 18, "none", RED, 1.2, 'stroke-dasharray="4 3"'),
          arrows(x, y, 9, 27, 8, RED, 1.6), arrows(x, y, 34, 52, 8, INK, 1.3, pi / 8)]
    for (x, y), t in zip(c, ("1  heating", "2  implosion", "3  stagnation", "4  burn")):
        o.append(f'<text x="{x}" y="{y + 88}" text-anchor="middle">{t}</text>')
    # Right: burned fraction
    x0, x1, y0, y1 = 390, 640, 290, 36
    X = lambda v: x0 + (log10(v) + 1) / 2.3 * (x1 - x0)
    Y = lambda f: y0 - f / 0.8 * (y0 - y1)
    o.append(f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" stroke="{INK}"/>')
    for v in (0.1, 0.3, 1, 3, 10):
        o.append(f'<path d="M{X(v):.1f} {y0}v4" stroke="{INK}"/><text x="{X(v):.1f}" y="{y0 + 18}" text-anchor="middle">{v:g}</text>')
    for f in (0, .2, .4, .6, .8):
        o.append(f'<path d="M{x0} {Y(f):.1f}h-4" stroke="{INK}"/><text x="{x0 - 8}" y="{Y(f) + 4:.1f}" text-anchor="end">{f:g}</text>')
    for t, col, dash in ((30, RED, ""), (10, BLUE, ' stroke-dasharray="7 4"')):
        hb = h_b(t)
        vs = [10 ** (-1 + 2.3 * i / 50) for i in range(51)]
        pts = " ".join(f"{X(v):.1f},{Y(v / (v + hb)):.1f}" for v in vs)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"{dash}/>')
    f3 = 3 / (3 + h_b(30))
    o.append(f'<path d="M{X(3):.1f} {y0}V{Y(f3):.1f}H{x0}" fill="none" stroke="{INK}" stroke-width=".8" stroke-dasharray="2 3"/>')
    o.append(f'<circle cx="{X(3):.1f}" cy="{Y(f3):.1f}" r="4" fill="{RED}"/>')
    o.append(f'<text x="{X(8) - 12:.0f}" y="{Y(.62):.0f}" text-anchor="end" fill="{RED}">burning at 30 keV</text>')
    o.append(f'<text x="{x1}" y="{Y(.09):.0f}" text-anchor="end" fill="{BLUE}">10 keV</text>')
    o.append(f'<text x="{(x0 + x1) / 2}" y="{y0 + 42}" text-anchor="middle">density × radius (g/cm²)</text>')
    o.append(f'<text x="{x0 - 34}" y="20">fraction of the fuel burned</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("H_B (g/cm2):", {t: round(h_b(t), 2) for t in (10, 20, 30, 50)}, "f(3, 30 keV) =", round(f3, 3))


if __name__ == "__main__":
    main()
