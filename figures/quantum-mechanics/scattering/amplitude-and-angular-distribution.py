"""Left: a plane wave and the scattered spherical wave around a localized target, with a detector.
Right: |f|^2 for the model amplitude f = (4 + 3 cos theta) fm of the worked example, and what one
would get by adding the two squares without the interference term.
Used by content/quantum-mechanics/scattering/scattering-cross-section.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/amplitude-and-angular-distribution.py
"""
from math import cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 320
CX, CY = 170, 170                  # target
X0, X1, Y0, Y1 = 420, 660, 262, 40  # right plot
SMAX = 50.0


def pt(r, deg):
    return CX + r * cos(radians(deg)), CY - r * sin(radians(deg))


def arc(r, a, b):
    (xa, ya), (xb, yb) = pt(r, a), pt(r, b)
    big = int(b - a > 180)
    return f"M{xa:.1f} {ya:.1f}A{r} {r} 0 {big} 0 {xb:.1f} {yb:.1f}"


def px(t):
    return X0 + t / 180 * (X1 - X0)


def py(s):
    return Y0 - s / SMAX * (Y0 - Y1)


def curve(fn):
    return "M" + "L".join(f"{px(t):.1f} {py(fn(cos(radians(t)))):.1f}" for t in range(0, 181, 4))


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">']
# incoming wavefronts and arrow
o.append(f'<path d="{"".join(f"M{x} 95V245" for x in range(16, 125, 18))}" stroke="{BLUE}" stroke-width="1.6"/>')
o.append(f'<path d="M20 268h70m-8 -4l8 4l-8 4" stroke="{BLUE}" stroke-width="1.6"/>')
# outgoing wavefronts, same spacing (same wavelength)
o.append(f'<path d="{"".join(arc(r, -100, 100) for r in range(30, 121, 18))}" stroke="{RED}" '
         'stroke-width="1.4" stroke-dasharray="6 3"/>')
# z axis and direction of detection
o.append(f'<path d="M{CX} {CY}H338m-7 -4l7 4l-7 4"/>')
a, b = pt(0, 50), pt(150, 50)
o.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}"/>')
e1, e2 = pt(152, 44), pt(152, 56)
o.append(f'<path d="M{CX} {CY}L{e1[0]:.1f} {e1[1]:.1f}M{CX} {CY}L{e2[0]:.1f} {e2[1]:.1f}" stroke-dasharray="2 3"/>')
o.append(f'<path d="{arc(153, 43, 57)}" stroke="{GREEN}" stroke-width="7"/>')
o.append(f'<path d="{arc(57, 0, 50)}" stroke-width="1.6"/>')
o.append("</g>")
o.append(f'<circle cx="{CX}" cy="{CY}" r="11" fill="{INK}"/>')
o.append(f'<rect x="225" y="133" width="17" height="17" fill="#fff"/><text x="229" y="146">θ</text>')
o.append(f'<rect x="{CX - 22}" y="186" width="44" height="17" fill="#fff"/>'
         f'<text x="{CX}" y="199" text-anchor="middle">target</text>')
o.append(f'<text x="16" y="86" fill="{BLUE}">incident wave</text>')
o.append(f'<text x="16" y="288" fill="{BLUE}">wave number k</text>')
o.append(f'<text x="196" y="308" fill="{RED}">scattered wave (dashed)</text>')
o.append(f'<text x="342" y="174">z</text>')
o.append(f'<text x="240" y="28" fill="{GREEN}">detector, solid angle dΩ</text>')
# right plot
o.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1}V{Y0}H{X1}'
         + "".join(f"M{px(t):.1f} {Y0}v4" for t in range(0, 181, 45))
         + "".join(f"M{X0} {py(s):.1f}h-4" for s in range(0, 51, 10)) + '"/>')
o.append(f'<path d="{curve(lambda c: (4 + 3 * c) ** 2)}" stroke="{RED}" stroke-width="2.2"/>')
o.append(f'<path d="{curve(lambda c: 16 + 9 * c * c)}" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>')
o.append("</g>")
for t in range(0, 181, 45):
    o.append(f'<text x="{px(t):.1f}" y="{Y0 + 17}" text-anchor="middle">{t}°</text>')
for s in range(0, 51, 10):
    o.append(f'<text x="{X0 - 8}" y="{py(s) + 4:.1f}" text-anchor="end">{s}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 37}" text-anchor="middle">scattering angle θ</text>')
o.append(f'<text transform="translate(384 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
         'dσ/dΩ (fm²/sr)</text>')
o.append(f'<text x="492" y="72" fill="{RED}">|4 + 3 cos θ|²</text>')
o.append(f'<text x="534" y="148" fill="{BLUE}">4² + (3 cos θ)²</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
