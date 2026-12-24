"""Beam and echoes of an ultrasonic transducer.

(a) On-axis pressure of a circular piston of radius a = 5 wavelengths,
|p| / (rho0 c v0) = 2 |sin(k (sqrt(z^2 + a^2) - z) / 2)|, with the far-field law pi a^2 / (lambda z).
(b) Synthetic echo signal at 5 MHz from a 40 mm steel plate (5912 m/s) with a flaw at 25 mm;
the arrival times are computed, the amplitudes are illustrative.
Used by content/acoustics/acoustics/ultrasound.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/acoustics/acoustics/ultrasound-beam-and-echoes.py
"""
from math import exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
Y0, Y1 = 258, 48
A = 5.0                        # piston radius in wavelengths, so the near-field length is 25
SPEED, FREQ = 5912.0, 5e6      # steel, transducer
ECHOES = [(0.0, 1.0, "front face"), (0.025, 0.35, "flaw"), (0.040, 0.7, "back wall")]


def pressure(z):
    """On-axis amplitude at distance z (in wavelengths), in units of rho0 c v0."""
    return 2 * abs(sin(pi * (sqrt(z * z + A * A) - z)))


def signal(t):
    """Sum of short wave packets at the arrival times 2 d / c (t in microseconds)."""
    s = 0.0
    for d, amp, _ in ECHOES:
        u = t - 2e6 * d / SPEED
        s += amp * exp(-(u / 0.22) ** 2) * sin(2 * pi * FREQ * 1e-6 * u)
    return s


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, width=2.0, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def ax(u):                     # (a) z in near-field lengths, 0 to 3
    return 56 + u / 3 * 264


def ay(p):                     # (a) amplitude, 0 to 2.2
    return Y0 - p / 2.2 * (Y0 - Y1)


def bx(t):                     # (b) microseconds, -1 to 15.5
    return 385 + (t + 1) / 16.5 * 280


def by(s):
    return 160 - 74 * s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<path d="M{ax(0)} {Y1}V{Y0}H{ax(3)}M{bx(-1):.0f} {Y0}H{bx(15.5):.0f}" fill="none" stroke="{INK}"/>']

out.append(text(8, 20, "(a) Pressure on the axis of a disc", "start"))
for u in range(4):
    out.append(f'<path d="M{ax(u):.0f} {Y0}v4" stroke="{INK}"/>' + text(ax(u), Y0 + 19, u))
for p in range(3):
    out.append(f'<path d="M{ax(0)} {ay(p):.1f}h-4" stroke="{INK}"/>' + text(ax(0) - 8, ay(p) + 4, p, "end"))
near = A * A
# Equal steps of the path difference q (in wavelengths), so that every zero and maximum is drawn.
qs = [A - i / 20 for i in range(1, 81)] + [1 - i / 40 for i in range(1, 34)]
zs = [(near - q * q) / (2 * q) / near for q in qs] + [3.0]
out.append(line([(ax(0), ay(pressure(0)))] + [(ax(u), ay(pressure(u * near))) for u in zs], BLUE))
far = [1.43 + i / 20 * 1.57 for i in range(21)]
out.append(line([(ax(u), ay(pi / u)) for u in far], RED, 2, "6 4"))
out.append(text(ax(1.75), ay(2.02), "far-field law", "start", RED))
out.append(text(ax(1.3), ay(1.45), "last", "middle", BLUE) + text(ax(1.3), ay(1.31), "maximum", "middle", BLUE))
out.append(text(ax(1.5), Y0 + 42, "distance / near-field length"))
out.append(text(0, 0, "relative amplitude", extra=f' transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)"'))

out.append(text(375, 20, "(b) Echoes from a steel plate", "start"))
for t in (0, 5, 10, 15):
    out.append(f'<path d="M{bx(t):.0f} {Y0}v4" stroke="{INK}"/>' + text(bx(t), Y0 + 19, t))
pts = [(bx(-1), by(0))]
for d, _, _ in ECHOES:         # dense points only around each packet
    t0 = 2e6 * d / SPEED
    pts += [(bx(t0 + i / 40), by(signal(t0 + i / 40))) for i in range(-20, 21)]
pts.append((bx(15.5), by(0)))
out.append(line(pts, BLUE, 1.4))
for d, amp, name in ECHOES:
    t0 = 2e6 * d / SPEED
    anchor, x = ("start", bx(-1)) if d == 0 else ("middle", bx(t0))
    out.append(text(x, by(amp) - 12 if d else by(amp) - 8, name, anchor))
    if d:
        out.append(text(x, by(-amp) + 22, f"{1000 * d:.0f} mm", anchor))
out.append(text(bx(7.5), Y0 + 42, "time (µs)"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
