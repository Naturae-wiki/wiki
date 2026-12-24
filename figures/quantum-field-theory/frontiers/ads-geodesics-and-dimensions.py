"""Shortest paths in anti-de Sitter space, and scaling dimension against mass for d = 4.

Left: semicircles between boundary points in the metric L^2 (dz^2 + dx^2) / z^2.
Right: roots of Delta (Delta - 4) = m^2 L^2.
Used by content/quantum-field-theory/frontiers/ads-cft-correspondence.md.

Run: python figures/quantum-field-theory/frontiers/ads-geodesics-and-dimensions.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
YB = 235
out.append(f'<path d="M35 {YB}H315" stroke="{INK}" stroke-width="3"/>')
out.append(f'<path d="M45 {YB}V45M41 53L45 45L49 53" fill="none" stroke="{INK}"/>')
for r, color, dash in ((40, GREEN, "3 3"), (80, BLUE, "8 4"), (125, RED, "")):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{185 - r} {YB}A{r} {r} 0 0 1 {185 + r} {YB}" fill="none" stroke="{color}" stroke-width="2"{d}/>')
    for x in (185 - r, 185 + r):
        out.append(f'<circle cx="{x}" cy="{YB}" r="4" fill="{color}"/>')
out.append(f'<text x="38" y="38">z (deep inside)</text>')
out.append(f'<text x="185" y="{YB + 20}" text-anchor="middle">boundary z = 0, where the CFT lives</text>')
out.append(f'<text x="185" y="{YB + 42}" text-anchor="middle">length of a path = 2L ln(r / ε)</text>')

X0, X1, Y0, Y1 = 390, 645, 250, 35


def px(m):
    return X0 + (m + 5) / 12 * (X1 - X0)


def py(d):
    return Y0 - d / 5.6 * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(m):.1f} {Y0}v4" for m in range(-4, 7, 2))
           + "".join(f"M{X0} {py(k):.1f}h-4" for k in range(6)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{px(-4):.1f} {Y0}V{Y1 + 12}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{px(0):.1f} {py(4):.1f}H{X0}" fill="none" stroke="{INK}" stroke-dasharray="2 4"/>')
us = [i * 0.1 for i in range(33)]
up = " ".join(f"{px(u * u - 4):.1f},{py(2 + u):.1f}" for u in us)
lo = " ".join(f"{px(u * u - 4):.1f},{py(2 - u):.1f}" for u in us if u <= 2)
out.append(f'<polyline points="{up}" fill="none" stroke="{RED}" stroke-width="2.2"/>')
out.append(f'<polyline points="{lo}" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="7 4"/>')
out.append(f'<circle cx="{px(0):.1f}" cy="{py(4):.1f}" r="4.5" fill="{RED}"/>')
out.append(f'<rect x="{px(-4) - 4:.1f}" y="{py(2) - 4:.1f}" width="8" height="8" fill="{INK}"/>')
out.append('<g text-anchor="middle">')
for m in range(-4, 7, 2):
    out.append(f'<text x="{px(m):.1f}" y="{Y0 + 18}">{str(m).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 38}">m²L²</text>')
out.append(f'<text transform="translate(358 {(Y0 + Y1) / 2}) rotate(-90)">scaling dimension Δ</text></g>')
for k in range(6):
    out.append(f'<text x="{X0 - 8}" y="{py(k) + 4:.1f}" text-anchor="end">{k}</text>')
out.append(f'<text x="{px(0) + 8:.1f}" y="{py(4) + 16:.1f}">massless: Δ = 4</text>')
out.append(f'<text x="{px(-4) + 10:.1f}" y="{py(2) + 4:.1f}">bound: Δ = 2</text>')
out.append(f'<text x="{px(-1) + 14:.1f}" y="{py(0.75):.1f}" fill="{BLUE}">smaller root 4 − Δ</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
