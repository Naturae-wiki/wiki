"""Berry curvature of the bands of a gapped honeycomb lattice.

Two-band lattice model with site energies -M and +M and nearest-neighbour hopping, with M, the
lattice constant and the hopping chosen to match monolayer MoS2 near the zone corners (spin-orbit
coupling left out). Curvature from the sum formula with A = i<u|grad u>.
Left: conduction band over the Brillouin zone; the area of each circle is proportional to |F_z|,
filled for positive and open for negative values. Right: both bands along the line K' - Gamma - K.
Used by content/condensed-matter-physics/topological-phases/berry-curvature-of-bloch-bands.md.
Run: python figures/condensed-matter-physics/topological-phases/valley-berry-curvature.py
"""
from cmath import exp
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 330
A, M, HV = 0.3193, 0.83, 0.3193 * 1.10      # nm, eV, eV nm
T = 2 * HV / (sqrt(3) * A)                  # hopping of the lattice model, eV
BONDS = [(A / 2, A / (2 * sqrt(3))), (-A / 2, A / (2 * sqrt(3))), (0, -A / sqrt(3))]
K = 4 * pi / (3 * A)                        # distance from the centre to a corner, 1/nm


def curvature(kx, ky):
    """F_z of the upper band in nm^2: -(1/2) d.(dx d x dy d)/|d|^3 for H = d.sigma."""
    f = [-T * exp(1j * (kx * x + ky * y)) for x, y in BONDS]
    s = sum(f)
    sx = sum(1j * x * g for g, (x, y) in zip(f, BONDS))
    sy = sum(1j * y * g for g, (x, y) in zip(f, BONDS))
    # H_12 = d_x - i d_y, d_z = -M does not depend on k
    cross = sx.real * -sy.imag + sx.imag * sy.real
    return -0.5 * -M * cross / (abs(s) ** 2 + M * M) ** 1.5


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
CX, CY, S = 150, 165, 116 / K
corners = [(K * c, K * s) for c, s in ((1, 0), (.5, sqrt(.75)), (-.5, sqrt(.75)), (-1, 0),
                                       (-.5, -sqrt(.75)), (.5, -sqrt(.75)))]
pts = " ".join(f"{CX + S * x:.1f},{CY - S * y:.1f}" for x, y in corners)
out.append(f'<polygon points="{pts}" fill="none" stroke="{INK}"/>')
N = 9
top = abs(curvature(K, 0))
for i in range(-N, N + 1):
    for j in range(-N, N + 1):
        if abs(i + j) > N:
            continue
        x, y = K / N * (i + j / 2), K / N * j * sqrt(.75)
        c = curvature(x, y)
        r = 6.2 * sqrt(abs(c) / top)
        if r < 0.9:
            continue
        style = f'fill="{RED}"' if c > 0 else f'fill="none" stroke="{BLUE}" stroke-width="1.3"'
        out.append(f'<circle cx="{CX + S * x:.1f}" cy="{CY - S * y:.1f}" r="{r:.1f}" {style}/>')
out.append('<g text-anchor="middle">')
for n, (x, y) in enumerate(corners):
    out.append(f'<text x="{CX + 1.14 * S * x:.1f}" y="{CY - 1.14 * S * y + 4:.1f}">'
               f'{"K" if n % 2 == 0 else "K′"}</text>')
out.append(f'<text x="{CX}" y="{CY + 4}">Γ</text>')
out.append(f'<text x="{CX}" y="20">conduction band</text>')
out.append(f'<circle cx="62" cy="308" r="5" fill="{RED}"/><text x="105" y="312">positive</text>')
out.append(f'<circle cx="172" cy="308" r="5" fill="none" stroke="{BLUE}" stroke-width="1.3"/>'
           f'<text x="217" y="312">negative</text>')

X0, X1, YM, SY = 366, 664, 155, 1150
KM = 20.0


def px(k):
    return X0 + (k + KM) / (2 * KM) * (X1 - X0)


out.append(f'<path d="M{X0} 35V275H{X1}M{X0} {YM}H{X1}" fill="none" stroke="{INK}"/>')
for t in (-0.10, -0.05, 0, 0.05, 0.10):
    y = YM - SY * t
    out.append(f'<path d="M{X0} {y:.1f}h-4" stroke="{INK}"/>')
    out.append(f'<text x="{X0 - 7}" y="{y + 4:.1f}" text-anchor="end">{f"{t:.2f}".replace("-", "−")}</text>')
for t in (-20, -10, 0, 10, 20):
    out.append(f'<path d="M{px(t):.1f} 275v4" stroke="{INK}"/>')
    out.append(f'<text x="{px(t):.1f}" y="292">{str(t).replace("-", "−")}</text>')
for k, name in ((-K, "K′"), (0, "Γ"), (K, "K")):
    out.append(f'<path d="M{px(k):.1f} 40V275" stroke="{INK}" stroke-dasharray="1 4"/>')
    out.append(f'<text x="{px(k):.1f}" y="32">{name}</text>')
for sign, color, dash in ((1, RED, ""), (-1, BLUE, ' stroke-dasharray="6 4"')):
    line = " ".join(f"{px(k / 4):.1f},{YM - SY * sign * curvature(k / 4, 0):.1f}"
                    for k in range(-80, 81, 2))
    out.append(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="2"{dash}/>')
out.append(f'<text x="{(X0 + X1) / 2}" y="314">wave number along K′–Γ–K (1/nm)</text>')
out.append(f'<text transform="translate(316 {YM}) rotate(-90)">Berry curvature (nm²)</text>')
out.append('</g>')
out.append(f'<path d="M{px(-6):.1f} 60h24" stroke="{RED}" stroke-width="2"/>'
           f'<path d="M{px(-6):.1f} 250h24" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>')
for y, s in ((60, "conduction"), (250, "valence")):
    out.append(f'<rect x="{px(-6) + 26:.1f}" y="{y - 9}" width="74" height="17" fill="#fff"/>'
               f'<text x="{px(-6) + 29:.1f}" y="{y + 4}">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
