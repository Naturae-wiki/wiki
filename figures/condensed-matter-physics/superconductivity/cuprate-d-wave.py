"""Hole-doped cuprates: phase diagram, d-wave gap and density of states.

Left: temperature against doping. The superconducting dome is the empirical parabola
Tc = Tmax [1 - 82.6 (p - 0.16)^2] with Tmax = 93 K; the antiferromagnetic region and the
pseudogap line are schematic. Middle: size and sign of the gap Delta0 cos(2 phi) around the Fermi
surface, drawn as a circle. Right: density of states of a d-wave and an s-wave superconductor,
averaged over the circle (closed forms with the complete elliptic integral K).
Used by content/condensed-matter-physics/superconductivity/high-temperature-superconductors.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/superconductivity/cuprate-d-wave.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

from scipy.special import ellipk

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, Y0, Y1 = 740, 310, 256, 40


def px(p):
    return 50 + p / 0.3 * 210


def py(t):
    return Y0 - t / 400 * (Y0 - Y1)


def ex(e):
    return 540 + e / 2 * 185


def ey(n):
    return Y0 - n / 3 * (Y0 - Y1)


def tc(p):
    return 93 * (1 - 82.6 * (p - 0.16) ** 2)


def dos_d(x):
    """N(E)/N0 at x = E/Delta0 for a gap Delta0 cos(2 phi)."""
    return 2 / pi * (x * ellipk(x * x) if x < 1 else ellipk(1 / (x * x)))


def pts(xs, f, fx, fy):
    return " ".join(f"{fx(x):.1f},{fy(f(x)):.1f}" for x in xs)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# Left
half = 1 / sqrt(82.6)
dome = [0.16 - half + 2 * half * i / 40 for i in range(41)]
out += [f'<path d="M{px(0):.1f} {py(320):.1f}C{px(.03):.1f} {py(310):.1f} {px(.04):.1f} {py(200):.1f} '
        f'{px(.045):.1f} {Y0}H{px(0):.1f}Z" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}" stroke-dasharray="6 3"/>',
        f'<polygon points="{pts(dome, lambda p: max(tc(p), 0), px, py)}" fill="{RED}" '
        f'fill-opacity="0.22" stroke="{RED}" stroke-width="2"/>',
        f'<path d="M{px(.06):.1f} {py(300):.1f}L{px(.19):.1f} {py(95):.1f}" fill="none" stroke="{INK}" '
        'stroke-width="1.5" stroke-dasharray="2 4"/>']
# Middle: polar plot of |cos 2 phi|
cx, cy, r0 = 390, 148, 84
for k in range(4):
    c = k * pi / 2
    lobe = []
    for i in range(25):
        a = c - pi / 4 + pi / 2 * i / 24
        g = r0 * abs(cos(2 * a))
        lobe.append(f"{cx + g * cos(a):.1f},{cy - g * sin(a):.1f}")
    col, dash = (RED, "") if k % 2 == 0 else (BLUE, ' stroke-dasharray="5 3"')
    out.append(f'<polygon points="{" ".join(lobe)}" fill="{col}" fill-opacity="0.18" stroke="{col}" '
               f'stroke-width="2"{dash}/>')
d = 74
out.append(f'<path d="M{cx - d} {cy - d}L{cx + d} {cy + d}M{cx - d} {cy + d}L{cx + d} {cy - d}" '
           f'stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>')
# Axes and right panel
out += [f'<g fill="none" stroke="{INK}">',
        f'<path d="M{px(0):.1f} {Y1}V{Y0}H{px(.3):.1f}M{ex(0):.1f} {Y1}V{Y0}H{ex(2):.1f}"/>',
        '<path d="' + "".join(f"M{px(i / 10):.1f} {Y0}v4" for i in range(4))
        + "".join(f"M{px(0):.1f} {py(t):.1f}h-4" for t in range(0, 401, 100))
        + "".join(f"M{ex(i / 2):.1f} {Y0}v4" for i in range(5))
        + "".join(f"M{ex(0):.1f} {ey(i):.1f}h-4" for i in range(4)) + '"/>',
        f'<path d="M{ex(0):.1f} {ey(1):.1f}H{ex(2):.1f}" stroke-dasharray="2 4"/>']
xs = [i / 40 for i in range(38)] + [.96, .98, .99, .997, 1.003, 1.01, 1.02, 1.04] + [1 + i / 20 for i in range(1, 21)]
out.append(f'<polyline points="{pts(xs, lambda x: min(dos_d(x) if x else 0, 3), ex, ey)}" stroke="{RED}" stroke-width="2"/>')
xs = [1.0607 + i ** 2 / 400 * .9393 for i in range(21)]
out.append(f'<polyline points="{ex(0):.1f},{Y0} {ex(1):.1f},{Y0} {ex(1):.1f},{Y1} {pts(xs, lambda x: x / sqrt(x * x - 1), ex, ey)}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/></g>')


def text(x, y, s, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>')


MID, END = ' text-anchor="middle"', ' text-anchor="end"'
for x, s in ((155, "phase diagram"), (cx, "gap around the Fermi surface"), (632, "density of states")):
    text(x, 18, s, MID + ' font-weight="bold"')
for i in range(4):
    text(px(i / 10), Y0 + 17, f"{i / 10:.1f}", MID)
    text(ex(0) - 7, ey(i) + 4, i, END)
for t in range(0, 401, 100):
    text(px(0) - 7, py(t) + 4, t, END)
for i in range(5):
    text(ex(i / 2), Y0 + 17, f"{i / 2:g}", MID)
text(155, Y0 + 38, "holes per copper atom", MID)
text(632, Y0 + 38, "energy / Δ₀", MID)
out.append(f'<text transform="translate(12 148) rotate(-90)" text-anchor="middle">temperature / K</text>')
out.append('<text transform="translate(516 148) rotate(-90)" text-anchor="middle">states / normal value</text>')
text(px(.004), py(120), "AF", f' fill="{BLUE}" font-weight="bold"')
text(px(.16), py(35), "supercond.", MID + f' fill="{RED}"')
text(px(.125), py(222), "pseudogap line")
text(px(.215), py(130), "metal")
text(cx + 48, cy + 5, "+", MID + ' font-size="18"')
text(cx - 48, cy + 5, "+", MID + ' font-size="18"')
text(cx, cy - 42, "−", MID + ' font-size="18"')
text(cx, cy + 54, "−", MID + ' font-size="18"')
text(cx + 58, cy - 78, "node", MID)
text(cx, Y0 + 17, "dotted: directions", MID)
text(cx, Y0 + 32, "where the gap is zero", MID)
text(ex(.12), ey(1.08), "normal")
text(ex(.5), ey(.33), "d wave", f' fill="{RED}"')
text(ex(1.2), ey(2.25), "s wave", f' fill="{BLUE}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
