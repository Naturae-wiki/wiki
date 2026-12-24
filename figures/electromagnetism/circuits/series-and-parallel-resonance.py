"""Series resonance for three quality factors, and currents in a parallel resonant circuit.

Left: I/Imax = 1/sqrt(1 + Q^2 (x - 1/x)^2), x = omega/omega0, for Q = 2, 5, 20, and the
half-power level 1/sqrt 2.
Right: coil (10 mH, 20 ohm) in parallel with 1 microfarad, source amplitude 10 V: amplitudes of the
currents in the coil, in the capacitor and in the source, from complex admittances.
Used by content/electromagnetism/circuits/circuit-resonance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/series-and-parallel-resonance.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 720, 320
R, L, C, V0 = 20.0, 1e-2, 1e-6, 10.0


def current(x, q):
    return 1 / sqrt(1 + q * q * (x - 1 / x) ** 2)


def branches(f):
    """Coil, capacitor and source current amplitudes in mA at frequency f."""
    w = 2 * pi * f
    coil, cap = V0 / (R + 1j * w * L), V0 * 1j * w * C
    return abs(coil) * 1e3, abs(cap) * 1e3, abs(coil + cap) * 1e3


def pl(x, y):
    return 55 + 180 * (x - 0.4), 265 - 205 * y


def pr(f, i):
    return 420 + 160 * (f / 1000 - 1), 265 - i * 1.3


def line(pts, color, dash="", width=2.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# Left
out.append(f'<path d="M55 45V265H350M420 45V265H675" fill="none" stroke="{INK}"/>')
for x in (0.5, 1.0, 1.5, 2.0):
    a = pl(x, 0)[0]
    out.append(f'<path d="M{a:.0f} 265v4" stroke="{INK}"/>' + text(a, 284, f"{x:g}"))
for y in (0, 0.5, 1):
    b = pl(0.4, y)[1]
    out.append(f'<path d="M51 {b:.0f}h4" stroke="{INK}"/>' + text(47, b + 5, f"{y:g}", "end"))
xs = sorted([0.4 + 0.04 * i for i in range(41)] + [0.9 + 0.01 * i for i in range(21)])
for q, color, dash in ((2, RED, "2 4"), (5, BLUE, "8 4"), (20, INK, "")):
    out.append(line([pl(x, current(x, q)) for x in xs], color, dash))
half = pl(0.4, sqrt(0.5))[1]
out.append(f'<path d="M55 {half:.1f}H350" stroke="{INK}" stroke-width="0.8"/>')
out.append(text(350, half - 6, "half power", "end"))
out.append(text(262, 152, "Q = 2", "start", RED) + text(230, 196, "5", "start", BLUE) + text(193, 230, "20", "start"))
out.append(text(55, 32, "current / current at resonance", "start") + text(202, 306, "frequency / resonance frequency"))
# Right
for f in (1000, 1500, 2000, 2500):
    a = pr(f, 0)[0]
    out.append(f'<path d="M{a:.0f} 265v4" stroke="{INK}"/>' + text(a, 284, f"{f / 1000:g}"))
for i in (0, 50, 100, 150):
    b = pr(1000, i)[1]
    out.append(f'<path d="M416 {b:.0f}h4" stroke="{INK}"/>' + text(412, b + 5, i, "end"))
fs = sorted([1000 + 50 * i for i in range(32)] + [1525, 1560, 1575, 1590, 1625])
for k, color, dash in ((0, BLUE, "8 4"), (1, RED, "2 4"), (2, INK, "")):
    out.append(line([pr(f, branches(f)[k]) for f in fs], color, dash))
out.append(text(440, 68, "coil", "start", BLUE) + text(610, 62, "capacitor", "end", RED) + text(532, 256, "source", "middle"))
out.append(text(420, 32, "current amplitude (mA)", "start") + text(548, 306, "frequency (kHz)"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
