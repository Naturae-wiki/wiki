"""Two-body scattering in the centre-of-mass frame and its lowest-order cross section.

Left: momenta before and after. Right: cross sections for a constant amplitude |M| = 1 and incoming
particles of mass 135.0 MeV: elastic, sigma = 1/(32 pi s), and into two identical particles of mass
200.0 MeV, the same multiplied by the ratio of the final to the initial momentum.
Used by content/quantum-field-theory/interactions/s-matrix-and-cross-sections.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/interactions/two-body-cross-section.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 300
HBARC, M1, M2 = 197.327, 135.0, 200.0  # MeV fm, MeV, MeV


def sigma(rs, mf=M1):
    """Cross section in microbarn at total energy rs (MeV) for final particles of mass mf."""
    s = rs * rs
    return sqrt((s / 4 - mf * mf) / (s / 4 - M1 * M1)) / (32 * pi * s) * HBARC ** 2 * 1e4


def x(e):
    return 344 + (e - 200) / 800 * 316


def y(v):
    return 250 - v / 60 * 216


def arrow(xa, ya, xb, yb, color, dash=""):
    n = sqrt((xb - xa) ** 2 + (yb - ya) ** 2)
    u, v = (xb - xa) / n, (yb - ya) / n
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = (f"{xb:.1f},{yb:.1f} {xb - 11 * u - 5 * v:.1f},{yb - 11 * v + 5 * u:.1f} "
            f"{xb - 11 * u + 5 * v:.1f},{yb - 11 * v - 5 * u:.1f}")
    return (f'<path d="M{xa:.1f} {ya:.1f}L{xb - 9 * u:.1f} {yb - 9 * v:.1f}" stroke="{color}" stroke-width="2.2"{d}/>'
            f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- Left: kinematics ---
cx, cy, r, t = 148, 146, 108, radians(50)
c, s = cos(t), sin(t)
out.append(arrow(cx - r, cy, cx - 12, cy, BLUE))
out.append(arrow(cx + r, cy, cx + 12, cy, BLUE))
out.append(arrow(cx + 11 * c, cy - 11 * s, cx + r * c, cy - r * s, RED, "7 4"))
out.append(arrow(cx - 11 * c, cy + 11 * s, cx - r * c, cy + r * s, RED, "7 4"))
out.append(f'<path d="M{cx + 44} {cy}A44 44 0 0 0 {cx + 44 * c:.1f} {cy - 44 * s:.1f}" fill="none" stroke="{INK}"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')
out.append(f'<text x="{cx + 48}" y="{cy - 22}">θ</text>')
out.append(f'<text x="{cx - r}" y="{cy - 10}" fill="{BLUE}">k₁</text>')
out.append(f'<text x="{cx + r - 14}" y="{cy + 20}" fill="{BLUE}">k₂ = −k₁</text>')
out.append(f'<text x="{cx + r * c + 9:.1f}" y="{cy - r * s + 6:.1f}" fill="{RED}">p₁</text>')
out.append(f'<text x="{cx - r * c - 74:.1f}" y="{cy + r * s - 2:.1f}" fill="{RED}">p₂ = −p₁</text>')
out.append(f'<text x="{cx}" y="22" text-anchor="middle">centre-of-mass frame</text>')
out.append(f'<text x="{cx}" y="272" text-anchor="middle">solid: incoming, dashed: outgoing</text>')
# --- Right: cross sections ---
ticks = "".join(f"M{x(e):.1f} 250v4" for e in range(200, 1001, 200)) + "".join(f"M344 {y(v):.1f}h-4" for v in range(0, 61, 10))
out.append(f'<path d="M344 28V250H660{ticks}" fill="none" stroke="{INK}"/>')
el = [270.001] + [270 + 10 * i for i in range(1, 74)]
inel = [400 + 0.5 * i * i for i in range(12)] + [470 + 10 * i for i in range(54)]
pts = " ".join(f"{x(e):.1f},{y(sigma(e)):.1f}" for e in el)
out.append(f'<path d="M{x(270):.1f} 250V{y(sigma(270.001)):.1f}" stroke="{BLUE}" stroke-dasharray="2 3"/>')
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
pts = " ".join(f"{x(e):.1f},{y(sigma(e, M2)):.1f}" for e in inel)
out.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 4"/>')
E0 = 2 * sqrt(100.0 ** 2 + M1 ** 2)
out.append(f'<circle cx="{x(E0):.1f}" cy="{y(sigma(E0)):.1f}" r="5" fill="{BLUE}"/>')
out.append(f'<text x="{x(E0) + 10:.1f}" y="{y(sigma(E0)) - 6:.1f}">worked example, {sigma(E0):.1f} μb</text>')
out.append(f'<text x="{x(290):.1f}" y="52" fill="{BLUE}">elastic, final mass 135 MeV</text>')
out.append(f'<text x="{x(610):.1f}" y="{y(16):.1f}">solid: elastic</text>')
out.append(f'<text x="{x(415):.1f}" y="{y(1.6):.1f}" fill="{RED}">final mass 200 MeV</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{x(e):.1f}" y="267">{e}</text>' for e in range(200, 1001, 200)]
out.append(f'<text x="502" y="288">total energy √s (MeV)</text>')
out.append(f'<text transform="translate(312 139) rotate(-90)">cross section (μb)</text></g>')
out += [f'<text x="336" y="{y(v) + 4:.1f}" text-anchor="end">{v}</text>' for v in range(0, 61, 10)]
out.append("</svg>")
print(f"sigma at {E0:.1f} MeV: {sigma(E0):.2f} ub; threshold {sigma(270.0001):.1f} ub; 200 MeV at 500: {sigma(500, M2):.2f} ub")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
