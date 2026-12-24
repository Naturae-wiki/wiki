"""Ion acoustic waves: dispersion and Landau damping.

Left: fluid dispersion relation with cold ions, omega/omega_pi = K/sqrt(1 + K^2), K = k*lambda_D,
with the sound-like limit and the ion plasma frequency. The markers are the two argon waves of the
page. Right: damping rate divided by frequency for long waves in a hydrogen plasma against Te/Ti,
from the root of the kinetic dispersion relation (Te/Ti) Z'(z_i) + Z'(z_e) = 0 for Maxwellians,
where Z is the plasma dispersion function.
Used by content/plasma-physics/waves-and-instabilities/ion-acoustic-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from cmath import exp
from math import log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 350
YB, YT = 285, 35
MASS_RATIO = 1836.15


def z_prime(z):
    """Derivative of the plasma dispersion function, by its power series (|z| below about 5)."""
    term = total = 1.0
    n = 0
    while abs(term) > 1e-17 * abs(total) or n < 40:
        n += 1
        term *= -2 * z * z / (2 * n + 1)
        total += term
    zf = 1j * sqrt(pi) * exp(-z * z) - 2 * z * total
    return -2 * (1 + z * zf)


def damping(tau):
    """-Im(omega)/Re(omega) at temperature ratio tau = Te/Ti, by the secant method."""
    def f(z):  # z = omega / (k sqrt(2 Ti/mi))
        return tau * z_prime(z) + z_prime(z / sqrt(tau * MASS_RATIO))
    a = sqrt((tau + 3) / 2) * (1 - (0.4 if tau < 4 else 0.1) * 1j)
    b = a * 1.02
    for _ in range(60):
        fa, fb = f(a), f(b)
        if abs(fb - fa) < 1e-15:
            break
        a, b = b, b - fb * (b - a) / (fb - fa)
    return -b.imag / b.real


def lx(k):
    return 65 + k / 3 * 235


def ly(w):
    return YB - w / 1.2 * (YB - YT)


def rx(t):
    return 410 + log10(t) / log10(20) * 230


def ry(g):
    return YB - g / 0.5 * (YB - YT)


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
         f'height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
         f'fill="{INK}">']
    # --- left: dispersion ---
    o.append(f'<path d="M{lx(0)} {ly(0)}L{lx(1.2):.1f} {ly(1.2):.1f}" stroke="{RED}" '
             'stroke-width="1.8" stroke-dasharray="7 4"/>')
    o.append(f'<path d="M{lx(0)} {ly(1):.1f}H{lx(3)}" stroke="{INK}" stroke-dasharray="2 4"/>')
    pts = " ".join(f"{lx(k / 20):.1f},{ly(k / 20 / sqrt(1 + k * k / 400)):.1f}"
                   for k in range(61))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    k = 0.0661
    o.append(f'<circle cx="{lx(k):.1f}" cy="{ly(k / sqrt(1 + k * k)):.1f}" r="5" fill="{INK}"/>')
    k = 0.661
    o.append(f'<rect x="{lx(k) - 4.5:.1f}" y="{ly(k / sqrt(1 + k * k)) - 4.5:.1f}" width="9" '
             f'height="9" fill="{INK}"/>')
    o.append(f'<path d="M65 {YT}V{YB}H300{"".join(f"M{lx(t):.1f} {YB}v5" for t in range(4))}'
             f'{"".join(f"M65 {ly(t):.1f}h-5" for t in (0, 0.5, 1))}" fill="none" stroke="{INK}"/>')
    for t in range(4):
        o.append(f'<text x="{lx(t):.1f}" y="{YB + 21}" text-anchor="middle">{t}</text>')
    for t in (0, 0.5, 1):
        o.append(f'<text x="56" y="{ly(t) + 5:.1f}" text-anchor="end">{t:g}</text>')
    o.append(f'<text x="{lx(1.24):.1f}" y="{ly(1.12):.1f}" fill="{RED}">constant speed</text>')
    o.append(f'<text x="{lx(1.55):.1f}" y="{ly(0.7):.1f}" fill="{BLUE}">ion wave</text>')
    o.append(f'<text x="{lx(k) + 12:.1f}" y="{ly(0.5):.1f}">1 mm</text>')
    o.append(f'<text x="{lx(0.0661) + 12:.1f}" y="{ly(0.03):.1f}">1 cm</text>')
    o.append(f'<text x="182" y="{YB + 45}" text-anchor="middle">wavenumber × Debye length</text>')
    o.append(f'<text transform="translate(18 {(YT + YB) / 2}) rotate(-90)" text-anchor="middle">'
             'frequency / ion plasma frequency</text>')
    # --- right: damping ---
    pts = " ".join(f"{rx(20 ** (i / 40)):.1f},{ry(damping(20 ** (i / 40))):.1f}" for i in range(41))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    ts = (1, 2, 5, 10, 20)
    o.append(f'<path d="M410 {YT}V{YB}H640{"".join(f"M{rx(t):.1f} {YB}v5" for t in ts)}'
             f'{"".join(f"M410 {ry(g / 10):.1f}h-5" for g in range(6))}" fill="none" '
             f'stroke="{INK}"/>')
    for t in ts:
        o.append(f'<text x="{rx(t):.1f}" y="{YB + 21}" text-anchor="middle">{t}</text>')
    for g in range(6):
        o.append(f'<text x="401" y="{ry(g / 10) + 5:.1f}" text-anchor="end">{g / 10:g}</text>')
    o.append(f'<text x="{rx(2.3):.1f}" y="{ry(0.38):.1f}">equal temperatures:</text>'
             f'<text x="{rx(2.3):.1f}" y="{ry(0.38) + 17:.1f}">7% left after a period</text>')
    o.append(f'<text x="640" y="{ry(0.17):.1f}" text-anchor="end">hot electrons: weak</text>')
    o.append(f'<text x="525" y="{YB + 45}" text-anchor="middle">electron / ion temperature</text>')
    o.append(f'<text transform="translate(365 {(YT + YB) / 2}) rotate(-90)" text-anchor="middle">'
             'damping rate / frequency</text>')
    o.append('</svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
