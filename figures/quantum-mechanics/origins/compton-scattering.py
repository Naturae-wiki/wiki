"""Compton scattering of a 17.48 keV photon (70.93 pm) by a free electron at rest.

Left: momenta of the incoming photon, the photon scattered at 90 degrees and the electron, to scale.
Right: wavelength shift (h / m c)(1 - cos theta) against the scattering angle theta.
Used by content/quantum-mechanics/origins/compton-scattering.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/origins/compton-scattering.py
"""
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
LC, LAM = 2.42631, 70.93    # electron Compton wavelength and incident wavelength, pm
TH = radians(90)
W, H = 700, 320
Y0 = 262


def shift(deg):
    return LC * (1 - cos(radians(deg)))


def arrow(x1, y1, x2, y2, col, dash=""):
    a = atan2(y2 - y1, x2 - x1)
    bx, by = x2 - 9 * cos(a), y2 - 9 * sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = (f"{x2:.1f},{y2:.1f} {bx - 4 * sin(a):.1f},{by + 4 * cos(a):.1f} "
            f"{bx + 4 * sin(a):.1f},{by - 4 * cos(a):.1f}")
    return (f'<path d="M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}" stroke="{col}" stroke-width="2"{d}/>'
            f'<polygon points="{head}" fill="{col}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: momenta to scale (incoming momentum = S pixels) ---
S, X, Y = 118, 158, 160
p2 = LAM / (LAM + shift(degrees(TH)))
x2, y2 = X + S * p2 * cos(TH), Y - S * p2 * sin(TH)         # scattered photon
ex, ey = X + S * (1 - p2 * cos(TH)), Y + S * p2 * sin(TH)   # electron
phi = atan2(ey - Y, ex - X)
out.append(f'<path d="M{X} {Y}H{X + 140}" stroke="{INK}" stroke-width=".8" stroke-dasharray="2 3"/>')
out.append(f'<path d="M{X + 26} {Y}A26 26 0 0 0 {X + 26 * cos(TH):.1f} {Y - 26 * sin(TH):.1f}'
           f'M{X + 36} {Y}A36 36 0 0 1 {X + 36 * cos(phi):.1f} {Y + 36 * sin(phi):.1f}" '
           f'fill="none" stroke="{INK}"/>')
out.append(arrow(X - S - 8, Y, X - 8, Y, BLUE))
out.append(arrow(X, Y - 6, x2, y2, RED, "7 4"))
out.append(arrow(X, Y, ex, ey, GREEN))
# closing side of the triangle p = p' + p_e, moved to the electron's tip
out.append(arrow(ex, ey, ex + (x2 - X), ey + (y2 - Y), RED, "7 4").replace("<path", '<path opacity=".45"')
           .replace("<polygon", '<polygon opacity=".45"'))
out.append(f'<circle cx="{X}" cy="{Y}" r="5" fill="{INK}"/>')
out.append(f'<g><text x="40" y="{Y - 10}" fill="{BLUE}">photon, p</text>'
           f'<text x="{x2 - 10:.0f}" y="{y2 + 12:.0f}" text-anchor="end" fill="{RED}">scattered photon, p′</text>'
           f'<text x="{ex - 66:.0f}" y="{ey - 28:.0f}" text-anchor="end" fill="{GREEN}">electron, pₑ</text>'
           f'<text x="{ex + 8:.0f}" y="{Y + 60}" fill="{RED}">p′</text>'
           f'<text x="{X + 26}" y="{Y - 20}">θ = 90°</text>'
           f'<text x="{X + 42}" y="{Y + 19}">φ = {degrees(phi):.1f}°</text>'
           f'<text x="{X - 12}" y="{Y + 22}" text-anchor="end">electron at rest</text></g>')


# --- Right: shift against angle ---
def xt(t):
    return 392 + t / 180 * 280


def ys(d):
    return Y0 - d / 5.4 * 230


out.append(f'<path d="M{xt(0)} {ys(5.4):.1f}V{Y0}H{xt(180) + 8}'
           + "".join(f"M{xt(t):.1f} {Y0}v4" for t in range(0, 181, 45))
           + "".join(f"M{xt(0)} {ys(d):.1f}h-4" for d in range(6)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{xt(0)} {ys(0) - 1.5:.1f}H{xt(180):.1f}" stroke="{RED}" stroke-width="3" stroke-dasharray="7 4"/>')
pts = " ".join(f"{xt(t):.1f},{ys(shift(t)):.1f}" for t in range(0, 181, 4))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
for t in (45, 90, 135, 180):
    out.append(f'<circle cx="{xt(t):.1f}" cy="{ys(shift(t)):.1f}" r="4.5" fill="{BLUE}"/>')
    out.append(f'<text x="{xt(t) - 8:.1f}" y="{ys(shift(t)) - 7:.1f}" text-anchor="end">{shift(t):.2f} pm</text>')
out.append(f'<text x="{xt(178):.0f}" y="{Y0 - 10}" text-anchor="end" fill="{RED}">classical wave: no shift</text>')
out.append('<g text-anchor="middle">')
for t in range(0, 181, 45):
    out.append(f'<text x="{xt(t):.1f}" y="{Y0 + 17}">{t}°</text>')
out.append(f'<text x="{xt(90):.0f}" y="{Y0 + 38}">photon scattering angle θ</text>')
out.append(f'<text transform="translate(364 150) rotate(-90)">wavelength shift λ′ − λ (pm)</text></g>')
for d in range(6):
    out.append(f'<text x="{xt(0) - 8}" y="{ys(d) + 4:.1f}" text-anchor="end">{d}</text>')
out.append("</svg>")
# momentum conservation, as a check of the drawing
assert abs(hypot(ex + x2 - X - (X + S), ey + y2 - Y - Y)) < 1e-9
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
