"""Slowing down of neutrons by elastic collisions, the point of Fermi's paraffin.

Typical energy (exponential of the mean logarithm) against the number of collisions, on logarithmic
axes, for nuclei of mass number 1, 12 and 207, from 2 MeV to thermal energy.
Used by content/history-and-philosophy-of-physics/history-of-physics/italian-physics-history.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/neutron-slowing-down.py
"""
from math import exp, log, log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 640, 350
X0, X1, Y0, Y1 = 78, 620, 296, 24
E0, ETH = 2e6, 0.0253                       # eV
LE0, LE1, LN1 = -2.4, 7, log10(5000)


def xi(a):
    if a == 1:
        return 1.0
    al = ((a - 1) / (a + 1)) ** 2
    return 1 + al * log(al) / (1 - al)


def px(n):
    return X0 + log10(n) / LN1 * (X1 - X0)


def py(e):
    return Y0 - (log10(e) - LE0) / (LE1 - LE0) * (Y0 - Y1)


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
for n in (1, 10, 100, 1000):
    o.append(f'<path d="M{px(n):.1f} {Y0}v5" stroke="{INK}"/><text x="{px(n):.1f}" y="{Y0 + 19}" text-anchor="middle">{n}</text>')
for e, s in ((0.01, "0.01 eV"), (1, "1 eV"), (100, "100 eV"), (1e4, "10 keV"), (1e6, "1 MeV")):
    o.append(f'<path d="M{X0} {py(e):.1f}h-5" stroke="{INK}"/><text x="{X0 - 9}" y="{py(e) + 4:.1f}" text-anchor="end">{s}</text>')
o.append(f'<path d="M{X0} {py(ETH):.1f}H{X1}" stroke="{INK}" stroke-dasharray="3 3"/>'
         f'<text x="{X0 + 8}" y="{py(ETH) - 6:.1f}">thermal energy, 0.025 eV</text>')
for a, name, color, dash, f in ((1, "hydrogen", RED, "", 0.3), (12, "carbon", BLUE, ' stroke-dasharray="8 4"', 0.55),
                             (207, "lead", GREEN, ' stroke-dasharray="2 4"', 0.42)):
    k = xi(a)
    nth = log(E0 / ETH) / k
    pts = [10 ** (log10(nth) * i / 60) for i in range(61)]
    o.append('<path d="M' + "L".join(f"{px(n):.1f} {py(E0 * exp(-k * n)):.1f}" for n in pts)
             + f'" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
    o.append(f'<circle cx="{px(nth):.1f}" cy="{py(ETH):.1f}" r="4.5" fill="{color}"/>')
    xm = px(nth * f)
    ym = py(E0 * exp(-k * nth * f))
    label = f"{name}: about {float(f'{nth:.2g}'):.0f}"
    w = 7.1 * len(label)
    o.append(f'<rect x="{xm - w / 2:.1f}" y="{ym - 9:.1f}" width="{w:.1f}" height="17" fill="white"/>'
             f'<text x="{xm:.1f}" y="{ym + 4:.1f}" text-anchor="middle">{label}</text>')
o.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 40}" text-anchor="middle">number of collisions</text>')
o.append(f'<text x="{X0 + 8}" y="{Y1 + 2}">neutron energy</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
