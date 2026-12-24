"""Tunnelling of an electron through a rectangular barrier of height 2 eV.

Left: probability density of the stationary scattering state for E = 1 eV and barrier width 0.5 nm.
Right: exact transmission probability against energy for widths 0.5 nm and 1.0 nm.
Used by content/quantum-mechanics/one-dimensional-problems/potential-barrier-and-tunneling.md.

Run: python figures/quantum-mechanics/one-dimensional-problems/barrier-transmission.py
"""

from math import cos, exp, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
C = 0.0380998                # hbar^2 / (2 m_e) in eV nm^2
V0 = 2.0                     # eV
Y0, Y1 = 260, 34


def poly(points, style):
    """Polyline through pixel points."""
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" {style}/>'


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       'stroke-linejoin="round">']


def transmission(e, a):
    """Exact transmission probability at energy e (eV) for barrier width a (nm)."""
    if abs(e - V0) < 1e-9:
        return 1 / (1 + V0 * a * a / (4 * C))
    if e < V0:
        s = (exp(sqrt((V0 - e) / C) * a) - exp(-sqrt((V0 - e) / C) * a)) / 2
        return 1 / (1 + V0 ** 2 * s * s / (4 * e * (V0 - e)))
    return 1 / (1 + V0 ** 2 * sin(sqrt((e - V0) / C) * a) ** 2 / (4 * e * (e - V0)))


# --- Left: |psi|^2 for a wave of unit amplitude arriving from the left ---
E, A = 1.0, 0.5
K, KAP = sqrt(E / C), sqrt((V0 - E) / C)
T = transmission(E, A)


def density(x):
    """|psi|^2, built backwards from the transmitted wave, whose density is T."""
    if x >= A:
        return T
    y = min(x, 0) if x < 0 else x - A
    if x >= 0:
        ch, sh = (exp(KAP * y) + exp(-KAP * y)) / 2, (exp(KAP * y) - exp(-KAP * y)) / 2
        return T * (ch * ch + (K / KAP * sh) ** 2)
    ch, sh = (exp(KAP * A) + exp(-KAP * A)) / 2, -(exp(KAP * A) - exp(-KAP * A)) / 2
    p, dp = complex(ch, K / KAP * sh), complex(KAP * sh, K * ch)   # psi and psi' at x = 0
    return T * abs(p * cos(K * x) + dp * sin(K * x) / K) ** 2


def px(x):
    return 48 + (x + 1.5) / 2.9 * 262


def py(d):
    return Y0 - d / 4.3 * (Y0 - Y1)


out.append(f'<rect x="{px(0):.1f}" y="{Y1}" width="{px(A) - px(0):.1f}" height="{Y0 - Y1}" fill="{INK}" opacity="0.14"/>')
out.append(f'<path d="M48 {Y1}V{Y0}H310" fill="none" stroke="{INK}"/>')
out.append(poly([(px(j / 80), py(density(j / 80))) for j in range(-120, 113)], f'stroke="{RED}" stroke-width="2"'))
for d in range(5):
    out.append(f'<path d="M48 {py(d):.1f}h-4" stroke="{INK}"/>' + text(41, py(d) + 4, d, 'text-anchor="end"'))
for x, lab in ((-1, "−1"), (0, "0"), (0.5, "0.5"), (1, "1")):
    out.append(f'<path d="M{px(x):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(x), Y0 + 18, lab, 'text-anchor="middle"'))
out.append(text(179, Y0 + 38, 'position x (nm)', 'text-anchor="middle"'))
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">|ψ|² (incident wave = 1)</text>')
out.append(text(px(0.25), Y1 + 15, "barrier", 'text-anchor="middle"'))
out.append(text(px(0.95), py(T) - 28, "transmitted:", 'text-anchor="middle"'))
out.append(text(px(0.95), py(T) - 12, f'T = {T:.4f}', 'text-anchor="middle"'))
out.append(text(179, 18, 'E = 1 eV, V₀ = 2 eV', 'text-anchor="middle"'))


# --- Right: T(E) ---
def ex(e):
    return 380 + e / 6 * 260


def ty(t):
    return Y0 - t * (Y0 - Y1)


out.append(f'<path d="M380 {Y1}V{Y0}H640" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{ex(V0):.1f} {Y1}V{Y0}" stroke="{INK}" stroke-dasharray="1 3"/>')
for a, color, dash in ((0.5, RED, ""), (1.0, BLUE, ' stroke-dasharray="6 3"')):
    pts = [(ex(e), ty(transmission(e, a))) for e in (0.0001 + 0.04 * j for j in range(150))]
    out.append(poly(pts, f'stroke="{color}" stroke-width="2"{dash}'))
for e in range(7):
    out.append(f'<path d="M{ex(e):.1f} {Y0}v4" stroke="{INK}"/>' + text(ex(e), Y0 + 18, e, 'text-anchor="middle"'))
for t in (0, 0.5, 1):
    out.append(f'<path d="M380 {ty(t):.1f}h-4" stroke="{INK}"/>' + text(373, ty(t) + 4, t, 'text-anchor="end"'))
out.append(text(510, Y0 + 38, 'energy E (eV)', 'text-anchor="middle"'))
out.append(f'<text transform="translate(346 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">transmission T</text>')
out.append(f'<path d="M520 190h26" stroke="{RED}" stroke-width="2"/>' + text(552, 194, 'a = 0.5 nm'))
out.append(f'<path d="M520 210h26" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 3"/>' + text(552, 214, 'a = 1.0 nm'))
out.append(text(ex(V0), 22, 'E = V₀', 'text-anchor="middle"'))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
