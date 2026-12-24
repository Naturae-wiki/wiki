"""A domain wall, the best domain width, and a hysteresis loop.

Left: magnetization components across a Bloch wall, tanh(x/D) along the easy axis and 1/cosh(x/D)
in the plane of the wall, with D = sqrt(A/K).
Centre: energy per unit area of a cobalt plate 10 micrometres thick cut into stripes of width w:
wall term sigma*t/w and stray-field term 7 zeta(3)/(2 pi^3) mu0 M^2 w.
Right: loop of a model wall that moves through a random pinning force; the wall stays in a local
energy minimum until the applied field removes it. Field and magnetization in arbitrary units.
Used by content/condensed-matter-physics/magnetism/magnetic-domains.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/magnetism/wall-domains-and-hysteresis.py
"""
from math import cosh, pi, sin, sqrt, tanh
from pathlib import Path
from random import Random

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 290
Y0, Y1 = 236, 40
MU0 = 1.25664e-6
A, K, M, T = 3e-11, 4.5e5, 1.44e6, 1e-5      # cobalt: J/m, J/m^3, A/m; plate thickness in m
SIGMA = 4 * sqrt(A * K)
C = 7 * 1.2020569 / (2 * pi ** 3)


def line(points, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" fill="none" '
            f'stroke="{color}" stroke-width="{width}"{d}/>')


def ax(u):
    return 44 + (u + 4) / 8 * 160


def ay(m):
    return Y0 - (m + 1.1) / 2.2 * (Y0 - Y1)


def bx(w):
    """Domain width in micrometres -> column."""
    return 270 + w / 2 * 170


def by(e):
    return Y0 - e / 1.6 * (Y0 - Y1)


def cx(h):
    return 574 + h / 1.5 * 88


def loop():
    """Wall position between -1 and 1 while the field goes up and down; returns the closed loop."""
    rnd = Random(4)
    waves = [(rnd.uniform(18, 60), rnd.uniform(0, 2 * pi)) for _ in range(9)]
    n = 2000
    xs = [-1 + 2 * i / n for i in range(n + 1)]
    raw = [sum(sin(q * x + p) for q, p in waves) for x in xs]
    top = max(abs(v) for v in raw)
    # Resisting force: pinning, a weak restoring force, and a steep rise near saturation.
    force = [0.6 * v / top + 0.25 * x + 0.5 * x ** 15 for v, x in zip(raw, xs)]
    hs = [1.5 * i / 75 for i in range(-75, 76)]
    i, up, down = 0, [], []
    for h in hs:                       # wall moves right while the field beats the resisting force
        while i < n and force[i] < h:
            i += 1
        up.append((h, xs[i]))
    for h in reversed(hs):
        while i > 0 and force[i] > h:
            i -= 1
        down.append((h, xs[i]))
    return up, down


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M44 {Y1}V{Y0}H204M270 {Y1}V{Y0}H440M486 {Y1}V{Y0}H662V{Y1}H486" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M44 {ay(0):.1f}H204M{ax(0):.1f} {Y1}V{Y0}M486 {ay(0):.1f}H662M574 {Y1}V{Y0}" '
           f'stroke="{INK}" stroke-opacity="0.3"/>')

# --- Left: wall profile ---
us = [-4 + 0.1 * i for i in range(81)]
out.append(line([(ax(u), ay(tanh(u))) for u in us], RED))
out.append(line([(ax(u), ay(1 / cosh(u))) for u in us], BLUE, "7 4"))
out.append(f'<text x="190" y="{ay(1) - 6:.1f}" text-anchor="end" fill="{RED}">easy axis</text>')
out.append(f'<text x="48" y="{ay(0.84):.1f}" font-size="11" fill="{BLUE}">wall plane</text>')

# --- Centre: energies ---
ws = [0.05 + 0.03 * i for i in range(66)]
wall = [(w, SIGMA * T / (w * 1e-6)) for w in ws]
stray = [(w, C * MU0 * M * M * w * 1e-6) for w in ws]
total = [(w, a[1] + b[1]) for w, a, b in zip(ws, wall, stray)]
out.append(line([(bx(w), by(e)) for w, e in wall if e < 1.6], BLUE, "7 4", 1.6))
out.append(line([(bx(0), by(0))] + [(bx(w), by(e)) for w, e in stray], GREEN, "2 4", 1.8))
out.append(line([(bx(w), by(e)) for w, e in total if e < 1.6], RED))
w0 = sqrt(SIGMA * T / (C * MU0 * M * M)) * 1e6
e0 = 2 * SIGMA * T / (w0 * 1e-6)
out.append(f'<path d="M{bx(w0):.1f} {by(e0):.1f}V{Y0}" stroke="{INK}" stroke-dasharray="3 3"/>'
           f'<circle cx="{bx(w0):.1f}" cy="{by(e0):.1f}" r="4" fill="{RED}"/>')
out.append(f'<text x="{bx(0.5):.1f}" y="78" fill="{RED}">sum</text>'
           f'<path d="M{bx(0.48):.1f} 76L{bx(0.2):.1f} 92" stroke="{RED}"/>')
out.append(f'<text x="{bx(1.3):.1f}" y="{by(0.17):.1f}" fill="{BLUE}">walls</text>'
           f'<text x="{bx(1.98):.1f}" y="{by(0.33):.1f}" text-anchor="end" fill="{GREEN}">stray field</text>')

# --- Right: loop ---
up, down = loop()
out.append(line([(cx(h), ay(m)) for h, m in up], RED))
out.append(line([(cx(h), ay(m)) for h, m in down], BLUE, "7 4"))
rem = next(m for h, m in down if h < 1e-9)
hc = next(h for h, m in up if m >= 0)
out.append(f'<circle cx="{cx(0)}" cy="{ay(rem):.1f}" r="4" fill="{INK}"/>'
           f'<circle cx="{cx(hc):.1f}" cy="{ay(0):.1f}" r="4" fill="{INK}"/>')
out.append(f'<text x="{cx(0) - 8}" y="{ay(rem) - 7:.1f}" text-anchor="end">remanence</text>'
           f'<text x="{cx(hc) + 7:.1f}" y="{ay(0) + 17:.1f}">coercive</text>'
           f'<text x="{cx(hc) + 7:.1f}" y="{ay(0) + 31:.1f}">field</text>')

# --- Labels ---
out.append('<g text-anchor="middle">')
out.append('<text x="124" y="22">wall profile</text><text x="355" y="22">stripes in a cobalt plate</text>'
           '<text x="574" y="22">hysteresis loop</text>')
for u in (-4, -2, 0, 2, 4):
    out.append(f'<text x="{ax(u):.1f}" y="{Y0 + 16}">{str(u).replace("-", "−")}</text>')
for w in (0, 0.5, 1, 1.5, 2):
    out.append(f'<text x="{bx(w):.1f}" y="{Y0 + 16}">{w:g}</text>')
out.append(f'<text x="124" y="{Y0 + 36}">position / Δ</text>'
           f'<text x="355" y="{Y0 + 36}">domain width / μm</text>'
           f'<text x="574" y="{Y0 + 36}">applied field (arbitrary)</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">magnetization / Mₛ</text>')
out.append(f'<text transform="translate(236 {(Y0 + Y1) / 2}) rotate(-90)">energy / (J/m²)</text>')
out.append(f'<text transform="translate(478 {(Y0 + Y1) / 2}) rotate(-90)">magnetization</text>')
out.append('</g><g text-anchor="end">')
for m in (-1, 0, 1):
    out.append(f'<text x="38" y="{ay(m) + 4:.1f}">{str(m).replace("-", "−")}</text>')
for e in (0, 0.5, 1, 1.5):
    out.append(f'<text x="264" y="{by(e) + 4:.1f}">{e:g}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print("w0 =", w0, "E0 =", e0, "remanence", rem, "Hc", hc)
