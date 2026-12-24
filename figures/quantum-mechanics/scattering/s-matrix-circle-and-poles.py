"""S-matrix element S_0 of the neutron-proton square well of the phase-shifts page (R = 2.1 fm).
Left: S_0 in the complex plane for several energies; it stays on the unit circle for the real
well and moves inside when an absorptive part -i W, W = 10 MeV, is added.
Right: poles of S_0 in the complex k plane, on the imaginary axis (deuteron) and in the lower half.
Used by content/quantum-mechanics/scattering/s-matrix.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/scattering/s-matrix-circle-and-poles.py
"""
from cmath import exp, sqrt as csqrt, tan as ctan
from math import cos, pi, sin, sqrt, tan
from pathlib import Path

from scipy.constants import e, hbar, m_n, m_p
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
C = hbar**2 / (2 * m_n * m_p / (m_n + m_p)) / e / 1e6 * 1e30   # hbar^2 / 2 mu in MeV fm^2
R, BIND = 2.1, 2.2246
V0 = brentq(lambda v: sqrt((v - BIND) / C) / tan(sqrt((v - BIND) / C) * R) + sqrt(BIND / C),
            BIND + C * (pi / 2 / R) ** 2 + 1e-6, BIND + C * (pi / R) ** 2 - 1e-6)


def s0(en, w=0.0):
    """S_0 at centre-of-mass energy en (MeV) for the well -(V0 + i w)."""
    k, q = sqrt(en / C), csqrt((en + V0 + 1j * w) / C)
    ld = q / ctan(q * R)
    return exp(-2j * k * R) * (ld + 1j * k) / (ld - 1j * k)


def pole(k):
    """Newton iteration for q cot(qR) = i k, starting from k."""
    def f(z):
        q = csqrt(z * z + V0 / C)
        return q / ctan(q * R) - 1j * z
    for _ in range(200):
        k -= f(k) * 2e-6 / (f(k + 1e-6) - f(k - 1e-6))
    return k


CX, CY, RAD = 165, 172, 118
KX, KY, SC = 520, 104, 34.0


def zx(z):
    return CX + RAD * z.real, CY - RAD * z.imag


def kx(z):
    return KX + SC * z.real, KY - SC * z.imag


def main():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    o.append(f'<g fill="none" stroke="{INK}"><circle cx="{CX}" cy="{CY}" r="{RAD}" stroke-dasharray="2 3"/>'
             f'<path d="M{CX - RAD - 18} {CY}H{CX + RAD + 26}M{CX} {CY + RAD + 14}V{CY - RAD - 14}"/>')
    es = [0.01 * 5000 ** (i / 70) for i in range(71)]
    for w, col, st in ((0, RED, 'stroke-width="2.4"'), (10, BLUE, 'stroke-width="1.8" stroke-dasharray="6 4"')):
        pts = [zx(s0(v, w)) for v in es]
        o.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" stroke="{col}" {st}/>')
    o.append("</g>")
    for v, dx, dy, anc in ((1, -8, -6, "end"), (10, -9, 18, "end"), (50, 8, 14, "start")):
        x, y = zx(s0(v))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{RED}"/>'
                 f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" fill="{RED}">{v}</text>')
        x, y = zx(s0(v, 10))
        o.append(f'<rect x="{x - 3.5:.1f}" y="{y - 3.5:.1f}" width="7" height="7" fill="{BLUE}"/>')
    o.append(f'<text x="{CX + RAD + 4}" y="{CY + 16}">1</text><text x="{CX + 6}" y="{CY - RAD - 5}">i</text>')
    o.append(f'<text x="{CX + RAD + 6}" y="{CY - 6}">Re S₀</text>'
             f'<text x="{CX - 6}" y="{CY - RAD - 5}" text-anchor="end">Im S₀</text>')
    o.append(f'<path d="M20 14h28" stroke="{RED}" stroke-width="2.4"/><text x="54" y="18">real well</text>'
             f'<path d="M136 14h28" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="6 4"/>'
             f'<text x="170" y="18">with absorption</text>')
    o.append(f'<text x="{CX}" y="{H - 8}" text-anchor="middle">numbers: energy in MeV</text>')
    # right panel: k plane
    o.append(f'<rect x="{KX - 145}" y="{KY}" width="290" height="190" fill="#e9e4da"/>')
    o.append(f'<path d="M{KX - 145} {KY}H{KX + 145}M{KX} {KY + 190}V34" fill="none" stroke="{INK}"/>'
             + f'<path d="' + "".join(f"M{KX + SC * n:.1f} {KY - 3}v6" for n in range(-4, 5) if n)
             + "".join(f"M{KX - 3} {KY - SC * n:.1f}h6" for n in (1, -1, -2, -3, -4, -5)) + f'" stroke="{INK}"/>')
    for n in (-4, -2, 2, 4):
        o.append(f'<text x="{KX + SC * n:.1f}" y="{KY + 18}" text-anchor="middle">{str(n).replace("-", "−")}</text>')
    for n in (1, -2, -4):
        o.append(f'<text x="{KX - 8}" y="{KY - SC * n + 4:.1f}" text-anchor="end">{str(n).replace("-", "−")}</text>')
    for z in POLES:
        x, y = kx(z)
        col = RED if z.imag > 0 else BLUE
        if z.imag > 0:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{col}"/>')
        else:
            o.append(f'<path d="M{x - 5:.1f} {y - 5:.1f}l10 10m0 -10l-10 10" stroke="{col}" stroke-width="2.4"/>')
    x, y = kx(POLES[0])
    o.append(f'<text x="{x + 12:.1f}" y="{y - 8:.1f}" fill="{RED}">bound state (deuteron)</text>')
    o.append(f'<text x="{KX + 6}" y="42">Im k (fm⁻¹)</text><text x="{KX + 145}" y="{KY + 66}" text-anchor="end">Re k (fm⁻¹)</text>')
    o.append(f'<text x="{KX}" y="{H - 8}" text-anchor="middle">poles of S₀ in the complex k plane</text>')
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


def find_poles():
    found = [pole(0.2j)]
    for a in range(0, 23):
        for b in range(1, 30):
            try:
                z = pole(complex(a * 0.2 + 0.01, -b * 0.2))
            except (OverflowError, ZeroDivisionError):
                continue
            q = csqrt(z * z + V0 / C)
            if (z.imag < 0 and abs(z.real) < 4.2 and z.imag > -5.4 and abs(q) > 1e-3
                    and abs(q / ctan(q * R) - 1j * z) < 1e-8 and all(abs(z - f) > 1e-3 for f in found)):
                found.append(z)
                if abs(z.real) > 1e-3:
                    found.append(complex(-z.real, z.imag))
    return found


POLES = find_poles()
if __name__ == "__main__":
    main()
