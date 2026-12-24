"""Pressure in a silo full of grain: the Janssen effect.

Left: a vertical cylinder of diameter D filled with grain, with one thin slice and the forces
on it (weight, the vertical stress above and below, wall friction acting upwards).
Right: vertical pressure against depth for the page's worked example (D = 4 m, wall friction
coefficient mu = 0.4, stress ratio K = 0.5, bulk density 800 kg/m^3). Janssen's law
p = rho g lambda (1 - exp(-z/lambda)), with lambda = D / (4 mu K) = 5 m, saturates at about
39 kPa, while a liquid of the same density would follow the straight line p = rho g z.
Used by content/condensed-matter-physics/soft-matter/granular-matter.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/soft-matter/janssen-silo-pressure.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
RHO, G, D, MU, K = 800.0, 9.81, 4.0, 0.4, 0.5
LAM = D / (4 * MU * K)          # decay length, m
P_INF = RHO * G * LAM           # saturation pressure, Pa
Z_MAX, P_MAX = 20.0, 80e3       # plotted ranges


def janssen(z):
    return P_INF * (1 - exp(-z / LAM))


# right panel geometry: pressure to the right, depth downwards
X0, X1, Y0, Y1 = 330, 630, 40, 280


def px(p):
    return X0 + p / P_MAX * (X1 - X0)


def py(z):
    return Y0 + z / Z_MAX * (Y1 - Y0)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# ---- left: silo and slice ----
out.append(f'<rect x="60" y="40" width="140" height="240" fill="{OCHRE}" fill-opacity="0.18" '
           f'stroke="none"/>')
out.append(f'<path d="M60 30V280H200V30" fill="none" stroke="{INK}" stroke-width="3"/>')
out.append(f'<rect x="60" y="140" width="140" height="24" fill="{OCHRE}" fill-opacity="0.45" '
           f'stroke="{INK}" stroke-dasharray="4 3"/>')
arr = f'fill="none" stroke-width="2"'
# stress from above (down), from below (up), weight (down), wall friction (up)
out.append(f'<path d="M110 112V138M105 130L110 138L115 130" stroke="{BLUE}" {arr}/>')
out.append(f'<path d="M150 192V166M145 174L150 166L155 174" stroke="{BLUE}" {arr}/>')
out.append(f'<path d="M96 150V186M91 178L96 186L101 178" stroke="{INK}" {arr}/>')
out.append(f'<text x="96" y="202" text-anchor="middle">weight</text>')
out.append(f'<path d="M44 140H52V164H44" fill="none" stroke="{INK}"/>')
for x in (66, 194):
    out.append(f'<path d="M{x} 168V136M{x - 4} 144L{x} 136L{x + 4} 144" stroke="{RED}" {arr}/>')
out.append(f'<text x="112" y="106" fill="{BLUE}" text-anchor="middle">p(z)</text>')
out.append(f'<text x="150" y="207" fill="{BLUE}" text-anchor="middle">p + dp</text>')
out.append(f'<text x="210" y="148" fill="{RED}">wall</text>')
out.append(f'<text x="210" y="162" fill="{RED}">friction</text>')
out.append(f'<text x="210" y="176" fill="{RED}">μK p</text>')
out.append(f'<text x="20" y="157">dz</text>')
out.append(f'<path d="M60 296H200M60 290V302M200 290V302" stroke="{INK}" fill="none"/>')
out.append(f'<text x="130" y="314" text-anchor="middle">diameter D</text>')
out.append(f'<text x="130" y="22" text-anchor="middle">grain in a silo</text>')

# ---- right: pressure against depth ----
out.append(f'<path d="M{X0} {Y0}H{X1}M{X0} {Y0}V{Y1}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{px(p * 1e3):.0f} {Y0}v-4" for p in range(0, 81, 20))
ticks += "".join(f"M{X0} {py(z):.0f}h-4" for z in range(0, 21, 5))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for p in range(0, 81, 20):
    out.append(f'<text x="{px(p * 1e3):.0f}" y="{Y0 - 8}" text-anchor="middle">{p}</text>')
for z in range(0, 21, 5):
    out.append(f'<text x="{X0 - 7}" y="{py(z) + 4:.0f}" text-anchor="end">{z}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="18" text-anchor="middle">vertical pressure p (kPa)</text>')
out.append(f'<text transform="translate({X0 - 32} {(Y0 + Y1) // 2}) rotate(-90)" '
           f'text-anchor="middle">depth z (m)</text>')
# hydrostatic line, clipped at P_MAX
z_end = min(Z_MAX, P_MAX / (RHO * G))
out.append(f'<path d="M{px(0):.0f} {py(0):.0f}L{px(RHO * G * z_end):.0f} {py(z_end):.0f}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
pts = " ".join(f"{px(janssen(z)):.0f},{py(z):.0f}" for z in [i * 0.5 for i in range(41)])
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
out.append(f'<path d="M{px(P_INF):.0f} {Y0}V{Y1}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<text x="{px(P_INF) - 6:.0f}" y="{py(19):.0f}" text-anchor="end" fill="{RED}">'
           f'Janssen</text>')
out.append(f'<text x="{px(P_INF) + 6:.0f}" y="{py(3.2):.0f}">saturation</text>')
out.append(f'<text x="{px(P_INF) + 6:.0f}" y="{py(4.4):.0f}">{P_INF / 1e3:.0f} kPa</text>')
out.append(f'<text x="{px(56e3):.0f}" y="{py(9.5):.0f}" fill="{BLUE}">liquid, ρgz</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"lambda = {LAM:.2f} m, saturation = {P_INF / 1e3:.1f} kPa, "
      f"p(20 m) = {janssen(20) / 1e3:.1f} kPa vs {RHO * G * 20 / 1e3:.0f} kPa")
