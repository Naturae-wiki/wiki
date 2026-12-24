"""Steepening of a finite-amplitude plane sound wave and the harmonics it generates.

Left: one period of the particle velocity of a wave that starts as a pure tone, at three
distances from the source, sigma = x / x_shock = 0, 0.5 and 1. Each point of the waveform
arrives earlier by sigma * v / v0 (in units of 1/omega), so the profile is the curve
(phi - sigma * sin(phi), sin(phi)). Right: the amplitudes of the first three harmonics before
the shock, B_n = 2 J_n(n sigma) / (n sigma) (Fubini solution), with the Bessel functions
computed from their integral representation.
Used by content/acoustics/acoustics/nonlinear-acoustics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/acoustics/acoustics/nonlinear-acoustics-steepening.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
Y0, Y1 = 250, 40                      # pixel rows of the bottom and the top of both plots
LX0, LX1 = 50, 310                    # left plot columns
RX0, RX1 = 400, 640                   # right plot columns
STAGES = [(0.0, INK, "5 4", 1.5), (0.5, BLUE, "9 3 2 3", 2), (1.0, RED, "", 2.5)]
HARMONICS = [(1, INK, ""), (2, BLUE, "7 4"), (3, GREEN, "2 4")]


def bessel_j(n, x, steps=400):
    """J_n(x) = (1/pi) * integral over 0..pi of cos(n t - x sin t) dt (midpoint rule)."""
    h = pi / steps
    return sum(cos(n * (i + 0.5) * h - x * sin((i + 0.5) * h)) for i in range(steps)) * h / pi


def harmonic(n, sigma):
    """Amplitude of the n-th harmonic relative to the source amplitude, for sigma <= 1."""
    if sigma == 0:
        return 1.0 if n == 1 else 0.0
    return 2 * bessel_j(n, n * sigma) / (n * sigma)


def lx(theta):
    """Left plot: phase omega*tau (from -pi to pi) -> pixel column."""
    return LX0 + (theta + pi) / (2 * pi) * (LX1 - LX0)


def ly(v):
    """Left plot: v / v0 (from -1.15 to 1.15) -> pixel row."""
    return Y0 - (v + 1.15) / 2.3 * (Y0 - Y1)


def rx(sigma):
    return RX0 + sigma * (RX1 - RX0)


def ry(b):
    return Y0 - b / 1.05 * (Y0 - Y1)


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       f'<g fill="none" stroke="{INK}">']

# --- Left plot: waveforms ---
out.append(f'<path d="M{LX0} {Y1}V{Y0}H{LX1}V{Y1}Z"/>')
out.append(f'<path d="M{LX0} {ly(0):.0f}H{LX1}" stroke-width="0.6"/>')
ticks = "".join(f"M{lx(t):.0f} {Y0}v4" for t in (-pi, -pi / 2, 0, pi / 2, pi))
ticks += "".join(f"M{LX0} {ly(v):.0f}h-4" for v in (-1, 0, 1))
out.append(f'<path d="{ticks}"/>')
for k, (sigma, color, dashes, width) in enumerate(STAGES):
    pts = " ".join(f"{lx(phi - sigma * sin(phi)):.1f},{ly(sin(phi)):.1f}"
                   for phi in (-pi + i * 2 * pi / 80 for i in range(81)))
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="{width}"{style}/>')
    out.append(f'<path d="M58 {56 + 17 * k}h26" stroke="{color}" stroke-width="{width}"{style}/>')

# --- Right plot: harmonic amplitudes ---
out.append(f'<path d="M{RX0} {Y1}V{Y0}H{RX1}"/>')
ticks = "".join(f"M{rx(s / 4):.0f} {Y0}v4" for s in range(5))
ticks += "".join(f"M{RX0} {ry(b / 4):.0f}h-4" for b in range(5))
out.append(f'<path d="{ticks}"/>')
ends = []
for n, color, dashes in HARMONICS:
    pts = " ".join(f"{rx(i / 25):.1f},{ry(harmonic(n, i / 25)):.1f}" for i in range(26))
    style = f' stroke-dasharray="{dashes}"' if dashes else ""
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2"{style}/>')
    out.append(f'<path d="M412 {110 + 18 * (n - 1)}h26" stroke="{color}" stroke-width="2"{style}/>')
    ends.append(harmonic(n, 1.0))
out.append("</g>")

# --- Text ---
out.append('<g text-anchor="middle">')
for t, label in ((-pi, "−π"), (-pi / 2, "−π/2"), (0, "0"), (pi / 2, "π/2"), (pi, "π")):
    out.append(f'<text x="{lx(t):.0f}" y="{Y0 + 17}">{label}</text>')
out.append(f'<text x="{(LX0 + LX1) // 2}" y="{Y0 + 38}">retarded phase ω(t − x/c₀)</text>')
out.append(f'<text x="{(LX0 + LX1) // 2}" y="22">waveform: peaks arrive early, troughs late</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'particle velocity v / v₀</text>')
for s in range(5):
    out.append(f'<text x="{rx(s / 4):.0f}" y="{Y0 + 17}">{s / 4:g}</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="{Y0 + 38}">σ = distance / shock distance</text>')
out.append(f'<text x="{(RX0 + RX1) // 2}" y="22">harmonic amplitudes before the shock</text>')
out.append(f'<text transform="translate(362 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'amplitude / v₀</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in (-1, 0, 1):
    out.append(f'<text x="{LX0 - 7}" y="{ly(v) + 4:.0f}">{str(v).replace("-", "−")}</text>')
for b in range(5):
    out.append(f'<text x="{RX0 - 7}" y="{ry(b / 4) + 4:.0f}">{b / 4:g}</text>')
out.append("</g>")
for k, (sigma, color, _, _) in enumerate(STAGES):
    out.append(f'<text x="90" y="{60 + 17 * k}" fill="{color}">{it("σ")} = {sigma:g}</text>')
labels = ("fundamental", "2nd harmonic", "3rd harmonic")
for (n, color, _), b, label in zip(HARMONICS, ends, labels):
    out.append(f'<text x="444" y="{114 + 18 * (n - 1)}" fill="{color}">'
               f'{label} ({b:.2f} at σ = 1)</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
