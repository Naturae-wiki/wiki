"""Landau free energy as a function of the order parameter m, at zero field.

Left: continuous transition, f = (1/2)(T/Tc - 1) m^2 + m^4/12 in units of k_B Tc (coefficients of
the mean-field Ising model). Right: first-order transition, f = A m^2/2 - m^4/4 + m^6/6 with
A = 1/4 (limit of metastability of the ordered phase), 3/16 (coexistence) and 0.12.
Used by content/statistical-mechanics/critical-phenomena/landau-theory.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/critical-phenomena/landau-free-energy.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 300
Y0, Y1 = 250, 40
M = 1.2
PLOTS = [  # left edge, lowest and highest f, tick step, curves (function, colour, dash, minima)
    (62, -0.045, 0.09, 0.03, [
        (lambda m: 0.1 * m * m + m ** 4 / 12, GREEN, "2 4", [0]),
        (lambda m: m ** 4 / 12, RED, "7 4", [0]),
        (lambda m: -0.1 * m * m + m ** 4 / 12, BLUE, "", [-sqrt(.6), sqrt(.6)])]),
    (402, -0.03, 0.06, 0.02, [
        (lambda m: m * m / 8 - m ** 4 / 4 + m ** 6 / 6, GREEN, "2 4", [0]),
        (lambda m: 3 * m * m / 32 - m ** 4 / 4 + m ** 6 / 6, RED, "7 4", [-sqrt(.75), 0, sqrt(.75)]),
        (lambda m: .06 * m * m - m ** 4 / 4 + m ** 6 / 6, BLUE, "",
         [-sqrt((1 + sqrt(.52)) / 2), sqrt((1 + sqrt(.52)) / 2)])]),
]
WIDTH = 262


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for n, (x0, lo, hi, step, curves) in enumerate(PLOTS):
    def x(m):
        return x0 + (m + M) / (2 * M) * WIDTH

    def y(f):
        return Y0 - (f - lo) / (hi - lo) * (Y0 - Y1)

    ticks = [k * step for k in range(-3, 9) if lo <= k * step <= hi + 1e-9]
    path = f"M{x0} {Y1}V{Y0}H{x0 + WIDTH}" + "".join(f"M{x(m):.1f} {Y0}v4" for m in (-1, 0, 1))
    path += "".join(f"M{x0} {y(f):.1f}h-4" for f in ticks)
    out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
    out.append(f'<path d="M{x0} {y(0):.1f}h{WIDTH}" stroke="{INK}" stroke-width=".6" opacity=".5"/>')
    for f, color, dash, minima in curves:
        pts = [(m, f(m)) for m in (i / 40 * M for i in range(-40, 41)) if f(m) <= hi]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        line = " ".join(f"{x(a):.1f},{y(b):.1f}" for a, b in pts)
        out.append(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="2"{d}/>')
        for m in minima:
            out.append(f'<circle cx="{x(m):.1f}" cy="{y(f(m)):.1f}" r="4" fill="{color}"/>')
    out.append('<g text-anchor="middle">')
    for m in (-1, 0, 1):
        out.append(f'<text x="{x(m):.1f}" y="{Y0 + 17}">{str(m).replace("-", "−")}</text>')
    out.append(f'<text x="{x(0):.1f}" y="{Y0 + 38}">order parameter m</text>')
    title = ("continuous transition", "first-order transition")[n]
    out.append(f'<text x="{x(0):.1f}" y="14" font-weight="bold">{title}</text></g>')
    out.append('<g text-anchor="end">')
    for f in ticks:
        t = "0" if abs(f) < 1e-9 else f"{f:.2f}".replace("-", "−")
        out.append(f'<text x="{x0 - 7}" y="{y(f) + 4:.1f}">{t}</text>')
    out.append("</g>")
    sub = f'T<tspan dy="3" font-size="9">{"c" if n == 0 else "*"}</tspan>'
    names = ((f"T = 1.2 {sub}", f"T = {sub}", f"T = 0.8 {sub}") if n == 0 else
             ("metastable limit", f"coexistence, T = {sub}", f"T &lt; {sub}"))
    for k, ((_, color, dash, _), name) in enumerate(zip(curves, names)):
        yy, lx = Y1 + 8 + 17 * k, x(-0.45)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<path d="M{lx:.1f} {yy - 4}h24" stroke="{color}" stroke-width="2"{d}/>'
                   f'<text x="{lx + 30:.1f}" y="{yy}" fill="{color}">{name}</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2 + 105}) rotate(-90)">'
           f'free energy f − f(0), in units of kT'
           f'<tspan dy="3" font-size="9">c</tspan></text>')
out.append(f'<text transform="translate(352 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
           f'f − f(0), arbitrary units</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
