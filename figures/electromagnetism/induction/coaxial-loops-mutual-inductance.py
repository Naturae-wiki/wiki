"""Two equal coaxial loops: field lines of the first threading the second, and M against distance.

Left: a plane through the common axis. The field of a circular loop of radius 5 cm is evaluated
with elliptic integrals and its lines are traced numerically; lines that pass through the second
loop, 5 cm away, are solid, the others dashed.
Right: the mutual inductance from Maxwell's formula (Neumann's double integral for coaxial
circles), and the approximation that treats the first loop as a magnetic dipole.
Used by content/electromagnetism/induction/self-and-mutual-inductance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/induction/coaxial-loops-mutual-inductance.py
"""
from math import cos, hypot, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
MU0 = 4e-7 * pi
A, D = 5.0, 5.0             # radius of both loops and their distance, cm
W, H = 700, 330
CX, CY, S = 120, 165, 15.0  # left panel: pixel of the centre of loop 1, pixels per cm
BOX = (12, 322, 18, 312)    # left, right, top, bottom of the left panel
XL, XR, Y0, Y1 = 430, 685, 270, 40


def elliptic(m):
    """Complete elliptic integrals K(m), E(m) of parameter m, by the arithmetic-geometric mean."""
    a, b, c, total, p = 1.0, sqrt(1 - m), sqrt(m), 0.0, 0.5
    while abs(c) > 1e-14:
        total += p * c * c
        a, b, c, p = (a + b) / 2, sqrt(a * b), (a - b) / 2, 2 * p
    k = pi / (2 * a)
    return k, k * (1 - total)


def mutual(a, b, d):
    """Mutual inductance (H) of coaxial circles of radii a, b (m) at distance d (m)."""
    m = 4 * a * b / ((a + b) ** 2 + d * d)
    k = sqrt(m)
    ek, ee = elliptic(m)
    return MU0 * sqrt(a * b) * ((2 / k - k) * ek - 2 / k * ee)


def neumann(a, b, d, n=2000):
    """The same by summing Neumann's double integral, as a check."""
    s = sum(cos(t) / sqrt(a * a + b * b + d * d - 2 * a * b * cos(t))
            for t in (2 * pi * i / n for i in range(n)))
    return MU0 / 2 * a * b * s * 2 * pi / n


def dipole(a, b, d):
    return MU0 * pi * a * a * b * b / (2 * d ** 3)


def field(z, r):
    """(Bz, Br) of loop 1 up to a constant, for signed distance r from the axis."""
    q = abs(r)
    if q < 1e-6:
        return pi * A * A / (A * A + z * z) ** 1.5, 0.0
    far, near = (A + q) ** 2 + z * z, (A - q) ** 2 + z * z
    ek, ee = elliptic(4 * A * q / far)
    bz = (ek + (A * A - q * q - z * z) / near * ee) / sqrt(far)
    br = z / (q * sqrt(far)) * (-ek + (A * A + q * q + z * z) / near * ee)
    return bz, br if r > 0 else -br


def trace(r0, sign, step=0.12):
    """Follow the line from (0, r0) along (sign=1) or against the field, to the box or the plane z=0."""
    def unit(z, r):
        bz, br = field(z, r)
        n = hypot(bz, br) * sign
        return bz / n, br / n
    z, r, pts = 0.0, r0, [(0.0, r0)]
    for _ in range(2000):
        a = unit(z, r)
        b = unit(z + step / 2 * a[0], r + step / 2 * a[1])
        z1, r1 = z + step * b[0], r + step * b[1]
        if len(pts) > 5 and z * z1 < 0:      # back in the plane of the loop
            f = z / (z - z1)
            pts.append((0.0, r + f * (r1 - r)))
            break
        z, r = z1, r1
        pts.append((z, r))
        x, y = CX + S * z, CY - S * r
        if not (BOX[0] < x < BOX[1] and BOX[2] < y < BOX[3]):
            break
    return pts


def path(pts, every=4):
    keep = pts[::every] + ([pts[-1]] if (len(pts) - 1) % every else [])
    return "M" + "L".join(f"{CX + S * z:.1f} {CY - S * r:.1f}" for z, r in keep)


def head(x, y, color):
    return (f'<polygon points="{x + 9:.1f},{y:.1f} {x - 1:.1f},{y - 4.5:.1f} '
            f'{x - 1:.1f},{y + 4.5:.1f}" fill="{color}"/>')


def px(d):
    return XL + d / 20 * (XR - XL)


def py(m):
    """Mutual inductance in nH -> pixel row, 1 to 100 on a logarithmic scale."""
    return Y0 - log10(m) / 2.3 * (Y0 - Y1)


for d in (0.02, 0.05, 0.2):
    assert abs(mutual(0.05, 0.05, d) / neumann(0.05, 0.05, d) - 1) < 1e-9

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none" stroke-width="1.5" stroke-linejoin="round">']
heads = []
for r0 in (0.0, 1.0, 2.0, 3.0, 4.0):
    for s in ((1,) if r0 == 0 else (1, -1)):
        fwd, back = trace(s * r0, 1), trace(s * r0, -1)
        cross = [abs(b[1]) for a, b in zip(fwd, fwd[1:]) if a[0] < D <= b[0]]
        linked = bool(cross) and cross[0] < A
        style = (f'stroke="{BLUE}"' if linked else
                 f'stroke="{INK}" stroke-opacity=".6" stroke-dasharray="5 4"')
        out.append(f'<path d="{path(back[::-1] + fwd[1:])}" {style}/>')
        heads.append(head(CX, CY - S * s * r0, BLUE if linked else INK))
out.append(f'<path d="M{XL} {Y1}V{Y0}H{XR}'
           + "".join(f"M{px(d):.1f} {Y0}v5" for d in range(0, 21, 5))
           + "".join(f"M{XL} {py(m):.1f}h-5" for m in (1, 10, 100)) + f'" stroke="{INK}"/>')
ds = [0.5 + 19.5 * i / 60 for i in range(61)]
exact = [(px(d), py(1e9 * mutual(0.05, 0.05, d / 100))) for d in ds]
approx = [(px(d), py(1e9 * dipole(0.05, 0.05, d / 100))) for d in ds if d > 3.95]
for pts, style in ((exact, f'stroke="{BLUE}"'), (approx, f'stroke="{RED}" stroke-dasharray="7 4"')):
    out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" '
               f'stroke-width="2.5" {style}/>')
out.append("</g>")
out += heads
for z, color in ((0, RED), (D, INK)):   # cut wires
    for r in (A, -A):
        x, y = CX + S * z, CY - S * r
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{color}" stroke-width="2"/>')
        if z == 0 and r > 0:            # current towards the reader
            out.append(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{color}"/>')
        elif z == 0:                    # current away from the reader
            out.append(f'<path d="M{x - 4} {y - 4}l8 8m0 -8l-8 8" stroke="{color}" stroke-width="2"/>')
m5 = 1e9 * mutual(0.05, 0.05, 0.05)
out.append(f'<circle cx="{px(5):.1f}" cy="{py(m5):.1f}" r="4.5"/>')

out.append('<g text-anchor="middle">')
for x, y, s in ((CX, 12, "loop 1, current I₁"), (CX + S * D + 8, CY - S * A - 15, "loop 2")):
    out.append(f'<text x="{x}" y="{y}">{s}</text>')
for d in range(0, 21, 5):
    out.append(f'<text x="{px(d):.1f}" y="{Y0 + 19}">{d}</text>')
out.append(f'<text x="{(XL + XR) / 2}" y="{Y0 + 42}">distance between the loops (cm)</text>')
out.append(f'<text transform="translate({XL - 46} {(Y0 + Y1) / 2}) rotate(-90)">'
           'mutual inductance M (nH)</text>')
out.append('</g><g text-anchor="end">')
for m in (1, 10, 100):
    out.append(f'<text x="{XL - 9}" y="{py(m) + 4.5:.1f}">{m}</text>')
out.append("</g>")
out.append(f'<text x="{px(6.3):.1f}" y="{py(80):.1f}" fill="{RED}">dipole approximation</text>')
out.append(f'<text x="{px(2):.1f}" y="{py(16):.1f}" fill="{BLUE}">exact</text>')
out.append("</svg>")

if __name__ == "__main__":
    print(f"M(5 cm) = {m5:.2f} nH, dipole {1e9 * dipole(0.05, 0.05, 0.05):.1f} nH; "
          f"M(20 cm) = {1e9 * mutual(0.05, 0.05, 0.2):.3f} nH")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
