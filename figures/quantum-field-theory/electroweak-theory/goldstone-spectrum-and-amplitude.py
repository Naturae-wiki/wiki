"""Goldstone bosons: spectrum and low-energy scattering.

Left: omega = sqrt(k^2 + m^2) in units of the radial mass m_h, for m = m_h, for the Goldstone
boson (m = 0) and for a pseudo-Goldstone boson (m = 0.2 m_h). Right: tree amplitude for
pi pi -> pi pi at 90 degrees in the U(1) model, and the size 6 lambda of its quartic part.
Used by content/quantum-field-theory/electroweak-theory/goldstone-theorem.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/electroweak-theory/goldstone-spectrum-and-amplitude.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 300
VEV, MH = 246.0, 125.0  # GeV


def amplitude(E):
    s = E * E
    return sum(z * z / (MH * MH - z) for z in (s, -s / 2, -s / 2)) / VEV ** 2


print("10 GeV: M = %.4g, low-energy form %.4g, 6 lambda = %.4g"
      % (amplitude(10), 1.5e4 / (MH * VEV) ** 2, 3 * (MH / VEV) ** 2))


def x(k):
    return 48 + k / 2 * 250


def y(w):
    return 250 - w / 2.3 * 215


def u(E):
    return 416 + log10(E) / 2 * 240


def v(m):
    return 250 - (log10(m) + 9) / 10 * 215


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
ticks = "".join(f"M{x(k / 2):.1f} 250v4" for k in range(5)) + "".join(f"M48 {y(k):.1f}h-4" for k in range(3))
ticks += "".join(f"M{u(10 ** k):.1f} 250v4" for k in range(3)) + "".join(f"M416 {v(10.0 ** k):.1f}h-4" for k in range(-9, 2, 2))
out.append(f'<path d="M48 30V250H300M416 30V250H660{ticks}" fill="none" stroke="{INK}"/>')
for m, color, dash in ((1.0, GREEN, "8 4"), (0.2, RED, "2 4"), (0.0, BLUE, "")):
    pts = " ".join(f"{x(k):.1f},{y(sqrt(k * k + m * m)):.1f}" for k in (i / 20 for i in range(41)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>')
out += [f'<text x="{x(k / 2):.1f}" y="267">{k / 2:g}</text>' for k in range(5)]
out += [f'<text x="40" y="{y(k) + 4:.1f}" text-anchor="end">{k}</text>' for k in range(3)]
out.append('<text x="174" y="288">momentum (in units of the radial mass)</text>')
out.append('<text transform="translate(18 140) rotate(-90)">energy (same units)</text>')
out.append(f'<text x="{x(0.42):.1f}" y="{y(1.28):.1f}" fill="{GREEN}">radial</text>')
out.append(f'<text x="{x(0.04):.1f}" y="{y(0.52):.1f}" fill="{RED}" text-anchor="start">pseudo</text>')
out.append(f'<text x="{x(0.85):.1f}" y="{y(0.55):.1f}" fill="{BLUE}" text-anchor="start">Goldstone</text>')

Es = [10 ** (i / 20) for i in range(41)]
pts = " ".join(f"{u(E):.1f},{v(amplitude(E)):.1f}" for E in Es)
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
q = v(3 * (MH / VEV) ** 2)
out.append(f'<path d="M416 {q:.1f}H656" stroke="{INK}" stroke-width="2" stroke-dasharray="8 4"/>')
out.append(f'<circle cx="{u(10):.1f}" cy="{v(amplitude(10)):.1f}" r="4.5" fill="{RED}"/>')
out.append(f'<text x="{u(10) + 10:.1f}" y="{v(amplitude(10)) + 14:.1f}" fill="{RED}" text-anchor="start">1.59 × 10⁻⁵</text>')
out += [f'<text x="{u(10 ** k):.1f}" y="267">{10 ** k}</text>' for k in range(3)]
sup = {-9: "10⁻⁹", -7: "10⁻⁷", -5: "10⁻⁵", -3: "10⁻³", -1: "10⁻¹", 1: "10"}
out += [f'<text x="408" y="{v(10.0 ** k) + 4:.1f}" text-anchor="end">{t}</text>' for k, t in sup.items()]
out.append('<text x="536" y="288">centre-of-mass energy (GeV)</text>')
out.append('<text transform="translate(362 140) rotate(-90)">size of the amplitude</text>')
out.append(f'<text x="500" y="{q + 18:.1f}">quartic part alone</text>')
out.append(f'<text x="{u(4.2):.1f}" y="150" fill="{BLUE}">full amplitude</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
