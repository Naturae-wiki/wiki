"""Decay of sound in a classroom, and the mass law for a wall.

(a) Level after the source stops, from Sabine's diffuse-field balance, for a 10 x 7 x 3 m room with
a hard ceiling (absorption coefficient 0.03) and an absorbing one (0.70); everything else is 0.03.
(b) Transmission loss of a limp wall at normal incidence, 10 log10(1 + (omega m / 2 z0)^2).
Used by content/acoustics/acoustics/architectural-acoustics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/acoustics/acoustics/reverberation-and-mass-law.py
"""
from math import log, log10, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 330
Y0, Y1 = 268, 44                 # pixel rows of the bottom and top of both plots
C, Z0 = 343.21, 1.2041 * 343.21  # air at 20 degrees C
V, FLOOR, WALLS = 210.0, 70.0, 102.0


def absorption(ceiling):
    return 0.03 * (FLOOR + WALLS) + ceiling * FLOOR


def t60(a):
    return 24 * log(10) / C * V / a


def loss(m, f):
    return 10 * log10(1 + (pi * f * m / Z0) ** 2)


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.2"{d}/>'


def ax(t):                       # (a) seconds -> column
    return 62 + t / 5 * 260


def ay(level):                   # (a) decibels (0 to -75) -> row
    return Y1 - level / 75 * (Y0 - Y1)


def bx(f):                       # (b) hertz, 63 to 4000, logarithmic -> column
    return 408 + log10(f / 62.5) / log10(64) * 255


def by(tl):                      # (b) decibels, 0 to 80 -> row
    return Y0 - tl / 80 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M{ax(0)} {Y1}V{Y0}H{ax(5)}M{bx(62.5)} {Y1}V{Y0}H{bx(4000):.0f}" fill="none" stroke="{INK}"/>']

out.append(text(8, 20, "(a) Decay after the source stops", "start"))
for t in range(6):
    out.append(f'<path d="M{ax(t):.0f} {Y0}v4" stroke="{INK}"/>' + text(ax(t), Y0 + 19, t))
for lv in (0, -20, -40, -60):
    out.append(f'<path d="M{ax(0)} {ay(lv):.1f}h-4" stroke="{INK}"/>'
               + text(ax(0) - 7, ay(lv) + 4, str(lv).replace("-", "−"), "end"))
out.append(text(ax(2.5), Y0 + 42, "time (s)"))
out.append(text(0, 0, "sound level (dB)", extra=f' transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)"'))
a_hard, a_soft = absorption(0.03), absorption(0.70)
for a, color, dash in ((a_hard, BLUE, ""), (a_soft, RED, "7 4")):
    start = -10 * log10(a / a_hard)
    t_end = min(5, (75 + start) / 60 * t60(a))
    out.append(line([(ax(0), ay(start)), (ax(t_end), ay(start - 60 * t_end / t60(a)))], color, dash))
    out.append(f'<circle cx="{ax(t60(a)):.1f}" cy="{ay(start - 60):.1f}" r="5" fill="{color}"/>')
out.append(text(ax(2.35), ay(-19), f"hard ceiling, {t60(a_hard):.1f} s", "start", BLUE))
out.append(text(ax(0.95), ay(-68), f"absorbing ceiling, {t60(a_soft):.2f} s", "start", RED))

out.append(text(360, 20, "(b) Mass law for a wall", "start"))
for f, name in ((125, "125"), (250, "250"), (500, "500"), (1000, "1k"), (2000, "2k"), (4000, "4k")):
    out.append(f'<path d="M{bx(f):.1f} {Y0}v4" stroke="{INK}"/>' + text(bx(f), Y0 + 19, name))
for tl in (0, 20, 40, 60, 80):
    out.append(f'<path d="M{bx(62.5)} {by(tl):.1f}h-4" stroke="{INK}"/>'
               + text(bx(62.5) - 7, by(tl) + 4, tl, "end"))
out.append(text((bx(62.5) + bx(4000)) / 2, Y0 + 42, "frequency (Hz)"))
out.append(text(0, 0, "transmission loss (dB)",
                extra=f' transform="translate(366 {(Y0 + Y1) // 2}) rotate(-90)"'))
for m, color, dash in ((240, BLUE, ""), (12, RED, "7 4")):
    fs = [62.5 * 2 ** (i / 4) for i in range(25)]
    out.append(line([(bx(f), by(loss(m, f))) for f in fs if loss(m, f) <= 80], color, dash))
out.append(text(bx(105), by(66), "240 kg/m²", "start", BLUE))
out.append(text(bx(900), by(28), "12 kg/m²", "start", RED))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
