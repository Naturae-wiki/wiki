"""What the Runge-Lenz vector does, classically and in the hydrogen shell n = 3.

Left: three Kepler ellipses with the same energy (same major axis) and eccentricities 0, 0.6 and 0.9;
the triangle on each marks the perihelion, towards which the vector A points. Right: the nine states
of n = 3 labelled by the eigenvalues mM, mN = -1, 0, 1 of M_z and N_z, plotted against
m = mM + mN and q = mM - mN, with the values of l that share each column m.
Used by content/quantum-mechanics/symmetries/hydrogen-so4-symmetry.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/symmetries/hydrogen-so4-multiplet.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
FX, FY, A = 210, 158, 82            # force centre and semi-major axis, in pixels
GX, GY, S = 490, 145, 48            # origin and unit of the right plot


def ellipse(e):
    """Orbit with the focus at the force centre and the perihelion on the right."""
    pts = []
    for i in range(73):
        u = 2 * pi * i / 72         # eccentric anomaly
        pts.append(f"{FX + A * (cos(u) - e):.1f},{FY - A * sqrt(1 - e * e) * sin(u):.1f}")
    return " ".join(pts)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']
for k, (e, color, dash) in enumerate(((0, INK, "2 3"), (0.6, BLUE, "8 4"), (0.9, RED, ""))):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{ellipse(e)}" fill="none" stroke="{color}" stroke-width="2"{d}/>')
    if e:
        x = FX + A * (1 - e)
        out.append(f'<polygon points="{x:.1f},{FY - 6} {x - 5:.1f},{FY + 4} {x + 5:.1f},{FY + 4}" fill="{color}"/>')
    y = 272 + 16 * k
    out.append(f'<path d="M92 {y}h34" stroke="{color}" stroke-width="2"{d}/>'
               f'<text x="134" y="{y + 4}">{it("e")} = {e:g}, {it("L")} = {sqrt(1 - e * e):.2g} {it("L")}<tspan '
               f'font-size="9" dy="3">max</tspan></text>')
out.append(f'<circle cx="{FX}" cy="{FY}" r="4"/>'
           f'<text x="150" y="18" text-anchor="middle">classical orbits of equal energy</text>')
# --- right ---
out.append(f'<text x="{GX - 78}" y="18">the nine states of {it("n")} = 3</text>'
           f'<path d="M{GX - 2.5 * S} {GY}H{GX + 2.5 * S}M{GX} {GY - 2.35 * S}V{GY + 2.35 * S}" stroke="{INK}" stroke-width="0.7"/>')
out.append(f'<path d="M{GX - 2 * S} {GY}l{2 * S} {-2 * S}l{2 * S} {2 * S}l{-2 * S} {2 * S}z'
           f'M{GX - S} {GY - S}l{2 * S} {2 * S}M{GX - S} {GY + S}l{2 * S} {-2 * S}" fill="none" stroke="{BLUE}" stroke-dasharray="4 4"/>')
out.append(f'<g fill="{RED}">' + "".join(
    f'<circle cx="{GX + S * (a + b)}" cy="{GY - S * (a - b)}" r="6"/>' for a in (-1, 0, 1) for b in (-1, 0, 1)) + "</g>")
out.append(f'<text x="{GX + 2.5 * S + 5}" y="{GY + 4}">{it("m")}</text><text x="{GX + 9}" y="{GY - 2.35 * S + 6}">{it("q")}</text>')
out.append('<g text-anchor="middle">')
for m, ls in ((-2, "d"), (-1, "p, d"), (0, "s, p, d"), (1, "p, d"), (2, "d")):
    out.append(f'<text x="{GX + S * m}" y="284">{str(m).replace("-", "−")}</text><text x="{GX + S * m}" y="304">{ls}</text>')
out.append(f'</g><text x="{GX - 2.5 * S - 8}" y="284" text-anchor="end">{it("m")} =</text>'
           f'<text x="{GX - 2.5 * S - 8}" y="304" text-anchor="end">{it("ℓ")}:</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
