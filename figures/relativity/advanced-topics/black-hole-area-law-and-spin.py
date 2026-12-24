"""Area law of black holes. Left: for two holes without spin the irreducible mass after a merger is at
least the hypotenuse of a triangle with the initial masses as legs (36 and 29 solar masses, final mass
62 with spin 0.67). Right: irreducible mass and surface gravity against spin, at fixed mass.
Used by content/relativity/advanced-topics/black-hole-thermodynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/advanced-topics/black-hole-area-law-and-spin.py
"""
from math import hypot, sqrt
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 330
M1, M2, MF, SPIN = 36.0, 29.0, 62.0, 0.67


def m_irr(s):
    """Irreducible mass over mass, for spin s = cJ/GM^2."""
    return sqrt((1 + sqrt(1 - s * s)) / 2)


def kappa(s):
    """Surface gravity over its value without spin."""
    q = sqrt(1 - s * s)
    return 2 * q / (1 + q)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    return f'<tspan dy="4" font-size="10">{s}</tspan><tspan dy="-4">&#8203;</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: triangle and bar, same scale ---
K = 4.0                                  # pixels per solar mass
x0, y0 = 60, 190
out.append(f'<path d="M{x0} {y0}h{M1 * K:.0f}L{x0} {y0 - M2 * K:.0f}Z" fill="{BLUE}" fill-opacity="0.1" '
           f'stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<path d="M{x0 + M1 * K:.0f} {y0}L{x0} {y0 - M2 * K:.0f}" stroke="{RED}" stroke-width="3"/>')
out.append(f'<path d="M{x0} {y0 - 10}h10v10" fill="none" stroke="{INK}"/>')
out.append(f'<text x="{x0 + M1 * K / 2:.0f}" y="{y0 + 18}" text-anchor="middle">first mass, 36</text>')
out.append(f'<text transform="translate({x0 - 10} {y0 - M2 * K / 2:.0f}) rotate(-90)" '
           f'text-anchor="middle">second, 29</text>')
low = hypot(M1, M2)
out.append(f'<text x="{x0 + M1 * K / 2 + 14:.0f}" y="{y0 - M2 * K / 2 - 10:.0f}" fill="{RED}">'
           f'least final value: {low:.1f}</text>')
out.append(f'<text x="20" y="20">Merger (in solar masses)</text>')
bx, by = 20, 258
irr = MF * m_irr(SPIN)
total = M1 + M2
out.append(f'<rect x="{bx}" y="{by}" width="{total * K:.0f}" height="14" fill="none" stroke="{INK}"/>')
out.append(f'<rect x="{bx}" y="{by}" width="{irr * K:.1f}" height="14" fill="{BLUE}" fill-opacity="0.45"/>')
out.append(f'<path d="M{bx + low * K:.1f} {by - 8}v30" stroke="{RED}" stroke-width="3"/>')
out.append(f'<g text-anchor="middle"><text x="{bx + low * K:.0f}" y="{by - 13}" fill="{RED}">{low:.1f}</text>'
           f'<text x="{bx + irr * K:.0f}" y="{by + 30}">{irr:.0f}</text>'
           f'<text x="{bx + total * K:.0f}" y="{by - 13}">{total:.0f}</text></g>')
out.append(f'<text x="{bx}" y="{by + 52}">shaded: final irreducible mass</text>')

# --- Right: spin dependence ---
X0, X1, Y0, Y1 = 390, 640, 270, 40


def px(s):
    return X0 + s * (X1 - X0)


def py(v):
    return Y0 - v * (Y0 - Y1)


ss = [1 - (1 - i / 50) ** 2 for i in range(51)]
irrs = " ".join(f"{px(s):.1f},{py(m_irr(s)):.1f}" for s in ss)
kaps = " ".join(f"{px(s):.1f},{py(kappa(s)):.1f}" for s in ss)
out.append(f'<polygon points="{irrs} {px(1):.1f},{py(1):.1f}" fill="{OCHRE}" fill-opacity="0.3"/>')
out.append(f'<path d="M{px(0)} {py(1):.0f}H{px(1)}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<g fill="none" stroke-width="2.2"><polyline points="{irrs}" stroke="{BLUE}"/>'
           f'<polyline points="{kaps}" stroke="{RED}" stroke-dasharray="7 4"/></g>')
out.append(f'<path d="M{X0} {Y1 - 8}V{Y0}H{X1 + 6}'
           + "".join(f"M{X0} {py(v):.0f}h-4" for v in (0, .5, 1))
           + "".join(f"M{px(v):.0f} {Y0}v4" for v in (0, .5, 1)) + f'" fill="none" stroke="{INK}"/>')
for v in ("0", "0.5", "1"):
    out.append(f'<text x="{X0 - 8}" y="{py(float(v)) + 4:.0f}" text-anchor="end">{v}</text>'
               f'<text x="{px(float(v)):.0f}" y="{Y0 + 18}" text-anchor="middle">{v}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 40}" text-anchor="middle">spin cJ / GM²</text>')
out.append(f'<text x="{px(0.06):.0f}" y="{py(0.83):.0f}" fill="{BLUE}">{it("M")}{sub("irr")} / {it("M")}</text>')
out.append(f'<text x="{px(0.36):.0f}" y="{py(0.5):.0f}" fill="{RED}">{it("κ")} / {it("κ")}(no spin)</text>')
out.append(f'<text x="{X1}" y="20" text-anchor="end">Hole of fixed mass {it("M")}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
