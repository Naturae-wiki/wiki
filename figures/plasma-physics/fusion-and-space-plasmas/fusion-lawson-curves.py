"""Deuterium-tritium fusion: reactivity and the Lawson condition, against ion temperature.

Left: the Maxwell-averaged D-T reactivity <sigma v>, from the Bosch-Hale (1992) fit.
Right: the product of density n and energy confinement time tau_E needed for a 50:50 D-T plasma
with n_e = n_i = n and T_e = T_i = T, from the power balance
    P_heat + P_alpha = 3 n k_B T / tau_E + P_brems,
with P_alpha = n^2 <sigma v> E_alpha / 4, P_fusion = n^2 <sigma v> E_fusion / 4, Q = P_fusion / P_heat
and P_brems = C_B n^2 sqrt(T) (Z = 1). Curves: ignition (Q infinite) and Q = 1 with bremsstrahlung,
and ignition without it.
Used by content/plasma-physics/fusion-and-space-plasmas/fusion-energy-conditions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/fusion-and-space-plasmas/fusion-lawson-curves.py
"""
from math import exp, log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
KEV = 1.602176634e-16          # J
E_ALPHA, E_FUS = 3.5e3 * KEV, 17.6e3 * KEV
C_B = 5.35e-37                 # W m^3 keV^-1/2, bremsstrahlung of a Z = 1 plasma


def sigv(T):
    """D-T reactivity in m^3/s at ion temperature T in keV (Bosch and Hale 1992)."""
    bg, mrc2 = 34.3827, 1124656.0
    c1, c2, c3, c4, c5, c6, c7 = (1.17302e-9, 1.51361e-2, 7.51886e-2, 4.60643e-3, 1.35e-2,
                                  -1.0675e-4, 1.366e-5)
    th = T / (1 - T * (c2 + T * (c4 + T * c6)) / (1 + T * (c3 + T * (c5 + T * c7))))
    xi = (bg**2 / (4 * th)) ** (1 / 3)
    return c1 * th * sqrt(xi / (mrc2 * T**3)) * exp(-3 * xi) * 1e-6


def ntau(T, Q=None, brems=True):
    """Required n tau_E in s/m^3, or None where the balance cannot be met."""
    gain = sigv(T) * (E_ALPHA + (E_FUS / Q if Q else 0)) / 4
    net = gain - (C_B * sqrt(T) if brems else 0)
    return 3 * T * KEV / net if net > 0 else None


W, H, TOP, BOT, WIDE = 660, 300, 22, 240, 230
TS = [10 ** (log10(2) + i * (2 - log10(2)) / 120) for i in range(121)]   # 2 to 100 keV


def logaxes(left, ylo, yhi, ylabel):
    def at(T, y):
        x = left + (log10(T) - log10(2)) / (2 - log10(2)) * WIDE
        return round(x), round(BOT - (log10(y) - ylo) / (yhi - ylo) * (BOT - TOP))
    out = [f'<path d="M{left} {TOP}V{BOT}H{left + WIDE}" fill="none" stroke="{INK}"/>']
    for T in (2, 5, 10, 20, 50, 100):
        x = at(T, 10**ylo)[0]
        out.append(f'<path d="M{x} {BOT}v4" stroke="{INK}"/>'
                   f'<text x="{x}" y="{BOT + 17}" text-anchor="middle">{T}</text>')
    for e in range(ylo, yhi + 1):
        y = at(2, 10**e)[1]
        out.append(f'<path d="M{left} {y}h-4" stroke="{INK}"/>'
                   f'<text x="{left - 6}" y="{y + 4}" text-anchor="end">10'
                   f'<tspan dy="-5" font-size="9">{e}</tspan></text>')
    out.append(f'<text x="{left + WIDE // 2}" y="{BOT + 38}" text-anchor="middle">'
               f'temperature (keV)</text>'
               f'<text transform="translate({left - 44} {(TOP + BOT) // 2}) rotate(-90)" '
               f'text-anchor="middle">{ylabel}</text>')
    return out, at


def poly(at, pts, col, dash="", width=2):
    s = " ".join(f"{at(T, y)[0]},{at(T, y)[1]}" for T, y in pts)
    st = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="{width}"{st}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

ax, at = logaxes(70, -25, -21, "&lt;σv&gt; (m³/s)")
out += ax
out.append(poly(at, [(T, sigv(T)) for T in TS], BLUE))
x, y = at(10, sigv(10))
out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{BLUE}"/>'
           f'<text x="{x + 8}" y="{y + 16}" fill="{BLUE}" font-size="11">'
           f'{sigv(10):.2g} at 10 keV</text>'.replace("e-22", " × 10⁻²²"))

ax, at = logaxes(410, 19, 22, "n τ_E (s/m³)")
out += ax
curves = [(None, True, RED, "", "ignition"), (1, True, GREEN, "7 4", "Q = 1"),
          (None, False, INK, "2 3", "ignition, no radiation loss")]
for Q, br, col, dash, _ in curves:
    pts = [(T, ntau(T, Q, br)) for T in TS]
    pts = [(T, v) for T, v in pts if v is not None and v < 1e22]
    out.append(poly(at, pts, col, dash))
# minimum of the ignition curve
Tm = min(TS, key=lambda T: ntau(T) or 1e99)
x, y = at(Tm, ntau(Tm))
out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{RED}"/>')
for i, (Q, br, col, dash, label) in enumerate(curves):
    yy = TOP + 16 + 16 * i
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M500 {yy - 4}h22" stroke="{col}" stroke-width="2"{st}/>'
               f'<text x="527" y="{yy}" font-size="10">{label}</text>')
out.append(f'<circle cx="511" cy="{TOP + 60}" r="4" fill="{RED}"/>'
           f'<text x="527" y="{TOP + 64}" font-size="10">lowest ignition n τ_E</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
