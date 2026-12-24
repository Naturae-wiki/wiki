"""Dephasing of a two-state system coupled to N environment spins.

Left: decoherence factor r(t) = product of cos(g_k t) for N = 1, 4 and 20 spins, with the Gaussian
approximation for N = 20. Right: probability of the outcome + after a phase phi is applied,
P = (1 + |r| cos phi) / 2, for three values of |r|.
Used by content/quantum-mechanics/open-systems/decoherence.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/open-systems/coherence-decay.py
"""
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def curve(points, color, dash="", width=2):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
COUPLINGS = [0.5 + sqrt(p) % 1 for p in PRIMES]  # irregular values between 0.5 g and 1.5 g
Y0, Y1 = 250, 34


def r(t, n):
    """Decoherence factor at time t (in units of 1/g) for the first n spins; one spin has g_1 = g."""
    if n == 1:
        return cos(t)
    result = 1.0
    for g in COUPLINGS[:n]:
        result *= cos(g * t)
    return result


def px(t):
    return 58 + 275 * t / 7


def py(v):
    return Y0 - (Y0 - Y1) * (v + 1) / 2


path(f"M58 {Y1}V{Y0}H333" + "".join(f"M{px(t):.1f} {Y0}v4" for t in range(8))
     + "".join(f"M58 {py(v / 2):.1f}h-4" for v in range(-2, 3)))
path(f"M58 {py(0):.1f}H333", INK, 0.6)
for t in range(8):
    text(px(t), Y0 + 17, t)
for v in range(-2, 3):
    text(50, py(v / 2) + 4, f"{v / 2:g}".replace("-", "−"), "end")
text(195, Y0 + 38, f'time × g')
vtext(16, 142, f'decoherence factor r')
for n, color, dash, w in ((1, INK, "6 4", 1.5), (4, BLUE, "2 3", 2), (20, RED, "", 2.4)):
    curve([(px(i / 20), py(r(i / 20, n))) for i in range(141)], color, dash, w)
s2 = sum(g * g for g in COUPLINGS)
for i in range(1, 9):
    out.append(f'<circle cx="{px(i / 10):.1f}" cy="{py(exp(-s2 * i * i / 200)):.1f}" r="2.8" fill="white" stroke="{RED}"/>')
for k, (label, color, dash, w) in enumerate((("1", INK, "6 4", 1.5), ("4", BLUE, "2 3", 2), ("20", RED, "", 2.4))):
    path(f"M{66 + 88 * k} 16h22", color, w, dash)
    text(92 + 88 * k, 20, f'N = {label}', "start", color)

# --- Right: fringes ---


def qx(phi):
    return 420 + 245 * phi / 4


def qy(p):
    return Y0 - (Y0 - Y1) * p


path(f"M420 {Y1}V{Y0}H665" + "".join(f"M{qx(i):.1f} {Y0}v4" for i in range(5))
     + "".join(f"M420 {qy(p / 4):.1f}h-4" for p in range(5)))
for i in range(5):
    text(qx(i), Y0 + 17, ("0", "π", "2π", "3π", "4π")[i])
for p in range(5):
    text(412, qy(p / 4) + 4, f"{p / 4:g}", "end")
text(542, Y0 + 38, f'applied phase φ')
vtext(374, 142, "probability of the outcome +")
for k, (v, color, dash) in enumerate(((1, INK, "6 4"), (0.5, BLUE, "2 3"), (0, RED, ""))):
    curve([(qx(i / 15), qy((1 + v * cos(pi * i / 15)) / 2)) for i in range(61)], color, dash)
    path(f"M{424 + 86 * k} 16h22", color, 2, dash)
    text(450 + 86 * k, 20, f'|r| = {v:g}', "start", color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
