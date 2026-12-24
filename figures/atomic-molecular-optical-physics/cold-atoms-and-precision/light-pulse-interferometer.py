"""Light-pulse atom interferometer for rubidium-87.

Left: the two paths in the freely falling frame for a pulse spacing T = 0.1 s, with the internal
state on each segment (solid = a, dashed = b). Right: probability of leaving in state b against
the chirp rate of the laser frequency difference, for three values of T; the fringes share a
minimum where the chirp compensates the Doppler shift of free fall.
Used by content/atomic-molecular-optical-physics/cold-atoms-and-precision/atom-interferometry.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/light-pulse-interferometer.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """A label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
        out.append(f'<rect x="{x0 - 2:.1f}" y="{y - size:.1f}" width="{box + 4}" '
                   f'height="{size + 4}" fill="#fff"/>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


HBAR, M = 1.054571817e-34, 86.90918 * 1.66053907e-27
K = 4 * pi / 780.241e-9      # effective wave number of two opposite beams, 1/m
G = 9.81
T = 0.1
VR = HBAR * K / M            # recoil velocity of the pair of photons, m/s
Y0, Y1 = 254, 40


def lx(t):
    return 58 + t / 0.23 * 250


def ly(z):
    """z in mm"""
    return Y0 - 22 - z / 1.4 * (Y0 - Y1 - 24)


for i, name in enumerate(("π/2", "π", "π/2")):
    x = lx(i * T)
    path(f"M{x - 3:.1f} {Y1}V{Y0}M{x + 3:.1f} {Y1}V{Y0}", GREEN, 1.2)
    text(x, Y1 - 6, name, "middle", GREEN)
z = VR * T * 1e3
P = [(lx(0), ly(0)), (lx(T), ly(z)), (lx(2 * T), ly(z)), (lx(T), ly(0))]
curve([(lx(0) - 14, ly(0)), P[0], P[3]], BLUE)          # lower path, first half: state a
curve([P[3], P[2]], RED, 2, "7 4")                      # lower path, second half: state b
curve([P[0], P[1]], RED, 2, "7 4")                      # upper path, first half: state b
curve([P[1], P[2]], BLUE)                               # upper path, second half: state a
curve([P[2], (lx(0.222), ly(z))], BLUE)
curve([P[2], (lx(0.222), ly(z * 1.18))], RED, 2, "7 4")
xa = lx(T) + 12
path(f"M{xa} {ly(0) - 2:.1f}V{ly(z) + 3:.1f}M{xa - 3} {ly(z) + 9:.1f}l3 -6l3 6M{xa - 3} {ly(0) - 8:.1f}l3 6l3 -6")
text(xa + 6, ly(z * 0.72), f"{z:.2f} mm")
text(lx(0.035), ly(z * 0.62), "b", "middle", RED)
text(lx(0.05), ly(0) + 15, "a", "middle", BLUE)
text(lx(0.15), ly(z) - 7, "a", "middle", BLUE)
text(lx(0.17), ly(z * 0.48), "b", "middle", RED)
path(f"M44 {Y1}V{Y0}H312")
path("".join(f"M{lx(t):.1f} {Y0}v4" for t in (0, .1, .2)))
for t in (0, .1, .2):
    text(lx(t), Y0 + 17, f"{t:g}", "middle")
text(178, Y0 + 38, "time (s)", "middle")
vtext(28, (Y0 + Y1) / 2, "height in the falling frame")

A0 = K * G / (2 * pi) / 1e6   # chirp that compensates gravity, MHz/s


def rx(a):
    return 400 + (a - A0 + 0.008) / 0.016 * 244


def ry(p):
    return Y0 - p * (Y0 - Y1)


for tt, color, dash, width in ((0.01, INK, "2 4", 2), (0.015, RED, "7 4", 1.6), (0.02, BLUE, "", 2)):
    pts = []
    for i in range(161):
        a = A0 - 0.008 + i * 0.0001
        pts.append((rx(a), ry((1 - cos((K * G - 2 * pi * a * 1e6) * tt * tt)) / 2)))
    curve(pts, color, width, dash)
path(f"M400 {Y1 - 8}V{Y0}H644")
at = (-0.008, -0.004, 0, 0.004, 0.008)
path("".join(f"M{rx(A0 + a):.1f} {Y0}v4" for a in at) + "".join(f"M400 {ry(p):.1f}h-4" for p in (0, .5, 1)))
for a in at:
    text(rx(A0 + a), Y0 + 17, f"{a * 1000:g}".replace("-", "−"), "middle")
for p in (0, .5, 1):
    text(393, ry(p) + 4, f"{p:g}", "end")
text(522, Y0 + 38, f"chirp rate − {A0:.3f} MHz/s (kHz/s)", "middle")
vtext(362, (Y0 + Y1) / 2, "probability of state b")
for x, lab, color, dash, width in ((402, "10 ms", INK, "2 4", 2), (488, "15 ms", RED, "7 4", 1.6), (574, "20 ms", BLUE, "", 2)):
    path(f"M{x} 14h26", color, width, dash)
    text(x + 31, 18, lab, color=color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
