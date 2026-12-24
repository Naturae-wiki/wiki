"""Normal modes of a ring of N = 12 identical atoms joined by springs, and their phonons.

Left: displacements of the atoms in one mode, k = 2 pi j / (N a) with j = 2, drawn upwards for clarity;
the wave with j - N = -10 passes through the same points, so it is the same motion.
Right: each allowed k has its own oscillator of frequency omega = 2 sqrt(K/m) |sin(ka/2)|;
the marks are its energies n * hbar * omega above the ground state for n = 1, 2, 3.
Used by content/condensed-matter-physics/lattice-dynamics/phonons.md.

Run: python figures/condensed-matter-physics/lattice-dynamics/phonon-modes-of-a-chain.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, N, J = 700, 310, 12, 2
YM, AMP = 145, 62                   # left plot: rest line and amplitude in pixels
Y0, Y1, EMAX = 252, 40, 3.2         # right plot: energy in units of hbar * omega_max


def x1(s):
    return 24 + s * 26


def x2(j):
    return 412 + (j + 6) / 12 * 270


def y2(e):
    return Y0 - e / EMAX * (Y0 - Y1)


def wave(j):
    return " ".join(f"{x1(i / 20):.1f},{YM - AMP * cos(2 * pi * j * i / 20 / N):.1f}"
                    for i in range(20 * (N - 1) + 1))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       '<g fill="none">',
       f'<path d="M{x1(0) - 8} {YM}H{x1(N - 1) + 8}" stroke="{INK}" stroke-width="0.8"/>',
       f'<polyline points="{wave(J - N)}" stroke="{RED}" stroke-dasharray="4 3"/>',
       f'<polyline points="{wave(J)}" stroke="{BLUE}" stroke-width="2"/>']
stems = "".join(f"M{x1(s)} {YM}V{YM - AMP * cos(2 * pi * J * s / N):.1f}" for s in range(N))
out.append(f'<path d="{stems}" stroke="{INK}"/>')
out.append(f'<path d="M24 244h28" stroke="{BLUE}" stroke-width="2"/>'
           f'<path d="M24 266h28" stroke="{RED}" stroke-dasharray="4 3"/>')
# right: axes, dispersion curve and levels
out.append(f'<path d="M{x2(-6):.1f} {Y1 - 6}V{Y0}H{x2(6) + 8:.1f}' +
           "".join(f"M{x2(-6):.1f} {y2(e):.1f}h-4" for e in range(4)) +
           "".join(f"M{x2(j):.1f} {Y0}v4" for j in (-6, 0, 6)) + f'" stroke="{INK}"/>')
STYLE = {1: (BLUE, "2.4", ""), 2: (GREEN, "2", ' stroke-dasharray="6 2"'),
         3: (RED, "2", ' stroke-dasharray="2.5 2"')}
for n, (col, sw, dash) in STYLE.items():
    pts = " ".join(f"{x2(i / 10):.1f},{y2(n * abs(sin(pi * i / 10 / N))):.1f}" for i in range(-60, 61))
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="0.7"/>')
    marks = "".join(f"M{x2(j) - 7:.1f} {y2(n * abs(sin(pi * j / N))):.1f}h14" for j in range(-5, 7) if j)
    out.append(f'<path d="{marks}" stroke="{col}" stroke-width="{sw}"{dash}/>')
out.append("</g>")
out += [f'<circle cx="{x1(s)}" cy="{YM - AMP * cos(2 * pi * J * s / N):.1f}" r="5"/>' for s in range(N)]
out.append(f'<circle cx="{x2(0):.1f}" cy="{Y0}" r="4" fill="#fff" stroke="{INK}"/>')
out.append('<text x="170" y="18" text-anchor="middle">displacements in one mode, 12 atoms</text>')
out.append(f'<text x="60" y="248">k = 2π·2/(12a)</text>'
           f'<text x="60" y="270">k − 2π/a: same motion of the atoms</text>')
out.append(f'<text x="547" y="18" text-anchor="middle">energies of the modes, one ladder each</text>')
out += [f'<text x="{x2(-6) - 8:.1f}" y="{y2(e) + 4:.1f}" text-anchor="end">{e}</text>' for e in range(4)]
out.append(f'<text transform="translate(378 146) rotate(-90)" text-anchor="middle">energy / (ħ × highest frequency)</text>')
out.append(f'<text x="{x2(-6):.1f}" y="{Y0 + 18}" text-anchor="middle">−π/a</text>'
           f'<text x="{x2(0):.1f}" y="{Y0 + 18}" text-anchor="middle">0</text>'
           f'<text x="{x2(6):.1f}" y="{Y0 + 18}" text-anchor="middle">π/a</text>'
           f'<text x="{x2(0):.1f}" y="{Y0 + 38}" text-anchor="middle">wave number k</text>')
for n, (col, *_) in STYLE.items():
    out.append(f'<text x="{x2(6) - 4:.1f}" y="{y2(n) - 7:.1f}" text-anchor="end" fill="{col}">'
               f'n = {n}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
