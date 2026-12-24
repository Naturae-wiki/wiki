"""Fresnel diffraction at a straight edge, read off the Cornu spiral.

Left: the curve (C(v), S(v)) of the Fresnel integrals, with the chord from the lower eye (-1/2, -1/2) to
the point v = 1.217. Right: the intensity I / I0 = chord^2 / 2 against v = x sqrt(2 / (lambda z)).
Used by content/optics/wave-optics/fresnel-diffraction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/cornu-spiral-straight-edge.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
V_PEAK = 1.2172                         # first maximum of the intensity
DV, SUB, V_TOP = 0.04, 40, 4.6


def table():
    """C and S at the multiples of DV up to V_TOP, by the midpoint rule."""
    cs, c, s, h = [(0.0, 0.0)], 0.0, 0.0, DV / SUB
    for i in range(round(V_TOP / DV) * SUB):
        u = (i + .5) * h
        c, s = c + h * cos(pi * u * u / 2), s + h * sin(pi * u * u / 2)
        if (i + 1) % SUB == 0:
            cs.append((c, s))
    return cs


def fresnel(v, n=2000):
    h = v / n
    us = [(i + .5) * h for i in range(n)]
    return h * sum(cos(pi * u * u / 2) for u in us), h * sum(sin(pi * u * u / 2) for u in us)


CS = table()


def cs(i):
    """C and S at v = i * DV, odd in i."""
    c, s = CS[abs(i)]
    return (c, s) if i >= 0 else (-c, -s)


def intensity(c, s):
    return ((c + .5) ** 2 + (s + .5) ** 2) / 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: the spiral (equal scales) ---
CX, CY, K = 178, 150, 152


def sx(c):
    return CX + K * c


def sy(s):
    return CY - K * s


n = len(CS) - 1
out.append(f'<g fill="none" stroke="{INK}"><path d="M{sx(-.9):.1f} {CY}H{sx(.9):.1f}'
           f'M{CX} {sy(-.85):.1f}V{sy(.85):.1f}" stroke-opacity=".5"/>')
out.append('<path d="' + "".join(f"M{sx(t):.1f} {CY - 3}v6M{CX - 3} {sy(t):.1f}h6" for t in (-.5, .5))
           + '"/>')
pts = " ".join(f"{sx(cs(i)[0]):.1f},{sy(cs(i)[1]):.1f}" for i in range(-n, n + 1))
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="1.6"/>')
cp, sp = fresnel(V_PEAK)
out.append(f'<path d="M{sx(-.5):.1f} {sy(-.5):.1f}L{sx(cp):.1f} {sy(sp):.1f}" stroke="{RED}" '
           f'stroke-width="2" stroke-dasharray="7 3"/></g>')
for v in (-1, 0, 1):
    c, s = cs(round(v / DV))
    out.append(f'<circle cx="{sx(c):.1f}" cy="{sy(s):.1f}" r="3.5" fill="{BLUE}"/>')
out.append(f'<rect x="{sx(cp) - 5:.1f}" y="{sy(sp) - 5:.1f}" width="10" height="10" fill="{RED}"/>')
for v, dx, dy, a in ((-1, -9, 5, "end"), (0, 9, 17, "start"), (1, 9, 8, "start")):
    c, s = cs(round(v / DV))
    lab = f"v = {v}".replace("-", "−")
    out.append(f'<text x="{sx(c) + dx:.1f}" y="{sy(s) + dy:.1f}" text-anchor="{a}">{lab}</text>')
out.append(f'<text x="{sx(cp) + 10:.1f}" y="{sy(sp) + 2:.1f}" fill="{RED}">v = 1.22</text>')
out.append(f'<text x="{sx(.9) + 4:.1f}" y="{CY + 5}">C</text><text x="{CX}" y="{sy(.85) - 5:.1f}" '
           f'text-anchor="middle">S</text>')
out.append(f'<text x="{sx(.5):.1f}" y="{CY + 18}" text-anchor="middle">0.5</text>')
out.append(f'<text x="{CX - 8}" y="{sy(.5) + 5:.1f}" text-anchor="end">0.5</text>')
out.append(f'<text x="{sx(-.5):.1f}" y="{sy(-.5) + 48:.1f}" text-anchor="middle">lower eye</text>')

# --- Right: intensity ---
X0, X1, Y0, Y1, VA, VB, IM = 390, 645, 275, 30, -2.0, 4.6, 1.5


def px(v):
    return X0 + (v - VA) / (VB - VA) * (X1 - X0)


def py(i):
    return Y0 - i / IM * (Y0 - Y1)


out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<rect x="{X0}" y="{Y1}" width="{px(0) - X0:.1f}" height="{Y0 - Y1}" fill="{INK}" '
           f'fill-opacity=".1" stroke="none"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(v):.1f} {Y0}v4" for v in range(-2, 5))
           + "".join(f"M{X0} {py(i / 4):.1f}h-4" for i in (0, 1, 2, 4, 6)) + '"/>')
out.append(f'<path d="M{X0} {py(1):.1f}H{X1}M{X0} {py(.25):.1f}H{px(0):.1f}" stroke-dasharray="2 4"/>')
pts = " ".join(f"{px(i * DV):.1f},{py(intensity(*cs(i))):.1f}" for i in range(round(VA / DV), n + 1))
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2"/></g>')
out.append(f'<circle cx="{px(0):.1f}" cy="{py(.25):.1f}" r="3.5" fill="{BLUE}"/>')
out.append(f'<rect x="{px(V_PEAK) - 5:.1f}" y="{py(intensity(cp, sp)) - 5:.1f}" width="10" height="10" '
           f'fill="{RED}"/>')
out.append(f'<text x="{px(V_PEAK) + 9:.1f}" y="{py(intensity(cp, sp)) + 1:.1f}" fill="{RED}">'
           f'{intensity(cp, sp):.2f}</text>')
out.append(f'<text x="{X0 + 6}" y="{Y1 + 18}">shadow</text>')
out.append('<g text-anchor="middle">')
for v in range(-2, 5):
    out.append(f'<text x="{px(v):.1f}" y="{Y0 + 19}">{str(v).replace("-", "−")}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}">distance from the edge, v = x√(2/λz)</text>')
out.append(f'<text transform="translate(345 {(Y0 + Y1) / 2}) rotate(-90)">intensity I / I₀</text></g>')
for i, s in ((0, "0"), (.25, "0.25"), (.5, "0.5"), (1, "1"), (1.5, "1.5")):
    out.append(f'<text x="{X0 - 7}" y="{py(i) + 5:.1f}" text-anchor="end">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
