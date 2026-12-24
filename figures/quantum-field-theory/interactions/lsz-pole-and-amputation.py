"""What the LSZ formula extracts from a correlation function.

Left: Fourier transform G of the exact two-point function (divided by i) of the quartic oscillator
H = pi^2/2 + m^2 q^2/2 + g q^4/4! with g = 10 m^3, against E^2 = p^2, from numerical diagonalization,
G/i = sum of 2 E_n |<n|q|0>|^2 / (E^2 - E_n^2). Multiplying by E^2 minus the exact squared
mass leaves the residue Z; multiplying by E^2 - m^2 does not remove the pole.
Right: the amputation of the external propagators of a four-point function.
Used by content/quantum-field-theory/interactions/lsz-reduction-formula.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/interactions/lsz-pole-and-amputation.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
G4, N = 10.0, 100

a = np.diag(np.sqrt(np.arange(1, N)), 1)
q = (a + a.T) / np.sqrt(2)
E, V = np.linalg.eigh(np.diag(np.arange(N) + 0.5) + G4 / 24 * np.linalg.matrix_power(q, 4))
gap = E[1:40] - E[0]
res = 2 * gap * (V.T @ q @ V)[0, 1:40] ** 2
M2, Z = gap[0] ** 2, res[0]
print(f"physical mass {gap[0]:.4f} m, Z = {Z:.4f}, next pole at {gap[2]:.3f} m, residue {res[2]:.4f}")


def corr(s):
    return float(np.sum(res / (s - gap ** 2)))


def x(s):
    return 48 + s / 6 * 300


def y(v):
    return 145 - v * 38


def curve(f, color, dash=""):
    """Polyline of f, broken where it leaves the plot."""
    parts, now = [], []
    for s in np.arange(0, 6.0001, 0.04):
        v = f(s) if abs(s - M2) > 1e-6 else 99
        if abs(v) <= 3:
            now.append(f"{x(s):.1f},{y(v):.1f}")
        elif now:
            parts.append(now)
            now = []
    parts.append(now)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return "".join(f'<polyline points="{" ".join(p)}" fill="none" stroke="{color}" stroke-width="2"{d}/>'
                   for p in parts if len(p) > 1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
ticks = "".join(f"M{x(s):.1f} 259v4" for s in range(7)) + "".join(f"M48 {y(v):.1f}h-4" for v in range(-3, 4))
out.append(f'<g fill="none" stroke="{INK}"><path d="M48 31V259H348{ticks}"/>'
           f'<path d="M48 {y(0):.1f}H348" stroke-width="0.6"/>'
           f'<path d="M{x(M2):.1f} 31V259" stroke-width="0.8" stroke-dasharray="2 3"/></g>')
out.append(curve(corr, BLUE))
out.append(curve(lambda s: (s - 1) * corr(s), RED, "2 4"))
out.append(curve(lambda s: Z + (s - M2) * float(np.sum(res[1:] / (s - gap[1:] ** 2))), GREEN, "8 4"))
out.append(f'<circle cx="{x(M2):.1f}" cy="{y(Z):.1f}" r="4.5" fill="{GREEN}"/>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{x(s):.1f}" y="276">{s}</text>' for s in range(7)]
out.append(f'<text x="198" y="298">p² / m²</text>')
out.append(f'<text x="{x(M2):.1f}" y="22">physical mass squared</text>')
out.append("</g>")
out += [f'<text x="40" y="{y(v) + 4:.1f}" text-anchor="end">{str(v).replace("-", "−")}</text>' for v in range(-3, 4)]
out.append(f'<text x="54" y="97" font-size="11" fill="{GREEN}">times (p² − mass²)</text>')
out.append(f'<text x="{x(M2) + 9:.1f}" y="{y(Z) - 9:.1f}" fill="{GREEN}">Z</text>')
out.append(f'<text x="{x(M2) + 74:.1f}" y="62" fill="{RED}">times (p² − m²)</text>')
out.append(f'<text x="64" y="220" fill="{BLUE}">two-point</text><text x="64" y="235" fill="{BLUE}">function</text>')
# --- Right: amputation ---
cx, cy = 512, 140
legs = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
inner = "".join(f"M{cx + 24 * i} {cy + 21 * j}L{cx + 54 * i} {cy + 47 * j}" for i, j in legs)
outer = "".join(f"M{cx + 54 * i} {cy + 47 * j}L{cx + 104 * i} {cy + 90 * j}" for i, j in legs)
cuts = "".join(f"M{cx + 54 * i - 10 * i} {cy + 47 * j + 11 * j}l{20 * i} {-22 * j}" for i, j in legs)
out.append(f'<path d="{inner}" stroke="{INK}" stroke-width="2.2"/>')
out.append(f'<path d="{outer}" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="{cuts}" stroke="{RED}" stroke-width="2" stroke-dasharray="4 3"/>')
for i, j in legs:
    out.append(f'<circle cx="{cx + 79 * i}" cy="{cy + 68.5 * j}" r="9" fill="#fff" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<circle cx="{cx + 104 * i}" cy="{cy + 90 * j}" r="3" fill="{INK}"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="33" fill="#eee9df" stroke="{INK}" stroke-width="2"/>')
out.append('<g text-anchor="middle">')
out.append(f'<text x="{cx}" y="{cy - 1}" font-size="11">amputated</text><text x="{cx}" y="{cy + 13}" font-size="11">part</text>')
out.append(f'<text x="{cx - 98}" y="36">k₁</text><text x="{cx - 98}" y="253">k₂</text>'
           f'<text x="{cx + 98}" y="36">p₁</text><text x="{cx + 98}" y="253">p₂</text>')
out.append(f'<text x="{cx}" y="62" fill="{RED}">cut here</text>')
out.append(f'<text x="{cx}" y="281" fill="{BLUE}">full external propagators,</text>'
           f'<text x="{cx}" y="297" fill="{BLUE}">each with a pole at the physical mass</text>')
out += ["</g>", "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
