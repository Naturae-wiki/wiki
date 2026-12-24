"""Young's double slit: geometry of the two paths and the computed fringes.

Left: the slits S1 and S2, the point P on the screen, the two paths and the foot of the
perpendicular that marks the path difference (not to scale). Right: intensity against the position on
the screen for wavelength 600 nm, slit separation 0.5 mm and distance 1 m, from the exact distances:
equal slits, a second slit of half amplitude, and two independent sources.
Used by content/optics/wave-optics/youngs-double-slit.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/double-slit-geometry-and-fringes.py
"""
from cmath import exp
from math import hypot, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
LAM, D, L = 600e-9, 0.5e-3, 1.0     # metres
X_MAX = 3.0                         # right plot: position from -X_MAX to X_MAX, in mm


def intensity(x_mm, a2):
    """Intensity in units of that of the first slit; a2 is the amplitude of the second."""
    x, k = x_mm * 1e-3, 2 * pi / LAM
    r1, r2 = hypot(L, x - D / 2), hypot(L, x + D / 2)
    return abs(1 + a2 * exp(1j * k * (r2 - r1))) ** 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: geometry ---
XS, XP = 62, 285                        # columns of the slits and of the screen
S1, S2, YM = (XS, 135), (XS, 215), 175  # slits and axis
P = (XP, 78)
r1 = hypot(P[0] - S1[0], P[1] - S1[1])
r2 = hypot(P[0] - S2[0], P[1] - S2[1])
u = ((P[0] - S2[0]) / r2, (P[1] - S2[1]) / r2)
F = (P[0] - u[0] * r1, P[1] - u[1] * r1)  # point of the path from S2 as far from P as S1 is
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{XS} 40V131M{XS} 139V211M{XS} 219V285" stroke-width="4"/>')
out.append(f'<path d="M{XP} 40V285" stroke-width="2"/>')
out.append(f'<path d="M{XS} {YM}H{XP}M{XS} {YM}L{P[0]} {P[1]}" stroke-dasharray="3 4"/>')
for (x, y), c in ((S1, BLUE), (S2, RED)):
    for r in (14, 24, 34):              # arcs of the secondary waves, within 60 degrees
        out.append(f'<path d="M{x + r * .5:.1f} {y - r * .866:.1f}A{r} {r} 0 0 1 '
                   f'{x + r * .5:.1f} {y + r * .866:.1f}" stroke="{c}" stroke-opacity=".45"/>')
out.append(f'<path d="M{S1[0]} {S1[1]}L{P[0]} {P[1]}" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M{S2[0]} {S2[1]}L{P[0]} {P[1]}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="8 3"/>')
out.append(f'<path d="M{S2[0]} {S2[1]}L{F[0]:.1f} {F[1]:.1f}" stroke="{RED}" stroke-width="5"/>')
out.append(f'<path d="M{S1[0]} {S1[1]}L{F[0]:.1f} {F[1]:.1f}"/>')
out.append(f'<path d="M22 {S1[1]}V{S2[1]}m-4 0h8M18 {S1[1]}h8"/>')
out.append(f'<path d="M{XS} 296H{XP}m0 -4v8M{XS} 292v8"/>')
out.append(f'<path d="M{XP + 12} {P[1]}V{YM}m-4 0h8M{XP + 8} {P[1]}h8"/>')
out.append('</g>')
out.append(f'<circle cx="{P[0]}" cy="{P[1]}" r="4"/>')
for x, y, s, a in ((14, 179, "d", "end"), (174, 314, "L", "middle"),
                   (XP + 18, 131, "x", "start"), (XP + 8, 72, "P", "start"),
                   (50, 130, "S₁", "end"), (50, 230, "S₂", "end"),
                   (150, 92, "r₁", "end"), (132, 166, "θ", "end"),
                   (208, 146, "r₂", "start"),
                   (XS + 46, 236, "path difference ≈ d sin θ", "start"),
                   (174, 24, "not to scale", "middle")):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{a}">{s}</text>')
out.append(f'<path d="M{XS + 44} 230L{(S2[0] + F[0]) / 2 + 3:.1f} {(S2[1] + F[1]) / 2 + 6:.1f}" '
           f'stroke="{INK}"/>')

# --- Right: computed fringes ---
X0, X1, Y0, Y1 = 375, 645, 262, 78


def px(x):
    return X0 + (x + X_MAX) / (2 * X_MAX) * (X1 - X0)


def py(i):
    return Y0 - i / 4 * (Y0 - Y1)


out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1 - 8}V{Y0}H{X1}'
           + "".join(f"M{px(x):.1f} {Y0}v4" for x in range(-3, 4))
           + "".join(f"M{X0} {py(i):.1f}h-4" for i in range(5)) + '"/>')
for a2, c, w, dash in ((1, BLUE, 2, ""), (0.5, RED, 1.8, "7 3")):
    pts = " ".join(f"{px(x):.1f},{py(intensity(x, a2)):.1f}"
                   for x in (i / 25 - X_MAX for i in range(151)))
    out.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>'
               .replace(' stroke-dasharray=""', ""))
out.append(f'<path d="M{X0} {py(2):.1f}H{X1}" stroke="{GREEN}" stroke-width="2" '
           f'stroke-dasharray="2 4"/>')
for x, y, c, dash in ((375, 16, BLUE, ""), (375, 36, RED, "7 3"), (375, 56, GREEN, "2 4")):
    out.append(f'<path d="M{x} {y}h28" stroke="{c}" stroke-width="2"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
out.append("</g>")
for y, s in ((20, "equal slits"), (40, "one slit at half amplitude"), (60, "independent sources")):
    out.append(f'<text x="410" y="{y}">{s}</text>')
out.append('<g text-anchor="middle">')
for x in range(-3, 4):
    out.append(f'<text x="{px(x):.1f}" y="{Y0 + 19}">{str(x).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}">position x on the screen (mm)</text>')
out.append(f'<text transform="translate(345 {(Y0 + Y1) / 2}) rotate(-90)">intensity / I₁</text></g>')
for i in range(5):
    out.append(f'<text x="{X0 - 8}" y="{py(i) + 5:.1f}" text-anchor="end">{i}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
