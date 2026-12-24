"""Stable stratification: the buoyancy force on a displaced parcel, and beams of internal waves.

Left: density falls evenly with height; a parcel moved up or down keeps its density and is pushed
back. Right: a small body shaken at half the buoyancy frequency N in a uniformly stratified fluid
sends waves only along four beams, whose angle from the vertical satisfies cos(theta) = omega/N.
Used by content/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import acos, cos, hypot, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
RATIO = 0.5                 # omega / N
TH = acos(RATIO)            # angle of the beams from the vertical


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def arrow(x0, y0, x1, y1, color, width=2, s=9):
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    a, b = x1 - s * ux, y1 - s * uy
    return (f'<path d="M{x0:.1f} {y0:.1f}L{a:.1f} {b:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x1:.1f},{y1:.1f} {a - .4 * s * uy:.1f},{b + .4 * s * ux:.1f} '
            f'{a + .4 * s * uy:.1f},{b - .4 * s * ux:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none">']

# --- Left: density profile and two displaced parcels ---
XA, YT, YB = 34, 46, 286


def rho(y):
    """Pixel column of the density of the surroundings at pixel row y."""
    return 90 + (y - YT) / (YB - YT) * 130


out.append(text(150, 20, "A displaced parcel"))
out.append(arrow(XA, YB, XA, YT - 8, INK, 1) + arrow(XA, YB, 270, YB, INK, 1))
out.append(text(XA - 14, YT + 4, "z") + text(240, YB + 20, "density"))
out.append(f'<path d="M{rho(YT):.0f} {YT}L{rho(YB):.0f} {YB}" stroke="{INK}" stroke-width="2.2"/>')
y0 = 166
for y1, name, color in ((96, "heavier than", RED), (236, "lighter than", BLUE)):
    out.append(f'<path d="M{rho(y0):.0f} {y0}V{y1}" stroke="{color}" stroke-dasharray="4 4"/>')
    up = -1 if y1 < y0 else 1
    out.append(arrow(rho(y0), y1, rho(y0), y1 - up * 44, color, 3, 11))
    out.append(f'<circle cx="{rho(y0):.0f}" cy="{y1}" r="8" fill="{color}"/>')
out.append(f'<circle cx="{rho(y0):.0f}" cy="{y0}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
out.append(text(172, 90, "heavier than its", RED, "start") + text(172, 106, "surroundings", RED, "start"))
out.append(text(140, 236, "lighter", BLUE, "end") + text(140, 252, "than its", BLUE, "end")
           + text(140, 268, "surroundings", BLUE, "end"))
out.append(text(172, 162, "rest level", INK, "start"))

# --- Right: beams from a vibrating body ---
XC, YC, L = 478, 170, 142
out.append(text(XC, 20, "A body shaken at ω = N/2"))
for sx in (1, -1):
    for sy in (1, -1):                       # sy = 1: beam going up
        ux, uy = sx * sin(TH), -sy * cos(TH)  # along the beam, in pixels
        nx, ny = sx * cos(TH), sy * sin(TH)   # across it: the way the phase moves
        for q in (-15, -5, 5, 15):
            dash = "" if q in (-15, 5) else ' stroke-dasharray="5 4"'
            col = RED if q in (-15, 5) else BLUE
            out.append(f'<path d="M{XC + 34 * ux + q * nx:.1f} {YC + 34 * uy + q * ny:.1f}'
                       f'l{(L - 34) * ux:.1f} {(L - 34) * uy:.1f}" stroke="{col}" '
                       f'stroke-width="1.6"{dash}/>')
out.append(f'<circle cx="{XC}" cy="{YC}" r="11" fill="{INK}"/>')
out.append(arrow(XC, YC - 13, XC, YC - 34, INK, 1.5, 7) + arrow(XC, YC + 13, XC, YC + 34, INK, 1.5, 7))
# annotate the upper right beam
ux, uy, nx, ny = sin(TH), -cos(TH), cos(TH), sin(TH)
px, py = XC + 78 * ux - 24 * nx, YC + 78 * uy - 24 * ny
out.append(arrow(px, py, px + 52 * ux, py + 52 * uy, GREEN, 2.5))
out.append(text(px + 14, py - 26, "energy", GREEN, "end"))
px, py = XC + 104 * ux + 20 * nx, YC + 104 * uy + 20 * ny
out.append(arrow(px, py, px + 32 * nx, py + 32 * ny, INK, 2))
out.append(text(px + 24, py + 26, "crests", INK, "start"))
# the angle, on the upper left beam
out.append(f'<path d="M{XC} {YC - 38}V62" stroke="{INK}" stroke-dasharray="2 3"/>')
R = 84
out.append(f'<path d="M{XC} {YC - R}A{R} {R} 0 0 0 {XC - R * sin(TH):.1f} {YC - R * cos(TH):.1f}" '
           f'stroke="{INK}"/>')
out.append(text(XC - 48, YC - 84, "θ = 60°"))
out.append(text(XC, 304, "cos θ = ω/N"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
