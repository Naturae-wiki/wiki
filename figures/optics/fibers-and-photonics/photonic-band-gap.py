"""Band structure of a quarter-wave stack, and transmission of a finite stack without and with a defect.

Layers of index 2.30 and 1.45, each a quarter wavelength thick at the frequency w0. Left: frequency
against Bloch wavenumber, from the exact dispersion relation; gaps shaded; dashed, a uniform medium
with the same low-frequency speed. Right, on the same frequency axis: transmitted fraction in air of
19 layers, and of 19 layers whose tenth is twice as thick.
Used by content/optics/fibers-and-photonics/photonic-crystals.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/fibers-and-photonics/photonic-band-gap.py
"""
from math import acos, asin, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 370
NH, NL, WMAX = 2.30, 1.45, 2.25
out = []


def line(points, color=INK, width=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def yy(w):
    return 310 - w / WMAX * 270


def half_trace(w):
    """cos(Ka) at frequency w, in units of w0."""
    p = pi / 2 * w
    return cos(p) ** 2 - (NH / NL + NL / NH) / 2 * sin(p) ** 2


def transmission(w, layers):
    """Layers as (index, optical thickness in quarter waves), in air, normal incidence."""
    a, b, c, d = 1, 0, 0, 1
    for n, q in layers:
        p = pi / 2 * w * q
        m = (cos(p), -1j * sin(p) / n, -1j * n * sin(p), cos(p))
        a, b, c, d = (a * m[0] + b * m[2], a * m[1] + b * m[3],
                      c * m[0] + d * m[2], c * m[1] + d * m[3])
    return abs(2 / (a + b + c + d)) ** 2


half_gap = 2 / pi * asin((NH - NL) / (NH + NL))
lo, hi = 1 - half_gap, 1 + half_gap
PANELS = [(62, 262), (330, 470), (508, 648)]
for x0, x1 in PANELS:
    out.append(f'<rect x="{x0}" y="{yy(hi):.1f}" width="{x1 - x0}" height="{yy(lo) - yy(hi):.1f}" '
               f'fill="{BLUE}" fill-opacity="0.16"/>')
    line([(x0, yy(WMAX)), (x0, yy(0)), (x1, yy(0))], width=1)
    line([(x0 - 4, yy(v)) if i % 2 else (x0, yy(v)) for v in (0, 1, 2) for i in (0, 1, 2)], width=1)
    for v in (0, 1, 2):
        text(x0 - 8, yy(v) + 4, v, anchor="end")

# --- Bands ---
x0, x1 = PANELS[0]


def kx(ka):
    return x0 + ka / pi * (x1 - x0)


for a, b, flip in ((0, lo, 0), (hi, 2, 0), (2, WMAX, 0)):
    ws = [a + (b - a) * (1 - cos(pi * i / 40)) / 2 for i in range(41)]
    line([(kx(acos(max(-1, min(1, half_trace(w))))), yy(w)) for w in ws], INK, 2.2)
slope = pi / 2 * (1 / NH + 1 / NL) * sqrt(NH * NL)      # Ka per unit of w/w0, uniform medium
top = pi / slope
line([(kx(0), yy(0)), (kx(pi), yy(top)), (kx(0), yy(2 * top))], RED, 1.3, "5 4")
for v, s in ((0, "0"), (pi / 2, "π/2"), (pi, "π")):
    line([(kx(v), yy(0)), (kx(v), yy(0) + 4)], width=1)
    text(kx(v), yy(0) + 18, s)
text((x0 + x1) / 2, 350, "Bloch wavenumber × period, Ka")
text((x0 + x1) / 2, 20, "Infinite stack: bands")
text(kx(0.9), yy(1) + 5, "band gap", BLUE)
text(0, 0, "frequency ω / ω₀", extra=' transform="translate(20 175) rotate(-90)"')

# --- Transmission ---
stacks = [("19 layers", [(NH, 1), (NL, 1)] * 9 + [(NH, 1)], INK),
          ("with a defect", [(NH, 1), (NL, 1)] * 4 + [(NH, 1), (NL, 2)] + [(NH, 1), (NL, 1)] * 4
           + [(NH, 1)], RED)]
for (x0, x1), (name, layers, color) in zip(PANELS[1:], stacks):
    ws = [WMAX * i / 260 for i in range(261)] + [1 + s * d for d in (.0008, .0016, .003, .006, .012)
                                                 for s in (-1, 1)] + [1.0]
    line([(x0 + (x1 - x0) * transmission(w, layers), yy(w)) for w in sorted(set(ws))], color, 1.4)
    for v in (0, 1):
        line([(x0 + (x1 - x0) * v, yy(0)), (x0 + (x1 - x0) * v, yy(0) + 4)], width=1)
        text(x0 + (x1 - x0) * v, yy(0) + 18, v)
    text((x0 + x1) / 2, 20, name, color)
    text((x0 + x1) / 2, 350, "transmission")

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
