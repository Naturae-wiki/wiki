"""Pauli matrices as directions and as an algebra.

Left: the unit sphere of spin directions. The ends of each axis are the eigenstates (+1 and -1)
of the corresponding Pauli matrix; the red arrow is the direction n = (1, 2, 2)/3 of the worked
example. Right: the cyclic product rule, sigma_x sigma_y = i sigma_z and its cyclic
permutations; going against the arrows changes the sign.
Used by content/quantum-mechanics/angular-momentum/pauli-matrices.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/angular-momentum/pauli-directions-and-products.py
"""
from math import cos, hypot, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
CX, CY, R = 180, 160, 105
AZ, EL = radians(28), radians(18)   # viewing direction


def proj(x, y, z):
    """Orthographic projection seen from azimuth AZ and elevation EL."""
    u = -sin(AZ) * x + cos(AZ) * y
    v = -sin(EL) * (cos(AZ) * x + sin(AZ) * y) + cos(EL) * z
    return CX + R * u, CY - R * v


def head(xa, ya, xb, yb, s=8):
    """Arrowhead at (xb, yb) for a stroke coming from (xa, ya)."""
    d = hypot(xb - xa, yb - ya)
    c, t = (xb - xa) / d, (yb - ya) / d
    return (f"M{xb - s * c + s / 2 * t:.1f} {yb - s * t - s / 2 * c:.1f}L{xb:.1f} {yb:.1f}"
            f"L{xb - s * c - s / 2 * t:.1f} {yb - s * t + s / 2 * c:.1f}")


def sub(k, after=""):
    """sigma with a subscript, then text back on the baseline."""
    return (f'σ<tspan font-size="10" dy="4">{k}</tspan>'
            + (f'<tspan dy="-4">{after}</tspan>' if after else ""))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">',
       f'<circle cx="{CX}" cy="{CY}" r="{R}"/>']
eq = " ".join("{:.1f},{:.1f}".format(*proj(cos(t), sin(t), 0)) for t in (i * pi / 30 for i in range(61)))
out.append(f'<polyline points="{eq}" stroke-width="0.8" stroke-dasharray="3 4"/>')
AXES = [((1, 0, 0), RED, "5 3", "x"), ((0, 1, 0), GREEN, "2 3", "y"), ((0, 0, 1), BLUE, "", "z")]
dots, labels = [], []
OFF = {("x", 1): (-8, 24), ("x", -1): (31, 17), ("y", 1): (34, 20), ("y", -1): (-34, -14),
       ("z", 1): (0, -12), ("z", -1): (0, 22)}
for (vx, vy, vz), color, dash, k in AXES:
    a, b = proj(-vx, -vy, -vz), proj(vx, vy, vz)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{color}" stroke-width="1.8"{d}/>')
    for s, p in ((1, b), (-1, a)):
        fill = color if s > 0 else "#fff"
        dots.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4.5" fill="{fill}" stroke="{color}" stroke-width="1.6"/>')
        dx, dy = OFF[k, s]
        labels.append(f'<rect x="{p[0] + dx - 24:.1f}" y="{p[1] + dy - 10:.1f}" width="50" height="15" fill="#fff"/>')
        labels.append(f'<text x="{p[0] + dx - 22:.1f}" y="{p[1] + dy:.1f}" fill="{color}">'
                      f'{sub(k, f" = {'+' if s > 0 else '−'}1")}</text>')
n = proj(1 / 3, 2 / 3, 2 / 3)
out.append(f'<path d="M{CX} {CY}L{n[0]:.1f} {n[1]:.1f}{head(CX, CY, *n)}" stroke-width="2.6"/>')
labels.append(f'<text x="{CX + 6}" y="{n[1] - 9:.1f}" font-size="11">n = (1,2,2)/3</text>')

# Right: the cycle x -> y -> z -> x.
QX, QY, Q = 505, 165, 82
ANG = {"x": -90, "y": 30, "z": 150}
for k, a in ANG.items():
    pts = [(QX + Q * cos(radians(t)), QY + Q * sin(radians(t))) for t in (a + 20, a + 97, a + 100)]
    out.append(f'<path d="M{pts[0][0]:.1f} {pts[0][1]:.1f}A{Q} {Q} 0 0 1 {pts[2][0]:.1f} {pts[2][1]:.1f}'
               f'{head(*pts[1], *pts[2])}" stroke-width="1.8"/>')
out.append("</g>")
for (_, color, _, k) in AXES:
    x, y = QX + Q * cos(radians(ANG[k])), QY + Q * sin(radians(ANG[k]))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="#fff" stroke="{color}" stroke-width="2"/>')
    out.append(f'<text x="{x - 8:.1f}" y="{y + 4:.1f}" font-size="15">{sub(k)}</text>')
for i, (a, b, c) in enumerate(("xyz", "yzx", "zxy")):
    out.append(f'<text x="{QX - 32}" y="{QY - 10 + 22 * i}">{sub(a, sub(b, f" = i {sub(c)}"))}</text>')
out.append(f'<text x="{QX - 100}" y="300">against the arrows: {sub("y", sub("x", f" = −i {sub('z')}"))}</text>')
out += dots + labels
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
