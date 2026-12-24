"""Frequency response of simple filters, and a square wave before and after a low-pass filter.

Left: gain in decibels of the RC low-pass and high-pass filters and of the second-order LC low-pass
with quality factor 1/sqrt 2, against frequency over cutoff. Right: steady output of the RC
low-pass (1 kilohm, 0.1 microfarad) for a square wave of 500 Hz and of 5 kHz over 1.5 periods,
summed from the Fourier series of the input multiplied by the transfer function.
Used by content/electromagnetism/circuits/electric-filters.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/filter-gain-and-square-wave.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def text(x, y, s, anchor="middle", color=INK, size=13):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.8, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, size=8):
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - size * u, y1 - size * v
    line([(x0, y0), (bx, by)], color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - size / 2 * v:.1f} {by + size / 2 * u:.1f}'
               f'L{bx + size / 2 * v:.1f} {by - size / 2 * u:.1f}z" fill="{color}"/>')


def circle(x, y, r, color=INK, width=1.8, fill="none", dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def save(w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


X0, X1, Y0, Y1 = 62, 330, 262, 30       # left panel: 0.01 to 100 fc, -60 to +6 dB
RC = 1e3 * 1e-7                         # seconds


def px(u):
    return X0 + (log10(u) + 2) / 4 * (X1 - X0)


def py(db):
    return Y0 - (db + 60) / 66 * (Y0 - Y1)


line([(X0, Y1 - 6), (X0, Y0), (X1 + 5, Y0)], INK, 1)
for u, s in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
    line([(px(u), Y0), (px(u), Y0 + 5)], INK, 1)
    text(px(u), Y0 + 20, s)
for db in range(-60, 1, 20):
    line([(X0 - 5, py(db)), (X0, py(db))], INK, 1)
    text(X0 - 9, py(db) + 5, str(db).replace("-", "−"), "end")
line([(px(1), py(0)), (px(1), Y0)], INK, 0.8, "2 3")
GAINS = ((lambda u: 1 / (1 + 1j * u), RED, ""), (lambda u: 1j * u / (1 + 1j * u), BLUE, "8 4"),
         (lambda u: 1 / (1 - u * u + 1j * sqrt(2) * u), GREEN, "2 3"))
for h, color, dash in GAINS:
    us = [10 ** (-2 + i / 20) for i in range(81)]
    line([(px(u), py(20 * log10(abs(h(u))))) for u in us if 20 * log10(abs(h(u))) >= -60.01], color, 2.4, dash)
text(px(5.5), py(-5), "RC low-pass", "start", RED)
text(px(0.013), py(-15), "high-pass", "start", BLUE)
text(px(5), py(-54), "LC", "end", GREEN)
text((X0 + X1) / 2, Y0 + 42, "frequency / cutoff frequency")
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">gain, dB</text>')

# --- Right: square wave in and out ---
U0, U1, VM = 405, 645, 1.35


def qx(t):
    return U0 + t / 1.5 * (U1 - U0)


def qy(v):
    return (Y0 + Y1) / 2 - v / VM * (Y0 - Y1) / 2


def output(t, f, terms=300):
    """Output at time t (in periods) for a square wave of amplitude 1 V and frequency f."""
    total = 0
    for n in range(1, 2 * terms, 2):
        w = 2 * pi * n * f * RC
        total += 4 / (pi * n) / sqrt(1 + w * w) * sin(2 * pi * n * t - atan(w))
    return total


line([(U0, Y1), (U0, Y0), (U1 + 5, Y0)], INK, 1)
line([(U0, qy(0)), (U1, qy(0))], INK, 0.8, "2 3")
for v in (-1, 0, 1):
    line([(U0 - 5, qy(v)), (U0, qy(v))], INK, 1)
    text(U0 - 9, qy(v) + 5, str(v).replace("-", "−"), "end")
for t in (0, 0.5, 1, 1.5):
    line([(qx(t), Y0), (qx(t), Y0 + 5)], INK, 1)
    text(qx(t), Y0 + 20, f"{t:g}")
line([(qx(0), qy(1)), (qx(0.5), qy(1)), (qx(0.5), qy(-1)), (qx(1), qy(-1)), (qx(1), qy(1)), (qx(1.5), qy(1))], INK, 1.4)
line([(qx(i / 80), qy(output(i / 80, 500))) for i in range(121)], RED, 2.4)
line([(qx(i / 40), qy(output(i / 40, 5000))) for i in range(61)], BLUE, 2.4, "8 4")
text(qx(0.25), qy(1.13), "input")
text(qx(0.13), qy(0.68), "500 Hz", "start", RED)
text(qx(0.75), qy(0.17), "5 kHz", "middle", BLUE)
text((U0 + U1) / 2, Y0 + 42, "time / period")
out.append(f'<text transform="translate(372 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle" font-size="13" '
           f'fill="{INK}">voltage, V</text>')

if __name__ == "__main__":
    print(output(0.5, 500), tanh(1 / (4 * 500 * RC)), output(0.5, 5000), tanh(1 / (4 * 5000 * RC)))
    save(660, 312)
