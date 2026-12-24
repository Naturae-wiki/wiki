"""A translated Gaussian packet in position and in momentum.

Left: the real part of psi(x) and of (T(a) psi)(x) = psi(x - a), with the envelopes. Right: the
momentum density |phi(p)|^2, which the translation leaves alone, and the phase -p a / hbar by
which it multiplies phi(p). Width sigma, mean momentum 5 hbar/sigma, shift a = 6 sigma on the
left; on the right the phase is drawn for a = 0.5 sigma so that it fits.
Used by content/quantum-mechanics/symmetries/translations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/symmetries/translated-packet.py
"""
from math import cos, exp
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 290
K0, A, A_PHASE = 5.0, 6.0, 0.5     # in units of 1/sigma, sigma, sigma
Y0, AMP = 140, 78                  # left panel: axis row, height of the envelope


def px(x):
    return 20 + (x + 3.3) / 12.6 * 350


def psi(x):
    """Envelope and real part, with the peak scaled to 1."""
    g = exp(-x * x / 4)
    return g, g * cos(K0 * x)


def qx(k):
    return 440 + (k - 2) / 6 * 210


def phase_y(ph):
    """Right panel: phase in rad (0 to -4) -> pixel row."""
    return 60 + -ph / 4 * 170


def poly(pts, extra):
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" {extra}/>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<path d="M20 {Y0}H374" stroke="{INK}" stroke-width="0.8"/>')
o.append(f'<text x="380" y="{Y0 + 4}">x</text>')
for shift, col, dash in ((0, BLUE, ""), (A, RED, ' stroke-dasharray="5 2"')):
    xs = [-3.2 + 0.05 * i for i in range(129)]
    o.append(poly([(px(x + shift), Y0 - AMP * psi(x)[1]) for x in xs],
                  f'stroke="{col}" stroke-width="1.8"{dash}'))
    for s in (1, -1):
        o.append(poly([(px(x + shift), Y0 - s * AMP * psi(x)[0]) for x in xs[::4]],
                      f'stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"'))
o.append(f'<path d="M{px(0):.1f} 236H{px(A):.1f}m-7 -4l7 4l-7 4M{px(0):.1f} 226v20M{px(A):.1f} 226v20" '
         f'stroke="{INK}" fill="none"/>')
o.append(f'<text x="{px(A / 2):.1f}" y="256" text-anchor="middle">shift a</text>')
o.append(f'<text x="{px(0):.1f}" y="48" text-anchor="middle" fill="{BLUE}">ψ(x)</text>')
o.append(f'<text x="{px(A):.1f}" y="48" text-anchor="middle" fill="{RED}">'
         'ψ(x − a)</text>')
o.append('<text x="195" y="18" text-anchor="middle">position: the packet moves</text>')
# Right panel
o.append('<text x="545" y="18" text-anchor="middle">momentum: only the phase changes</text>')
o.append(f'<path d="M440 60V230H650V60" stroke="{INK}" fill="none"/>')
ks = [2 + 0.1 * i for i in range(61)]
o.append(poly([(qx(k), 230 - 140 * exp(-2 * (k - K0) ** 2)) for k in ks], f'stroke="{BLUE}" stroke-width="2"'))
o.append(poly([(qx(k), phase_y(-k * A_PHASE)) for k in (2, 8)],
              f'stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"'))
for k in range(2, 9):
    o.append(f'<path d="M{qx(k):.1f} 230v4" stroke="{INK}"/>')
    o.append(f'<text x="{qx(k):.1f}" y="247" text-anchor="middle">{k}</text>')
for n in range(5):
    o.append(f'<path d="M650 {phase_y(-n):.1f}h4" stroke="{INK}"/>')
    o.append(f'<text x="657" y="{phase_y(-n) + 4:.1f}">{"−" if n else ""}{n}</text>')
o.append('<text x="545" y="266" text-anchor="middle">p in units of ħ/σ</text>')
o.append(f'<text x="452" y="146" fill="{BLUE}">|φ(p)|²</text>')
o.append(f'<text x="462" y="54" fill="{RED}">phase −pa/ħ (rad), a = σ/2</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
