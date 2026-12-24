"""Intensity of eleven equally spaced modes of equal amplitude, with equal and with random phases.

Left: the phase of each mode at t = 0, drawn as a clock hand. Right: the intensity of the sum over
two and a half round trips, in units of the intensity of one mode, computed from the same phases.
Used by content/optics/lasers/mode-locking.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/lasers/mode-phases-and-pulses.py
"""
from cmath import exp
from math import cos, pi, sin
from pathlib import Path
from random import Random

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, M = 660, 360, 11
RNG = Random(4)
ROWS = [("equal phases", RED, [0.0] * M, 160), ("random phases", BLUE, [RNG.uniform(0, 2 * pi) for _ in range(M)], 310)]
SPAN, TOP = 2.5, 121            # time range in round trips; top of the intensity scale


def intensity(t, phases):
    """|sum of exp(i(phase - 2 pi m t))|^2, with t in round-trip times."""
    return abs(sum(exp(1j * (p - 2 * pi * m * t)) for m, p in enumerate(phases))) ** 2


def px(t):
    return 330 + t / SPAN * 310


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none">']
text = []
for label, color, phases, yb in ROWS:
    yc = yb - 55
    for m, p in enumerate(phases):
        x = 24 + 24 * m
        out.append(f'<circle cx="{x}" cy="{yc}" r="9.5" stroke="{INK}" stroke-width=".8"/>')
        out.append(f'<path d="M{x} {yc}l{9.5 * sin(p):.1f} {-9.5 * cos(p):.1f}" stroke="{color}" stroke-width="2.5"/>'
                   f'<path d="M{x} {yc + 9.5}V{yb}" stroke="{INK}" stroke-width=".8"/>')
    out.append(f'<path d="M10 {yb}H290m-7 -4l7 4l-7 4M330 {yb - 118}V{yb}H640" stroke="{INK}"/>')
    n = 300
    pts = " ".join(f"{px(SPAN * k / n):.1f},{yb - 110 * intensity(SPAN * k / n - .25, phases) / TOP:.1f}"
                   for k in range(n + 1))
    out.append(f'<path d="M330 {yb - 110 * M / TOP:.1f}H640" stroke="{INK}" stroke-dasharray="2 3"/>')
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="1.8"/>')
    out.append(f'<path d="M330 {yb - 110}h-5M330 {yb - 110 * M / TOP:.1f}h-5" stroke="{INK}"/>')
    text.append(f'<text x="144" y="{yc - 24}" text-anchor="middle" fill="{color}">{label}</text>')
    text += [f'<text x="321" y="{yb - 110 * v / TOP + 4:.1f}" text-anchor="end">{v}</text>' for v in (M, TOP)]
a, b = px(0.25), px(1.25)
out.append(f'<path d="M{a + 3:.1f} 108H{b - 3:.1f}m-6 -3.5l6 3.5l-6 3.5M{a + 9:.1f} 104.5l-6 3.5l6 3.5" '
           f'stroke="{INK}"/></g>')
text += [f'<text x="{x}" y="{y}" text-anchor="middle">{t}</text>' for x, y, t in (
    (144, 20, "phases of the modes"), (485, 20, "intensity / that of one mode"),
    (144, 334, "frequency"), (485, 334, "time"), (round((a + b) / 2, 1), 98, "round trip"))]
out += text + ["</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
