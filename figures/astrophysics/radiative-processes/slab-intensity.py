"""Radiation crossing a uniform slab.

Left: a ray enters a slab with intensity I0, is partly absorbed and gains emission inside, and
leaves with intensity I. Right: the formal solution I = I0 exp(-tau) + S (1 - exp(-tau)) for a
uniform source function S, plotted as I/S against the optical depth tau for three incoming
intensities. Every curve tends to S once the slab is optically thick.
Used by content/astrophysics/radiative-processes/radiative-transfer.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/radiative-processes/slab-intensity.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 720, 300
PX0, PX1, PY0, PY1 = 400, 690, 250, 40   # right panel plot box
TAU_MAX, Y_MAX = 5.0, 2.2
# Incoming intensity I0/S, colour, dash pattern, marker shape (colour is never the only cue).
CASES = [(2.0, RED, "", "circle"), (0.5, BLUE, "7 4", "square"), (0.0, GREEN, "2 4", "triangle")]


def text(x, y, s, colour=INK, size=13, anchor="middle", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{st}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.4, dash="", head=False):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    marker = ' marker-end="url(#h)"' if head else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{extra}{marker}/>')


def marker(x, y, shape, colour):
    if shape == "circle":
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{colour}"/>'
    if shape == "square":
        return f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{colour}"/>'
    return f'<path d="M{x:.1f},{y - 5.5:.1f} L{x + 5:.1f},{y + 4:.1f} L{x - 5:.1f},{y + 4:.1f} z" fill="{colour}"/>'


def gx(t):
    return PX0 + (PX1 - PX0) * t / TAU_MAX


def gy(v):
    return PY0 - (PY0 - PY1) * v / Y_MAX


parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
    'font-family="sans-serif">',
    f'<defs><marker id="h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
    f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>',
]
# Left panel: slab and ray.
parts.append(f'<rect x="120" y="60" width="120" height="170" fill="{OCHRE}" fill-opacity="0.18" '
             f'stroke="{OCHRE}" stroke-width="1.4"/>')
parts += [seg(30, 145, 112, 145, INK, 2, head=True), seg(248, 145, 330, 145, INK, 2, head=True),
          text(70, 134, "I₀", INK, 15, italic=True), text(290, 134, "I", INK, 15, italic=True),
          text(180, 50, "slab: absorption α, emission j", INK, 12),
          text(180, 252, "τ = ∫ α ds", INK, 13, italic=True),
          text(180, 272, "S = j / α", INK, 13, italic=True)]
# Wavy arrows inside the slab for emission (out) and a small cross for absorption.
for (x, y) in ((140, 100), (165, 195)):
    parts.append(f'<path d="M{x},{y} q6,-8 12,0 t12,0 t12,0" fill="none" stroke="{RED}" stroke-width="1.4"/>')
parts.append(text(158, 120, "emits", RED, 11))
parts += [seg(203, 92, 217, 106, BLUE, 1.6), seg(217, 92, 203, 106, BLUE, 1.6), text(210, 122, "absorbs", BLUE, 11)]
parts.append(seg(120, 145, 240, 145, INK, 1, "3 3"))
# Right panel: axes.
parts += [seg(PX0, PY0, PX1 + 6, PY0), seg(PX0, PY0, PX0, PY1 - 6)]
for t in range(0, 6):
    parts += [seg(gx(t), PY0, gx(t), PY0 + 5), text(gx(t), PY0 + 19, str(t), INK, 12)]
for v in (0, 1, 2):
    parts += [seg(PX0 - 5, gy(v), PX0, gy(v)), text(PX0 - 9, gy(v) + 4, str(v), INK, 12, "end")]
parts += [text((PX0 + PX1) / 2, PY0 + 38, "optical depth τ", INK, 13),
          text(PX0 - 10, PY1 - 14, "I / S", INK, 13, "start", True),
          seg(PX0, gy(1), PX1, gy(1), INK, 1, "3 3")]
for i0, colour, dash, shape in CASES:
    pts = [f"{gx(t):.1f},{gy(i0 * exp(-t) + 1 - exp(-t)):.1f}" for t in [k * 0.1 for k in range(51)]]
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{colour}" stroke-width="2"{extra}/>')
    for t in (0.0, 1.0, 3.0):
        parts.append(marker(gx(t), gy(i0 * exp(-t) + 1 - exp(-t)), shape, colour))
# Legend in the empty lower right corner.
for k, (i0, colour, dash, shape) in enumerate(CASES):
    y = gy(0.62) + 20 * k
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    parts.append(f'<line x1="{gx(2.6):.1f}" y1="{y:.1f}" x2="{gx(3.3):.1f}" y2="{y:.1f}" stroke="{colour}" '
                 f'stroke-width="2"{extra}/>')
    parts.append(marker(gx(2.95), y, shape, colour))
    parts.append(text(gx(3.45), y + 4, f"I₀ = {i0:g} S", colour, 12, "start"))
parts.append(text(gx(4.2), gy(1) - 8, "I → S", INK, 12))
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
