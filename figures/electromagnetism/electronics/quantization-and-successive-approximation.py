"""Quantization by a 3-bit converter, and the search made by a 4-bit successive-approximation converter.

Left: output code against input voltage, and below it the error of the voltage read back (the middle
of each step minus the input). Right: the trial voltages of the search for an input of 3.30 V with
a 5.00 V reference, and the bit kept or dropped at each step.
Used by content/electromagnetism/electronics/adc-and-dac.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electronics/quantization-and-successive-approximation.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
out = []


def line(points, color=INK, width=1.5, dash=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="start", size=13, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{extra}>{s}</text>')


def vtext(x, y, s):
    text(0, 0, s, anchor="middle", extra=f' transform="translate({x} {y}) rotate(-90)"')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(a, b, after=""):
    """Symbol with a subscript, then more text back on the baseline."""
    return f'{it(a)}<tspan font-size="10" dy="4">{b}</tspan><tspan dy="-4">{after}</tspan>'


def dot(x, y, color=INK, r=3, fill=None):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>')


def box(x, y, w, h, color=INK):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{color}" '
               f'stroke-width="1.5"/>')


def head(x, y, d, color=INK):
    """Arrowhead with its tip at (x, y), pointing r, l, u or d."""
    p = {"r": "-9 -4v8", "l": "9 -4v8", "u": "-4 9h8", "d": "-4 -9h8"}[d]
    out.append(f'<path d="M{x:.1f} {y:.1f}l{p}z" fill="{color}"/>')


W, H = 660, 330
VREF = 5.0

# --- Left: 3-bit staircase and its error ---
N = 3
Q = VREF / 2 ** N
X0, S = 60, 46                    # left edge, pixels per volt
Y0, SC = 195, 19                  # row of code 0, pixels per code
YE, SE = 262, 40                  # row of zero error, pixels per volt
line([(X0, 40), (X0, Y0), (X0 + VREF * S, Y0)], width=1)
stairs, saw = [], []
for n in range(2 ** N):
    a, b = n * Q, (n + 1) * Q
    stairs += [(X0 + a * S, Y0 - n * SC), (X0 + b * S, Y0 - n * SC)]
    saw += [(X0 + a * S, YE - Q / 2 * SE), (X0 + b * S, YE + Q / 2 * SE)]
    if n % 2 or n == 0:
        text(X0 - 7, Y0 - n * SC + 4, f"{n:03b}", anchor="end")
line([(X0, Y0), (X0 + VREF * S, Y0 - VREF / Q * SC)], INK, 1, "5 4")
line(stairs, RED, 2.2)
line([(X0, YE), (X0 + VREF * S, YE)], width=1)
line(saw, BLUE, 1.8)
text(X0 - 7, YE - Q / 2 * SE + 4, "+q/2", BLUE, "end")
text(X0 - 7, YE + Q / 2 * SE + 4, "−q/2", BLUE, "end")
for v in range(6):
    line([(X0 + v * S, Y0), (X0 + v * S, Y0 + 4)], width=1)
    text(X0 + v * S, Y0 + 18, v, anchor="middle")
text(X0 + VREF * S / 2, 300, "input voltage (V); below, the error", anchor="middle")
text(X0 + 12, 58, "3-bit code", RED)
text(X0 + VREF * S / 2, 20, "Rounding to steps", anchor="middle")

# --- Right: successive approximation ---
N, VIN = 4, 3.30
Q = VREF / 2 ** N
X0, DX = 405, 56
Y0, S = 250, 40


def py(v):
    return Y0 - v * S


line([(X0, 40), (X0, Y0), (X0 + 4 * DX, Y0)], width=1)
for v in range(6):
    line([(X0 - 4, py(v)), (X0, py(v))], width=1)
    text(X0 - 8, py(v) + 4, v, anchor="end")
vtext(X0 - 30, 150, "voltage (V)")
line([(X0, py(VIN)), (X0 + 4 * DX, py(VIN))], BLUE, 1.8, "6 4")
text(X0 + 4 * DX, py(2.2), "dashed: input 3.30 V", BLUE, "end")
code, path = 0, []
for k in range(N):
    trial = code | 1 << N - 1 - k
    keep = trial * Q <= VIN
    path += [(X0 + k * DX, py(trial * Q)), (X0 + (k + 1) * DX, py(trial * Q))]
    row = py(trial * Q) + (18 if keep else -8)
    text(X0 + (k + 0.5) * DX, row, f"{trial * Q:.3f}", RED, "middle")
    text(X0 + (k + 0.5) * DX, Y0 + 20, "keep 1" if keep else "0", anchor="middle")
    if keep:
        code = trial
line(path, RED, 2.2)
text(X0 + 2 * DX, Y0 + 42, f"code {code:04b} = {code}", anchor="middle")
text(X0 + 2 * DX, 20, "Search by halves (4 bits)", anchor="middle")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
