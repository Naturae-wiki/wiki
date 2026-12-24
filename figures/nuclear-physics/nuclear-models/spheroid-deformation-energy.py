"""Energy of a charged liquid drop deformed into a spheroid of the same volume.

Left: outlines of a sphere and of a prolate spheroid with c/a = 4/3. Right: change of surface plus
Coulomb energy, E_s0 [B_s - 1] + E_c0 [B_c - 1], against c/R for three nuclei. B_s and B_c are the
exact ratios of a spheroid to the sphere; E_s0 = 18.3 A^(2/3) MeV, E_c0 = 0.714 Z(Z-1)/A^(1/3) MeV.
Used by content/nuclear-physics/nuclear-models/liquid-drop-model.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-models/spheroid-deformation-energy.py
"""
from math import asin, atanh, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, X0, X1, Y0, Y1 = 700, 330, 330, 560, 280, 30
Q0, Q1, E0, E1 = 0.7, 1.4, -6.0, 14.0


def ratios(q):
    """Surface and Coulomb energy of a spheroid with c = qR, a = R/sqrt(q), relative to the sphere."""
    a, c = 1 / sqrt(q), q
    if abs(q - 1) < 1e-9:
        return 1.0, 1.0
    if c > a:
        e = sqrt(1 - (a / c) ** 2)
        return (a * a + a * c * asin(e) / e) / 2, atanh(e) / (c * e)
    e = sqrt(1 - (c / a) ** 2)
    return (a * a + c * c * atanh(e) / e) / 2, asin(e) / (a * e)


def energy(Z, A, q):
    bs, bc = ratios(q)
    return 18.3 * A ** (2 / 3) * (bs - 1) + 0.714 * Z * (Z - 1) / A ** (1 / 3) * (bc - 1)


def px(q):
    return X0 + (q - Q0) / (Q1 - Q0) * (X1 - X0)


def py(e):
    return Y0 - (e - E0) / (E1 - E0) * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


def line(d, colour=INK, width=1, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{dash}/>')


# Left: the two shapes, symmetry axis vertical
R, cx, cy = 78, 135, 160
q = (4 / 3) ** (2 / 3)
a, c = R / sqrt(q), R * q
out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{a:.1f}" ry="{c:.1f}" fill="{BLUE}" fill-opacity="0.12" '
           f'stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-dasharray="6 4"/>')
line(f"M{cx} {cy}V{cy - c:.1f}M{cx} {cy}H{cx + a:.1f}", BLUE)
text(cx - 9, cy - 40, "<tspan font-style='italic'>c</tspan>", colour=BLUE)
text(cx + 36, cy + 15, "<tspan font-style='italic'>a</tspan>", colour=BLUE)
text(cx, 22, "same volume, larger surface")
line("M50 284h28", INK, 1, "6 4")
text(84, 288, "sphere of radius R", "start")
line("M50 304h28", BLUE, 2)
text(84, 308, "spheroid, c/a = 4/3", "start")

# Right: energies
line(f"M{X0} {Y1}V{Y0}H{X1}")
line("".join(f"M{px(k / 10):.1f} {Y0}v4" for k in range(7, 15))
     + "".join(f"M{X0} {py(e):.1f}h-4" for e in range(-5, 15, 5)))
line(f"M{X0} {py(0):.1f}H{X1}", INK, 0.7, "2 3")
for k in range(7, 15):
    text(px(k / 10), Y0 + 17, f"{k / 10:.1f}")
for e in range(-5, 15, 5):
    text(X0 - 7, py(e) + 4, str(e).replace("-", "−"), "end")
text((X0 + X1) / 2, Y0 + 38, "half-length along the axis, c/R")
text(0, 0, "energy change, MeV", extra=f' transform="translate(292 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
for Z, A, col, dash, l1, l2 in ((40, 90, GREEN, "2 3", "zirconium-90", "x = 0.34"),
                               (92, 238, BLUE, "", "uranium-238", "x = 0.69"),
                               (130, 310, RED, "8 4", "Z = 130, A = 310", "x = 1.06")):
    pts = [(k / 100, energy(Z, A, k / 100)) for k in range(70, 141, 2)]
    pts = [(u, v) for u, v in pts if E0 <= v <= E1]
    line("M" + "L".join(f"{px(u):.1f} {py(v):.1f}" for u, v in pts), col, 2, dash)
    ye = py(pts[-1][1])
    ye += {40: -8, 92: 6, 130: 0}[Z]
    text(X1 + 8, ye, l1, "start", col)
    text(X1 + 8, ye + 15, l2, "start", col)
text(px(0.76), Y1 - 8, "oblate")
text(px(1.2), Y1 - 8, "prolate")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
