"""Magnitude of the DFT of a sampled two-tone signal: a clean line and spectral leakage.

N = 64 samples at 64 Hz (one second) of x(t) = sin(2 pi 5 t) + 0.5 sin(2 pi 12.5 t). The 5 Hz
tone completes a whole number of periods and lands in bin k = 5 with height N/2 = 32; the
12.5 Hz tone falls halfway between bins 12 and 13, so its energy leaks into many bins and its two
largest bins reach only about 10.2 instead of the on-bin height 16 (marked by a dashed line).
Only k = 0 ... N/2 is drawn: for real input the other half mirrors it.
Used by content/numerical-analysis/core-algorithms/fast-fourier-transform.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/core-algorithms/fft-spectrum-leakage.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
N = 64
t = np.arange(N) / N
x = np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 12.5 * t)
mag = np.abs(np.fft.fft(x))[: N // 2 + 1]

W, H = 640, 320
X0, X1, Y0, Y1 = 64, 610, 270, 24
YMAX = 34.0


def px(k):
    return round(X0 + 8 + k / (N // 2) * (X1 - X0 - 16))


def py(v):
    return round(Y0 - v / YMAX * (Y0 - Y1))


s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
for v in range(0, 35, 8):
    s.append(f'<path d="M{X0} {py(v)}h-5" stroke="{INK}"/>'
             f'<text x="{X0 - 9}" y="{py(v) + 4}" text-anchor="end">{v}</text>')
for k in range(0, N // 2 + 1, 4):
    s.append(f'<path d="M{px(k)} {Y0}v5" stroke="{INK}"/>'
             f'<text x="{px(k)}" y="{Y0 + 19}" text-anchor="middle">{k}</text>')
s.append(f'<text x="{(X0 + X1) // 2}" y="{H - 6}" text-anchor="middle">'
         f'bin k (frequency in Hz, since NΔt = 1 s)</text>')
s.append(f'<text x="18" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
         f'transform="rotate(-90 18 {(Y0 + Y1) // 2})">magnitude |Xₖ|</text>')
# on-bin height for the 0.5-amplitude tone
s.append(f'<path d="M{px(9)} {py(16)}H{px(17)}" stroke="{OCHRE}" stroke-width="1.5" stroke-dasharray="6 4"/>')
s.append(f'<text x="{px(17) + 6}" y="{py(16) + 4}">16: height if 12.5 Hz were on a bin</text>')
for k, v in enumerate(mag):
    col = RED if k == 5 else BLUE
    s.append(f'<path d="M{px(k)} {Y0}V{py(v)}" stroke="{col}" stroke-width="2"/>')
    if k == 5:
        s.append(f'<rect x="{px(k) - 4}" y="{py(v) - 4}" width="8" height="8" fill="{col}"/>')
    else:
        s.append(f'<circle cx="{px(k)}" cy="{py(v)}" r="3.5" fill="{col}"/>')
s.append(f'<text x="{px(5) + 10}" y="{py(32) + 5}">5 Hz tone: one bin, height <tspan font-style="italic">N</tspan>/2 = {mag[5]:.0f}</text>')
s.append(f'<text x="{px(13) + 10}" y="{py(mag[12]) - 6}">12.5 Hz tone: leaks, peaks {mag[12]:.1f} and {mag[13]:.1f}</text>')
s.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")
print("bins 5, 12, 13:", mag[5].round(3), mag[12].round(3), mag[13].round(3))
