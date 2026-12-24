"""B, M and H on the axis of a bar magnet, and H round an iron ring with a narrow gap.

Left: a uniformly magnetized cylinder, 5 cm long and 1 cm in radius. B on the axis is the sum of
the fields of its rings of bound current; H = B/mu0 - M. All divided by M, so B stands for B/(mu0 M).
Right: ring of mean circumference 2 pi 10 cm with a 1 mm gap, constant relative permeability 2400,
250 ampere-turns: the parts of the circulation of H spent in the iron and in the gap.
Used by content/electromagnetism/fields-in-matter/h-field.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/h-in-magnet-and-ring.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 350
L, R = 5.0, 1.0                              # bar magnet, cm
X0, X1, ZM = 50, 430, 5.0                    # left plot: z from -ZM to ZM (cm)
YZ, UNIT = 235, 95                           # zero line, pixels for the value 1
NI, MU_R, GAP, CIRC = 250.0, 2400.0, 1e-3, 2 * pi * 0.10


def b(z):
    """B/(mu0 M) on the axis."""
    u, v = z + L / 2, z - L / 2
    return 0.5 * (u / hypot(u, R) - v / hypot(v, R))


def px(z):
    return X0 + (z + ZM) / (2 * ZM) * (X1 - X0)


def py(v):
    return YZ - UNIT * v


def line(f, za, zb, color, dash=""):
    n = 50
    pts = " ".join(f"{px(za + (zb - za) * i / n):.1f},{py(f(za + (zb - za) * i / n)):.1f}" for i in range(n + 1))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>'


gap_part = GAP / (GAP + (CIRC - GAP) / MU_R)  # share of NI spent in the gap
B_RING = 4e-7 * pi * NI / (GAP + (CIRC - GAP) / MU_R)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: magnet and profiles ---
a, c = px(-L / 2), px(L / 2)
half = R * (X1 - X0) / (2 * ZM)
yb = 62
out.append(f'<rect x="{a}" y="{yb - half:.1f}" width="{c - a}" height="{2 * half:.1f}" fill="{INK}" '
           f'fill-opacity=".08" stroke="{INK}"/>')
out.append(f'<path d="M{a} {yb + half:.1f}V320M{c} {yb + half:.1f}V320" stroke="{INK}" stroke-dasharray="2 4" '
           'stroke-opacity=".6"/>')
out.append(f'<path d="M{a + 50} {yb}H{c - 58}" stroke="{INK}" stroke-width="2.4"/>'
           f'<polygon points="{c - 48},{yb} {c - 59},{yb - 5} {c - 59},{yb + 5}"/>')
out.append(f'<text x="{a + 34}" y="{yb + 5}" text-anchor="middle">M</text>')
for i in range(4):
    y = yb - half + 9 + i * 19.3
    out.append(f'<text x="{a - 9}" y="{y + 4:.1f}" text-anchor="middle" fill="{BLUE}">−</text>')
    out.append(f'<text x="{c + 9}" y="{y + 4:.1f}" text-anchor="middle" fill="{BLUE}">+</text>')
out.append(f'<path d="M{X0} {py(1.1):.1f}V{py(-0.75):.1f}M{X0} {YZ}H{X1}" fill="none" stroke="{INK}"/>')
for v, s in ((1, "1"), (0.5, "0.5"), (0, "0"), (-0.5, "−0.5")):
    out.append(f'<path d="M{X0} {py(v)}h-4" stroke="{INK}"/><text x="{X0 - 8}" y="{py(v) + 5}" '
               f'text-anchor="end">{s}</text>')
e = 1e-9
out.append(f'<path d="M{X0} {YZ}H{a}V{py(1)}H{c}V{YZ}H{X1}" fill="none" stroke="{INK}" stroke-width="1.6" '
           'stroke-dasharray="2 3"/>')
out.append(line(b, -ZM, ZM, RED))
for za, zb, inside in ((-ZM, -L / 2, 0), (-L / 2, L / 2, 1), (L / 2, ZM, 0)):
    out.append(line(lambda z, k=inside: b(z) - k - 0.015 * (1 - k), za, zb, BLUE, "7 4"))
out.append(f'<text x="{px(0)}" y="{py(0.76):.1f}" text-anchor="middle" fill="{RED}">B / μ₀</text>')
out.append(f'<text x="{px(0)}" y="{py(1) - 6:.1f}" text-anchor="middle">M</text>')
out.append(f'<text x="{px(0)}" y="{py(-0.27):.1f}" text-anchor="middle" fill="{BLUE}">H</text>')
out.append(f'<text x="{px(3.3):.1f}" y="{py(0.4):.1f}" fill="{INK}">H = B / μ₀</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="340" text-anchor="middle">position along the axis (values divided by M)</text>')
# --- Right: ring with a gap at the right, opening exaggerated ---
CX, CY, RO, RI, HALF = 585, 105, 80, 50, radians(5)
p = [(CX + r * cos(t), CY - r * sin(t)) for r, t in ((RO, HALF), (RO, -HALF), (RI, -HALF), (RI, HALF))]
out.append(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}A{RO} {RO} 0 1 0 {p[1][0]:.1f} {p[1][1]:.1f}'
           f'L{p[2][0]:.1f} {p[2][1]:.1f}A{RI} {RI} 0 1 1 {p[3][0]:.1f} {p[3][1]:.1f}Z" fill="{INK}" '
           f'fill-opacity=".12" stroke="{INK}"/>')
for d in range(140, 225, 12):                 # winding on the left side
    t = radians(d)
    out.append(f'<path d="M{CX + 44 * cos(t):.1f} {CY - 44 * sin(t):.1f}L{CX + 86 * cos(t):.1f} '
               f'{CY - 86 * sin(t):.1f}" stroke="{RED}" stroke-width="3"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="65" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 4"/>')
out.append(f'<text x="{CX}" y="{CY + 5}" text-anchor="middle">{NI:.0f} A</text>')
out.append(f'<text x="{CX + 88}" y="{CY + 5}">gap</text>')
bx, bw = 485, 200
xs = bx + bw * (1 - gap_part)
out.append(f'<rect x="{bx}" y="235" width="{xs - bx:.1f}" height="26" fill="{INK}" fill-opacity=".12" stroke="{INK}"/>')
out.append(f'<rect x="{xs:.1f}" y="235" width="{bx + bw - xs:.1f}" height="26" fill="{BLUE}" fill-opacity=".3" stroke="{INK}"/>')
out.append(f'<text x="{bx}" y="223">circulation of H, {NI:.0f} A in all</text>')
out.append(f'<text x="{bx}" y="281">iron: {NI * (1 - gap_part):.0f} A</text>')
out.append(f'<text x="{bx + bw}" y="281" text-anchor="end">gap: {NI * gap_part:.0f} A</text>')
out.append(f'<text x="{bx}" y="303">(627 mm)</text><text x="{bx + bw}" y="303" text-anchor="end">(1 mm)</text>')
out.append("</svg>")

if __name__ == "__main__":
    print("centre", b(0), b(0) - 1, "inside face", b(L / 2) - 1, "outside", b(L / 2))
    print("ring: B", B_RING, "H iron", B_RING / (4e-7 * pi * MU_R), "H gap", B_RING / (4e-7 * pi), "share", gap_part)
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
