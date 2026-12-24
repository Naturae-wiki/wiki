"""What is sharp and what is not in a photon number state.

Left: probability density of the quadrature X1 (the field at an antinode at one instant, in units of
twice the vacuum field) in the states with 0, 1 and 4 photons. Right: photon counts for a state of
exactly 5 photons seen by a detector that catches each photon with probability 0.8 (binomial), and
for light with the same mean count, 4, and Poisson statistics.
Used by content/optics/quantum-optics/fock-states.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/quantum-optics/fock-state-statistics.py
"""
from math import comb, exp, factorial, pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
HERMITE = {0: lambda x: 1, 1: lambda x: 2 * x, 4: lambda x: 16 * x ** 4 - 48 * x * x + 12}


def density(n, x):
    """|psi_n|^2 for a quadrature with vacuum variance 1/4."""
    return sqrt(2 / pi) / (2 ** n * factorial(n)) * HERMITE[n](sqrt(2) * x) ** 2 * exp(-2 * x * x)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: three densities on separate baselines ---
CX, SX, SY = 180, 42, 78
for n, y0 in ((4, 100), (1, 184), (0, 268)):
    pts = " ".join(f"{CX + SX * x:.1f},{y0 - SY * density(n, x):.1f}" for x in (i / 20 for i in range(-60, 61)))
    out.append(f'<polygon points="{pts}" fill="{BLUE}" fill-opacity="0.2" stroke="{BLUE}" stroke-width="1.8"/>')
    out.append(f'<text x="{CX - 3.1 * SX - 6:.0f}" y="{y0 - 8}" text-anchor="middle">'
               f'n = {n}</text>')
out.append(f'<path d="M{CX - 3 * SX} 268H{CX + 3 * SX}' + "".join(f"M{CX + SX * t} 268v5" for t in range(-3, 4))
           + f'" fill="none" stroke="{INK}"/><path d="M{CX} 36V268" stroke="{INK}" stroke-dasharray="2 4"/>')
for t in range(-3, 4):
    out.append(f'<text x="{CX + SX * t}" y="288" text-anchor="middle">{str(t).replace("-", "−")}</text>')
out.append(f'<text x="{CX}" y="22" text-anchor="middle">probability of the field values</text>'
           f'<text x="{CX}" y="{H - 14}" text-anchor="middle">field at one instant (quadrature)</text>')

# --- Right: counts ---
A, B, STEP, SP = 400, 268, 24, 470
out.append(f'<path d="M{A - 14} 40V{B}H{A + 9.6 * STEP:.0f}'
           + "".join(f"M{A - 14} {B - SP * p:.1f}h-5" for p in (0.2, 0.4)) + f'" fill="none" stroke="{INK}"/>')
for p in (0, 0.2, 0.4):
    out.append(f'<text x="{A - 23}" y="{B - SP * p + 5:.1f}" text-anchor="end">{p:g}</text>')
for k in range(10):
    binom = comb(5, k) * 0.8 ** k * 0.2 ** (5 - k) if k <= 5 else 0
    poisson = exp(-4) * 4 ** k / factorial(k)
    x = A + STEP * k
    if binom:
        out.append(f'<rect x="{x - 8}" y="{B - SP * binom:.1f}" width="16" height="{SP * binom:.1f}" '
                   f'fill="{RED}" fill-opacity="0.65"/>')
    out.append(f'<circle cx="{x}" cy="{B - SP * poisson:.1f}" r="4" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
    out.append(f'<text x="{x}" y="288" text-anchor="middle">{k}</text>')
out.append(f'<text x="{A + 6.0 * STEP:.0f}" y="84" fill="{RED}">bars: 5 photons,</text>'
           f'<text x="{A + 6.0 * STEP:.0f}" y="101" fill="{RED}">20% lost</text>'
           f'<text x="{A + 6.0 * STEP:.0f}" y="146">circles: Poisson,</text>'
           f'<text x="{A + 6.0 * STEP:.0f}" y="163">same mean</text>'
           f'<text x="{A + 90}" y="22" text-anchor="middle">probability of a count</text>'
           f'<text x="{A + 4.5 * STEP:.0f}" y="{H - 14}" text-anchor="middle">photons counted</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
