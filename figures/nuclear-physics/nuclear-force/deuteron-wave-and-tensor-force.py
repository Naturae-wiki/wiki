"""The deuteron. Left: radial function u(r) of the bound state in a square well of radius 2.1 fm whose
depth is fixed by the binding energy; most of the probability u^2 lies outside the well.
Right: two orientations of the parallel spins with the value of the tensor operator S12 in each.
Used by content/nuclear-physics/nuclear-force/deuteron.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-force/deuteron-wave-and-tensor-force.py
"""
from math import exp, pi, sin, sqrt, tan
from pathlib import Path

from scipy.constants import e, hbar, m_n, m_p
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 700, 320
C = hbar**2 * (m_n + m_p) / (2 * m_n * m_p) / e * 1e24   # hbar^2 / 2 mu in MeV fm^2
R, BIND = 2.1, 2.2246
GAMMA = sqrt(BIND / C)


def mismatch(v):
    """K cot KR + gamma, which vanishes when the well of depth v binds by BIND."""
    k = sqrt((v - BIND) / C)
    return k / tan(k * R) + GAMMA


V0 = brentq(mismatch, BIND + C * (pi / 2 / R) ** 2 + 1e-6, BIND + C * (pi / R) ** 2 - 1e-6)
K = sqrt((V0 - BIND) / C)
S = sin(K * R)
NORM = R / 2 - sin(2 * K * R) / (4 * K) + S * S / (2 * GAMMA)
P_OUT = S * S / (2 * GAMMA) / NORM


def u(r):
    return (sin(K * r) if r < R else S * exp(-GAMMA * (r - R))) / sqrt(NORM)


XA, XB, RMAX = 56, 390, 14.0
Y0, Y1, UMAX = 262, 40, 0.6


def x(r):
    return XA + r / RMAX * (XB - XA)


def y(v):
    return Y0 - v / UMAX * (Y0 - Y1)


rs = [i * 0.2 for i in range(71)]
line = "L".join(f"{x(r):.1f} {y(u(r)):.1f}" for r in rs)
tail = "L".join(f"{x(r):.1f} {y(u(r)):.1f}" for r in [R] + [q for q in rs if q > R])
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
o.append(f'<rect x="{XA}" y="{Y1}" width="{x(R) - XA:.1f}" height="{Y0 - Y1}" fill="#e9e4da"/>')
o.append(f'<path d="M{x(R):.1f} {Y0}L{tail}V{Y0}Z" fill="{BLUE}" fill-opacity=".15"/>')
o.append(f'<g fill="none" stroke="{INK}"><path d="M{XA} {Y1}V{Y0}H{XB}'
         + "".join(f"M{x(r):.1f} {Y0}v4" for r in range(0, 15, 2))
         + "".join(f"M{XA} {y(v / 10):.1f}h-4" for v in range(0, 7, 2)) + '"/>'
         f'<path d="M{x(R):.1f} {Y1}V{Y0}" stroke-dasharray="4 3"/>'
         f'<path d="M{line}" stroke="{BLUE}" stroke-width="2.2"/></g>')
for r in range(0, 15, 2):
    o.append(f'<text x="{x(r):.1f}" y="{Y0 + 17}" text-anchor="middle">{r}</text>')
for v in range(0, 7, 2):
    o.append(f'<text x="{XA - 8}" y="{y(v / 10) + 4:.1f}" text-anchor="end">{v / 10:g}</text>')
o.append(f'<text x="{(XA + XB) / 2}" y="{Y0 + 40}" text-anchor="middle">proton-neutron distance r (fm)</text>')
o.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">radial function u (1/√fm)</text>')
o.append(f'<text x="{(XA + x(R)) / 2:.1f}" y="{Y0 - 26}" text-anchor="middle" font-size="11">well</text>'
         f'<text x="{(XA + x(R)) / 2:.1f}" y="{Y0 - 12}" text-anchor="middle" font-size="11">r &lt; R</text>')
o.append(f'<text x="{x(5.6):.1f}" y="{y(0.34):.1f}" fill="{BLUE}">decays as exp(−γr),</text>'
         f'<text x="{x(5.6):.1f}" y="{y(0.34) + 16:.1f}" fill="{BLUE}">1/γ = {1 / GAMMA:.2f} fm</text>')
o.append(f'<text x="{x(2.5):.1f}" y="{Y0 - 14}">{100 * P_OUT:.0f}% of the probability</text>')
o.append(f'<text x="{XA + 4}" y="22" font-weight="bold">Bound state in the square well</text>')


def nucleon(cx, cy, name, color):
    """Disc with the spin arrow along the vertical axis."""
    return (f'<path d="M{cx} {cy + 34}V{cy - 28}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx - 5} {cy - 26}L{cx} {cy - 38}L{cx + 5} {cy - 26}Z"/>'
            f'<circle cx="{cx}" cy="{cy}" r="16" fill="{color}"/>'
            f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" fill="#fff" font-weight="bold">{name}</text>')


o.append('<text x="432" y="22" font-weight="bold">Tensor force, parallel spins</text>')
o.append(nucleon(480, 106, "n", BLUE) + nucleon(480, 194, "p", RED))
o.append(nucleon(588, 150, "n", BLUE) + nucleon(656, 150, "p", RED))
o.append('<g text-anchor="middle">'
         f'<text x="480" y="256">S₁₂ = +2</text><text x="480" y="274" fill="{GREEN}">attraction</text>'
         f'<text x="622" y="256">S₁₂ = −1</text><text x="622" y="274" fill="{RED}">repulsion</text>'
         '<text x="480" y="302">end to end</text><text x="622" y="302">side by side</text></g>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    print("V0", V0, "P_out", P_OUT, "1/gamma", 1 / GAMMA)
