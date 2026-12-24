"""Which terms of the generalized Ohm's law matter at which length scale.

Sizes of the Hall, electron-inertia and resistive terms relative to u x B, for flows at the
Alfven speed varying over a length L, in a plasma with n = 1e15 m^-3, T = 1e6 K, B = 0.01 T
(solar-corona-like): d_i/L, (d_e/L)^2 and eta/(mu0 v_A L).
Used by content/plasma-physics/magnetohydrodynamics/mhd-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
E, ME, MP, EPS0, MU0, C, KB = (1.602177e-19, 9.10938e-31, 1.672622e-27, 8.854188e-12,
                               1.256637e-6, 2.997925e8, 1.380649e-23)
N, T, B, LN_LAMBDA = 1e15, 1e6, 0.01, 20

d_i = C / sqrt(N * E**2 / (EPS0 * MP))
d_e = C / sqrt(N * E**2 / (EPS0 * ME))
v_a = B / sqrt(MU0 * N * MP)
eta = 0.51 * sqrt(ME) * E**2 * LN_LAMBDA / (3 * EPS0**2 * (2 * pi * KB * T) ** 1.5)  # Spitzer

W, H = 660, 370
XL, XR, YT, YB = 80, 500, 30, 310
X_MIN, X_MAX, Y_MIN, Y_MAX = -2, 8, -22, 4   # powers of ten


def px(e):
    return XL + (e - X_MIN) / (X_MAX - X_MIN) * (XR - XL)


def py(e):
    return YB - (e - Y_MIN) / (Y_MAX - Y_MIN) * (YB - YT)


def power(e, x, y):
    """10 to the power e, starting at column x: two texts, so no renderer misplaces the exponent."""
    return (f'<text x="{x:.1f}" y="{y:.1f}">10</text>'
            f'<text x="{x + 17:.1f}" y="{y - 6:.1f}" font-size="11">{str(e).replace("-", "−")}</text>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
xi = px(log10(d_i))
o.append(f'<rect x="{xi:.1f}" y="{YT}" width="{XR - xi:.1f}" height="{YB - YT}" fill="{GREEN}" '
         'fill-opacity="0.12"/>')
o.append(f'<path d="M{xi:.1f} {YT}V{YB}M{px(7):.1f} {YT}V{YB}" stroke="{INK}" '
         'stroke-dasharray="2 4"/>')
o.append(f'<path d="M{XL} {py(0):.1f}H{XR}" stroke="{INK}" stroke-width="2.4"/>')
CURVES = ((lambda x: log10(d_i) - x, BLUE, "", "Hall term"),
          (lambda x: 2 * (log10(d_e) - x), RED, "8 4", "electron inertia"),
          (lambda x: log10(eta / (MU0 * v_a)) - x, INK, "2 4", "resistive term"))
for f, color, dash, name in CURVES:
    style = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="M{XL} {py(f(X_MIN)):.1f}L{XR} {py(f(X_MAX)):.1f}" stroke="{color}" '
             f'stroke-width="2.4"{style}/>')
    o.append(f'<text x="{XR + 8}" y="{py(f(X_MAX)) + 5:.1f}" fill="{color}">{name}</text>')
o.append(f'<text x="{XR + 8}" y="{py(0) + 5:.1f}">u × B term</text>')
o.append(f'<text x="{(xi + px(7)) / 2:.1f}" y="{py(1.9):.1f}" text-anchor="middle" fill="{GREEN}">'
         'ideal MHD works here</text>')
o.append(f'<text x="{xi:.1f}" y="{YT - 9}" text-anchor="middle">ion skin depth, 7 m</text>')
o.append(f'<text x="{px(7):.1f}" y="{YT - 9}" text-anchor="middle">coronal loop</text>')
ticks = "".join(f"M{px(e):.1f} {YB}v5" for e in range(X_MIN, X_MAX + 1))
ticks += "".join(f"M{XL} {py(e):.1f}h-5" for e in range(-20, 5, 4))
o.append(f'<path d="M{XL} {YT}V{YB}H{XR}{ticks}" fill="none" stroke="{INK}"/>')
for e in range(X_MIN, X_MAX + 1, 2):
    o.append(power(e, px(e) - 12, YB + 23))
for e in range(-20, 5, 4):
    o.append(power(e, XL - 50, py(e) + 6))
o.append(f'<text x="{(XL + XR) / 2}" y="{YB + 46}" text-anchor="middle">'
         'length L over which the flow and the field vary (m)</text>')
o.append(f'<text transform="translate(18 {(YT + YB) / 2}) rotate(-90)" text-anchor="middle">'
         'size relative to u × B</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
