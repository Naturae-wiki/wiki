"""Birth of a single star, and the masses with which stars are born.

Left: schematic stages (not to scale): dense core, protostar with disk and jets inside its
envelope, young star with a disk, star with planets. Right: Kroupa's initial mass function,
dN/dm ~ m^-1.3 from 0.08 to 0.5 and m^-2.3 above (solar masses), drawn as the number of stars and
as the mass they contain per equal step of log m, each relative to its own maximum.
Used by content/astrophysics/interstellar-medium-and-star-formation/star-formation.md.
Run: python figures/astrophysics/interstellar-medium-and-star-formation/star-birth-stages-and-imf.py
"""
from math import log10
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 370
X0, X1, Y0, Y1 = 405, 645, 300, 60
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def arrow(x1, y1, x2, y2, color=INK):
    """Arrow whose head is a triangle at (x2, y2)."""
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    u, v = (x2 - x1) / n, (y2 - y1) / n
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2 - 7 * u:.1f} {y2 - 7 * v:.1f}" stroke="{color}" stroke-width="2"/>'
               f'<path d="M{x2:.1f} {y2:.1f}L{x2 - 8 * u - 4 * v:.1f} {y2 - 8 * v + 4 * u:.1f}'
               f'L{x2 - 8 * u + 4 * v:.1f} {y2 - 8 * v - 4 * u:.1f}z" fill="{color}"/>')


def cloud(cx, cy, r, opacity):
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{INK}" fill-opacity="{opacity}" '
               f'stroke="{INK}" stroke-dasharray="3 3"/>')


def disk(cx, cy, a):
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{a * 0.2:.1f}" fill="{OCHRE}" '
               f'fill-opacity="0.5" stroke="{OCHRE}"/>')


def star(cx, cy, r):
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED}"/>')


# 1. core
cloud(85, 82, 50, 0.16)
cloud(85, 82, 22, 0.2)
for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    arrow(85 + 45 * dx, 82 + 45 * dy, 85 + 14 * dx, 82 + 14 * dy)
text(85, 18, "1. dense core")
text(85, 152, "collapses from inside")
# 2. protostar
cloud(265, 82, 50, 0.16)
disk(265, 82, 30)
star(265, 82, 6)
arrow(265, 74, 265, 27, BLUE)
arrow(265, 90, 265, 137, BLUE)
for sx in (-1, 1):
    arrow(265 + sx * 62, 82 - 26, 265 + sx * 33, 82 - 9)
    arrow(265 + sx * 62, 82 + 26, 265 + sx * 33, 82 + 9)
text(265, 18, "2. protostar")
text(265, 152, "envelope, disk, jets")
# 3. young star with disk
disk(85, 245, 48)
star(85, 245, 10)
text(85, 200, "3. young star")
text(85, 292, "disk, slow contraction")
# 4. star and planets
star(265, 245, 7)
for a in (22, 36, 52):
    out.append(f'<ellipse cx="265" cy="245" rx="{a}" ry="{a * 0.3:.1f}" fill="none" stroke="{INK}"/>')
for x, y, r in ((285, 248.5, 2.5), (236, 251, 4), (300, 233.3, 3)):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>')
text(265, 200, "4. star")
text(265, 292, "hydrogen burns, planets")
text(175, 335, "schematic, not to scale")


# --- Right: initial mass function per unit log m ---
def xi(m):
    return (m / 0.5) ** (-1.3 if m < 0.5 else -2.3)


def px(m):
    return X0 + (log10(m) + 1.2) / 3.3 * (X1 - X0)


def py(v):
    return Y0 - (log10(v) + 3.5) / 3.5 * (Y0 - Y1)


pts = [0.08, 0.5, 120]
for f, color, dash in ((lambda m: m * xi(m), RED, ""), (lambda m: m * m * xi(m), BLUE, ' stroke-dasharray="7 4"')):
    top = max(f(m) for m in pts)
    out.append('<polyline points="' + " ".join(f"{px(m):.1f},{py(f(m) / top):.1f}" for m in pts)
               + f'" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
ticks = "".join(f"M{px(m):.1f} {Y0}v5" for m in (0.1, 1, 10, 100))
ticks += "".join(f"M{X0} {py(10.0**-d):.1f}h-5" for d in range(4))
out.append(f'<path d="M{X0} {Y1 - 8}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for m in (0.1, 1, 10, 100):
    text(px(m), Y0 + 20, f"{m:g}")
for d, s in enumerate(("1", "0.1", "0.01", "0.001")):
    text(X0 - 8, py(10.0**-d) + 5, s, "end")
text((X0 + X1) / 2, Y0 + 42, "mass of the star (Suns)")
text(X1, 18, "share per equal step of log mass", "end")
text(X1, 36, "(largest value = 1)", "end")
text(px(1.2), py(0.0035), "number", "middle", RED)
text(px(1.2), py(0.002), "of stars", "middle", RED)
text(px(20), py(0.62), "mass in stars", "middle", BLUE)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
