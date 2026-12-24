"""Bound state and transmission of a delta potential, compared with narrow wells of equal area.

Strength alpha = 0.5 eV nm, electron. Left: normalized bound states of the delta well and of a
square well 0.2 nm wide and 2.5 eV deep. Right: transmission of the delta potential (either sign)
and of a well and a barrier 0.1 nm wide and 5 eV deep or high.
Used by content/quantum-mechanics/one-dimensional-problems/delta-potential.md.

Run: python figures/quantum-mechanics/one-dimensional-problems/delta-potential-states.py
"""

from cmath import sin as csin, sqrt as csqrt
from math import cos, exp, sqrt, tan
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
C = 0.0380998                # hbar^2 / (2 m_e) in eV nm^2
ALPHA = 0.5                  # eV nm
K0 = ALPHA / (2 * C)         # decay constant of the delta bound state, 1/nm
E0 = C * K0 ** 2             # its binding energy, eV
Y0, Y1 = 262, 34


def poly(points, style):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


MID = 'text-anchor="middle"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']

# --- Left: bound states ---
L = 0.2
lo, hi = 0.0, sqrt(ALPHA / L / C)          # wavenumber inside the well: k tan(kL/2) = kappa
for _ in range(60):
    k = (lo + hi) / 2
    if k * tan(k * L / 2) < sqrt(ALPHA / L / C - k * k):
        lo = k
    else:
        hi = k
kap = sqrt(ALPHA / L / C - k * k)
amp = 1 / sqrt(L / 2 + 1 / kap)


def well(x):
    x = abs(x)
    return amp * cos(k * x) if x < L / 2 else amp * cos(k * L / 2) * exp(-kap * (x - L / 2))


def px(x):
    return 48 + (x + 0.6) / 1.2 * 262


def py(p):
    return Y0 - p / 2.8 * (Y0 - Y1)


out.append(f'<rect x="{px(-L / 2):.1f}" y="{Y1}" width="{px(L / 2) - px(-L / 2):.1f}" height="{Y0 - Y1}" fill="{INK}" opacity="0.1"/>')
out.append(f'<path d="M48 {Y1}V{Y0}H310" fill="none" stroke="{INK}"/>')
out.append(poly([(px(j / 100), py(sqrt(K0) * exp(-K0 * abs(j / 100)))) for j in range(-60, 61)], f'stroke="{RED}" stroke-width="2.2"'))
out.append(poly([(px(j / 100), py(well(j / 100))) for j in range(-60, 61)], f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 3"'))
for x in (-0.4, -0.2, 0, 0.2, 0.4):
    out.append(f'<path d="M{px(x):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(x), Y0 + 18, f"{x:g}".replace("-", "−"), MID))
for p in (0, 1, 2):
    out.append(f'<path d="M48 {py(p):.1f}h-4" stroke="{INK}"/>' + text(41, py(p) + 4, p, 'text-anchor="end"'))
out.append(text(179, Y0 + 40, "position x (nm)", MID))
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)" {MID}>wave function ψ (nm⁻¹ᐟ²)</text>')
out.append(text(179, 20, "bound state", MID))
out.append(f'<path d="M222 58h24" stroke="{RED}" stroke-width="2.2"/>' + text(251, 62, "delta"))
out.append(f'<path d="M222 78h24" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 3"/>' + text(251, 82, "well 0.2 nm"))


# --- Right: transmission ---
def square(e, v0, a):
    """Transmission of a square barrier (v0 > 0) or well (v0 < 0) of width a."""
    q = csqrt((e - v0) / C)
    return 1 / (1 + (v0 * v0 * csin(q * a) ** 2 / (4 * e * (e - v0))).real)


def ex(e):
    return 380 + e / 10 * 260


def ty(t):
    return Y0 - t * (Y0 - Y1)


es = [0.003 + 0.1001 * j for j in range(100)]
out.append(f'<path d="M380 {Y1}V{Y0}H640" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M380 {ty(0.5):.1f}H{ex(E0):.1f}V{Y0}" fill="none" stroke="{INK}" stroke-dasharray="1 3"/>')
out.append(poly([(ex(e), ty(square(e, -ALPHA / 0.1, 0.1))) for e in es], f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 3"'))
out.append(poly([(ex(e), ty(square(e, ALPHA / 0.1, 0.1))) for e in es], f'stroke="{GREEN}" stroke-width="2" stroke-dasharray="2 3"'))
out.append(poly([(ex(e), ty(e / (e + E0))) for e in es], f'stroke="{RED}" stroke-width="2.2"'))
for e in (0, 2, 4, 6, 8, 10):
    out.append(f'<path d="M{ex(e):.1f} {Y0}v4" stroke="{INK}"/>' + text(ex(e), Y0 + 18, e, MID))
for t in (0, 0.5, 1):
    out.append(f'<path d="M380 {ty(t):.1f}h-4" stroke="{INK}"/>' + text(373, ty(t) + 4, t, 'text-anchor="end"'))
out.append(text(510, Y0 + 40, "energy E (eV)", MID))
out.append(f'<text transform="translate(346 {(Y0 + Y1) / 2:.0f}) rotate(-90)" {MID}>transmission T</text>')
out.append(text(510, 20, "scattering", MID))
for y, color, dash, lab in ((190, RED, "", "delta, either sign"), (210, BLUE, "6 3", "well 0.1 nm"), (230, GREEN, "2 3", "barrier 0.1 nm")):
    out.append(f'<path d="M488 {y}h26" stroke="{color}" stroke-width="2" stroke-dasharray="{dash or "none"}"/>' + text(520, y + 4, lab))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
