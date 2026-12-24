"""Rotating a wave function and rotating a multiplet.

Left: a p-type wave function proportional to x exp(-r), drawn by two contour lines of |psi|, and
the same function rotated by 50 degrees about z; the value at r equals the old value at R^-1 r.
Right: probabilities of m = 1, 0, -1 after the state |1,1> is rotated by theta about y.
Used by content/quantum-mechanics/symmetries/rotations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/symmetries/rotated-p-state.py
"""
from math import acos, cos, degrees, exp, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 300
CX, CY, S = 160, 152, 34           # left panel: centre and pixels per unit length
ALPHA = 50                         # rotation angle, degrees
C = 0.55                           # |psi| on the contour, relative to its maximum


def lobe():
    """Closed contour x exp(-r) = C/e in the half plane x > 0, as polar points (r, phi)."""
    def root(phi, lo, hi):
        f = lambda r: r * cos(phi) * exp(1 - r) - C
        up = f(hi) > f(lo)
        for _ in range(50):
            mid = (lo + hi) / 2
            if (f(mid) > 0) == up:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2
    pm = acos(C) * 0.99999
    phis = [pm * sin(pi / 2 * i / 12) for i in range(-12, 13)]
    return [(root(p, 1, 9), p) for p in phis] + [(root(p, 0, 1), p) for p in reversed(phis)]


def pt(r, phi, rot):
    a = phi + radians(rot)
    return f"{CX + S * r * cos(a):.1f},{CY - S * r * sin(a):.1f}"


def tx(t):
    return 390 + t / 360 * 260


def ty(p):
    return 238 - 180 * p


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linejoin="round">']
o.append(f'<path d="M30 {CY}H298M{CX} 276V34" stroke="{INK}" stroke-width="0.8" opacity="0.6"/>')
L = lobe()
for rot, col, dash in ((0, BLUE, ' stroke-dasharray="6 3"'), (ALPHA, RED, "")):
    for half in (0, 180):
        pts = " ".join(pt(r, p, rot + half) for r, p in L)
        o.append(f'<polygon points="{pts}" fill="{col}" fill-opacity="0.08" stroke="{col}" '
                 f'stroke-width="2"{dash}/>')
        x, y = pt(1, 0, rot + half).split(",")
        o.append(f'<text x="{x}" y="{float(y) + 5:.1f}" text-anchor="middle" font-size="15" '
                 f'fill="{col}">{"−" if half else "+"}</text>')
R0 = max(r for r, p in L)
xa, ya = pt(R0, 0, 0).split(",")
xb, yb = pt(R0, 0, ALPHA).split(",")
o.append(f'<circle cx="{xa}" cy="{ya}" r="4.5" fill="{BLUE}"/>')
o.append(f'<rect x="{float(xb) - 4:.1f}" y="{float(yb) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
ra = R0 + 0.28
o.append(f'<path d="M{pt(ra, radians(6), 0)}A{S * ra:.1f} {S * ra:.1f} 0 0 0 {pt(ra, radians(45), 0)}" '
         f'fill="none" stroke="{INK}"/>')
xe, ye = map(float, pt(ra, radians(45), 0).split(","))
o.append(f'<path d="M{xe:.1f} {ye:.1f}l8.5 1.5M{xe:.1f} {ye:.1f}l0.5 8.5" stroke="{INK}"/>')
o.append(f'<text x="{float(xb) + 5:.1f}" y="{float(yb) - 9:.1f}" fill="{RED}">point r</text>')
o.append(f'<text x="{float(xa) - 6:.1f}" y="{float(ya) + 40:.1f}" fill="{BLUE}">point '
         'R⁻¹r</text>')
o.append(f'<text x="254" y="106">{ALPHA}°</text>')
o.append(f'<text x="302" y="{CY + 4}">x</text><text x="{CX}" y="29" text-anchor="middle">y</text>')
o.append('<text x="160" y="294" text-anchor="middle">dashed: ψ; solid: rotated ψ</text>')
# Right panel
o.append(f'<path d="M390 {ty(1)}V{ty(0)}H650" fill="none" stroke="{INK}"/>')
for t in range(0, 361, 90):
    o.append(f'<path d="M{tx(t)} {ty(0)}v4" stroke="{INK}"/>'
             f'<text x="{tx(t)}" y="{ty(0) + 18}" text-anchor="middle">{t}°</text>')
for p in (0, 0.25, 0.5, 0.75, 1):
    o.append(f'<path d="M390 {ty(p)}h-4" stroke="{INK}"/>'
             f'<text x="382" y="{ty(p) + 4}" text-anchor="end">{p:g}</text>')
curves = [(lambda t: cos(t / 2) ** 4, RED, ""), (lambda t: sin(t) ** 2 / 2, BLUE, "7 3"),
          (lambda t: sin(t / 2) ** 4, GREEN, "2 3")]
for f, col, dash in curves:
    pts = " ".join(f"{tx(t):.1f},{ty(f(radians(t))):.1f}" for t in range(0, 361, 8))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2"'
             + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    o.append(f'<circle cx="{tx(60):.1f}" cy="{ty(f(radians(60))):.1f}" r="4" fill="{col}"/>')
o.append(f'<text x="396" y="50" fill="{RED}">m = 1</text>')
o.append(f'<text x="520" y="50" text-anchor="middle" fill="{GREEN}">m = −1</text>')
o.append(f'<text x="{tx(270)}" y="{ty(0.5) - 8}" text-anchor="middle" fill="{BLUE}">m = 0</text>')
o.append('<text x="520" y="276" text-anchor="middle">angle θ of the rotation about y</text>')
o.append('<text x="520" y="22" text-anchor="middle">probability of each value of '
         'm</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
