"""Two results of a simple stellar atmosphere.

Left: brightness across the disc of a grey atmosphere with T_eff = 5772 K, all wavelengths together
(2 + 3 mu)/5 and at 550 nm (source function = Planck function at T(tau)), against r/R.
Right: fraction of hydrogen atoms (neutral plus ionized) in the level n = 2, from the Boltzmann and
Saha equations at an electron pressure of 20 Pa, against temperature.
Used by content/astrophysics/stars/stellar-atmospheres.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/stars/limb-darkening-and-balmer-strength.py
"""
from math import exp, expm1, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
H_P, C, K_B, M_E, EV = 6.62607015e-34, 2.99792458e8, 1.380649e-23, 9.1093837e-31, 1.602176634e-19
T_EFF, P_E = 5772.0, 20.0
W, H = 680, 330
Y0, Y1 = 272, 34


def temp(tau):
    return T_EFF * (0.75 * (tau + 2 / 3)) ** 0.25


def brightness(mu, lam=550e-9, n=1500, top=30.0):
    """Emergent intensity at direction cosine mu, up to a constant factor (midpoint rule)."""
    ds = top / n
    return sum(exp(-s) / expm1(H_P * C / (lam * K_B * temp(s * mu))) * ds
               for s in ((i + 0.5) * ds for i in range(n)))


def balmer(t):
    n_e = P_E / (K_B * t)
    ion = (2 * pi * M_E * K_B * t / H_P**2) ** 1.5 * exp(-13.598 * EV / (K_B * t)) / n_e
    two = 4 * exp(-10.199 * EV / (K_B * t))
    return two / (1 + two) / (1 + ion)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def axes(x0, x1, xticks, yticks, px, py, xlabel, ylabel, title):
    path = f"M{x0} {Y1}V{Y0}H{x1}"
    path += "".join(f"M{px(v):.1f} {Y0}v5" for v, _ in xticks)
    path += "".join(f"M{x0} {py(v):.1f}h-5" for v, _ in yticks)
    out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
    out.append('<g text-anchor="middle">')
    out.extend(f'<text x="{px(v):.1f}" y="{Y0 + 21}">{s}</text>' for v, s in xticks)
    out.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{Y0 + 45}">{xlabel}</text>')
    out.append(f'<text transform="translate({x0 - 46} {(Y0 + Y1) / 2:.0f}) rotate(-90)">{ylabel}</text></g>')
    out.append('<g text-anchor="end">')
    out.extend(f'<text x="{x0 - 8}" y="{py(v) + 5:.1f}">{s}</text>' for v, s in yticks)
    out.append(f'</g><text x="{x0}" y="16">{title}</text>')


# --- Left ---
def lx(r):
    return 62 + r * 250


def ly(v):
    return Y0 - v / 1.05 * (Y0 - Y1)


axes(62, 312, [(v / 4, f"{v / 4:g}") for v in range(5)], [(v / 5, f"{v / 5:g}") for v in range(6)], lx, ly,
     "distance from centre of disc / R", "brightness / centre", "across the disc")
rs = [i / 40 for i in range(37)] + [0.92, 0.94, 0.96, 0.975, 0.985, 0.993, 0.998, 1.0]
mus = [sqrt(max(0.0, 1 - r * r)) for r in rs]
centre = brightness(1.0)
grey = " ".join(f"{lx(r):.1f},{ly((2 + 3 * m) / 5):.1f}" for r, m in zip(rs, mus))
green = " ".join(f"{lx(r):.1f},{ly(brightness(m) / centre):.1f}" for r, m in zip(rs, mus))
out.append(f'<polyline points="{grey}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 4"/>')
out.append(f'<polyline points="{green}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
out.append(f'<path d="M80 200h34" stroke="{INK}" stroke-width="2.2" stroke-dasharray="7 4"/>'
           f'<text x="122" y="205">all wavelengths</text>'
           f'<path d="M80 224h34" stroke="{BLUE}" stroke-width="2.5"/>'
           f'<text x="122" y="229" fill="{BLUE}">at 550 nm</text>')


# --- Right ---
def rx(t):
    return 412 + (t - 4000) / 21000 * 250


def ry(v):
    return Y0 - (v + 9) / 4.3 * (Y0 - Y1)


sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
axes(412, 662, [(5000, "5000"), (10000, "10 000"), (15000, "15 000"), (20000, "20 000")],
     [(v, "10" + str(v).translate(sup)) for v in range(-9, -4)], rx, ry,
     "temperature (K)", "fraction of H atoms in n = 2", "ready to absorb a Balmer line")
pts = []
for i in range(106):
    t = 4000 + 200 * i
    v = log10(balmer(t))
    if v >= -9:
        pts.append(f"{rx(t):.1f},{ry(v):.1f}")
out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
sun = (rx(T_EFF), ry(log10(balmer(T_EFF))))
out.append(f'<circle cx="{sun[0]:.1f}" cy="{sun[1]:.1f}" r="5" fill="{RED}"/>'
           f'<text x="{sun[0] + 11:.1f}" y="{sun[1] + 8:.1f}">Sun</text>')
best = max(range(6000, 16000, 10), key=balmer)
out.append(f'<path d="M{rx(best):.1f} {ry(log10(balmer(best))) + 5:.1f}V{Y0}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<text x="{rx(12400):.0f}" y="{ry(-7.0):.0f}">hydrogen</text><text x="{rx(12400):.0f}" y="{ry(-7.3):.0f}">ionizes</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
