"""One state, a Gaussian wave packet of an electron, in the position and momentum representations.

Mean momentum p0 = hbar k0 with kinetic energy p0^2/2m = 1 eV, position spread s = 0.5 nm.
Left: real part of psi(x) (solid) inside the envelope +-|psi(x)| (dashed). Right: |phi|^2 against
the wavenumber p/hbar, a Gaussian centred on k0 with spread 1/(2s) = 1 per nm.
Used by content/quantum-mechanics/postulates-and-formalism/position-and-momentum-representations.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/wave-packet-two-representations.py
"""
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
HBAR, ME, EV = 1.054571818e-34, 9.1093837e-31, 1.602176634e-19
K0 = sqrt(2 * ME * EV) / HBAR * 1e-9     # 1/nm
S = 0.5                                  # nm
SK = 1 / (2 * S)                         # 1/nm
W, H = 720, 320
YM, SY = 145, 120                        # left plot: row of zero, pixels per nm^(-1/2)
YB, SP = 265, 500                        # right plot: baseline, pixels per nm of |phi|^2


def env(x):
    return (2 * pi * S * S) ** -0.25 * exp(-x * x / (4 * S * S))


def lx(x):
    return 190 + 72 * x


def rx(k):
    return 420 + 28 * k


def text(x, y, s, colour=INK, anchor="middle", size=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def curve(f, a, b, n, colour, width=2.0, dash=""):
    pts = " ".join("%.1f,%.1f" % f(a + (b - a) * i / n) for i in range(n + 1))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']
# Left: position representation
out.append(f'<path d="M{lx(-2.2):.1f} {YM}H{lx(2.2):.1f}M{lx(-2.2):.1f} {YB}H{lx(2.2):.1f}' +
           "".join(f"M{lx(i):.1f} {YB}v5" for i in range(-2, 3)) + f'" stroke="{INK}" fill="none"/>')
out += [text(lx(i), YB + 19, str(i).replace("-", "−"), size=11) for i in range(-2, 3)]
for sign in (1, -1):
    out.append(curve(lambda x: (lx(x), YM - sign * SY * env(x)), -2.2, 2.2, 60, BLUE, 1.6, "6 4"))
out.append(curve(lambda x: (lx(x), YM - SY * env(x) * cos(K0 * x)), -2.2, 2.2, 176, RED))
out += [text(lx(0), YB + 42, 'position x (nm)'), text(lx(0), 20, "position representation", size=14),
        text(lx(0.75), 70, '±|ψ(x)|', BLUE, "start"),
        text(lx(-1.05), 72, 'Re ψ(x)', RED, "end"),
        f'<path d="M{lx(-1.0):.1f} 76L{lx(-0.11):.1f} 90" stroke="{RED}" fill="none"/>']
lam = 2 * pi / K0                        # distance between neighbouring crests
y = YM + 95
out.append(f'<path d="M{lx(0):.1f} {y}H{lx(lam):.1f}M{lx(0):.1f} {y - 5}v10M{lx(lam):.1f} {y - 5}v10" stroke="{INK}"/>')
out.append(text(lx(lam) + 8, y + 4, f'h/p₀ = {lam:.2f} nm', INK, "start", 12))
# Right: momentum representation
out.append(f'<path d="M{rx(0)} {YB}H{rx(9.6):.1f}' + "".join(f"M{rx(i)} {YB}v5" for i in range(0, 10)) +
           f'" stroke="{INK}" fill="none"/>')
out += [text(rx(i), YB + 19, str(i), size=11) for i in range(0, 10, 2)]


def dens(k):
    return exp(-(k - K0) ** 2 / (2 * SK * SK)) / (SK * sqrt(2 * pi))


out.append(curve(lambda k: (rx(k), YB - SP * dens(k)), 0, 9.6, 96, GREEN, 2.2))
ys = YB - SP * dens(K0 + SK)
out.append(f'<path d="M{rx(K0):.1f} {YB}V{YB - SP * dens(K0):.1f}" stroke="{INK}" stroke-dasharray="3 3"/>')
out.append(f'<path d="M{rx(K0):.1f} {ys:.1f}H{rx(K0 + SK):.1f}M{rx(K0 + SK):.1f} {ys - 5:.1f}v10" stroke="{INK}"/>')
out += [text(rx(4.8), YB + 42, 'momentum p / ħ (nm⁻¹)'),
        text(rx(4.8), 20, "momentum representation", size=14),
        text(rx(K0), 55, f'p₀/ħ = {K0:.2f} nm⁻¹', size=12),
        text(rx(K0 + SK) + 8, ys + 1, f'Δp/ħ = {SK:g} nm⁻¹', INK, "start", 12),
        text(rx(2.9), 170, '|φ(p)|²', GREEN, "end")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
