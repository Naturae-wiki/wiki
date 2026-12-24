"""Spontaneous magnetization in the mean-field model, and a schematic hysteresis loop.

Left: positive solution of u = tanh(u TC/T) against T/TC, found by bisection, and above TC the
inverse susceptibility (T - TC)/C on an arbitrary scale.
Right: model loop M/Ms = tanh((H -+ Hc)/a) with a = 0.8 Hc, and a model first-magnetization curve,
the mean of the two branches, which starts at the origin.
Used by content/electromagnetism/fields-in-matter/ferromagnetism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/mean-field-and-hysteresis.py
"""
from math import tanh
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 700, 330
A = 0.8


def spontaneous(t):
    if t >= 1:
        return 0.0
    a, b = 1e-9, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if tanh(m / t) > m else (a, m)
    return a


def line(pts, color, dash="", width=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def sym(a, sub):
    return f'<tspan font-style="italic">{a}</tspan><tspan font-size="10" dy="3">{sub}</tspan><tspan dy="-3"> </tspan>'


def left(t, m):
    return 55 + 160 * t, 275 - 200 * m


def right(h, m):
    return 535 + 38 * h, 170 - 105 * m


def arrow(x, y, sx, sy):
    """Head at (x, y) pointing along (sx, sy)."""
    n = (sx * sx + sy * sy) ** 0.5
    u, v = sx / n, sy / n
    p = [(x + 6 * u, y + 6 * v), (x - 5 * u - 5 * v, y - 5 * v + 5 * u), (x - 5 * u + 5 * v, y - 5 * v - 5 * u)]
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{BLUE}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(f'<path d="M55 50V275H318" fill="none" stroke="{INK}"/>')
for t in (0, 0.5, 1, 1.5):
    x = left(t, 0)[0]
    out.append(f'<path d="M{x:.0f} 275v4" stroke="{INK}"/>' + text(x, 294, f"{t:g}"))
for m in (0, 0.5, 1):
    y = left(0, m)[1]
    out.append(f'<path d="M51 {y:.0f}h4" stroke="{INK}"/>' + text(47, y + 5, f"{m:g}", "end"))
ts = [0.05 * i for i in range(1, 17)] + [0.8 + 0.01 * i for i in range(1, 20)] + [0.993, 0.997, 0.999, 1]
out.append(line([left(0, 1)] + [left(t, spontaneous(t)) for t in ts], BLUE))
out.append(line([left(1, 0), left(1.6, 0.6)], RED, "7 4"))
out.append(text(55, 34, f'{sym("M", "s")} / {sym("Nm", "")}', "start"))
out.append(text(72, 125, "ordered", "start", BLUE))
out.append(text(248, 122, "1 / susceptibility", "middle", RED))
out.append(text(170, 318, f'{sym("T", "")}/ {sym("T", "C")}', "start"))
# Right: loop
out.append(f'<path d="M370 170H695M535 45V295" stroke="{INK}"/>')
hs = [-4 + 0.2 * i for i in range(41)]
down = [right(h, tanh((h + 1) / A)) for h in hs]
up = [right(h, tanh((h - 1) / A)) for h in hs]
out.append(line(down, BLUE) + line(up, BLUE))
out.append(line([right(h, (tanh((h + 1) / A) + tanh((h - 1) / A)) / 2) for h in hs[20:]], RED, "2 3"))
for s in (1, -1):
    h = -1.0 * s
    slope = (1 - tanh((h + s) / A) ** 2) / A
    x, y = right(h - 0.35 * s, tanh((h - 0.35 * s + s) / A))
    out.append(arrow(x, y, -38 * s, 105 * s * slope))
mr = tanh(1 / A)
for x, y in (right(0, mr), right(-1, 0)):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{INK}"/>')
out.append(text(508, right(0, mr)[1] - 6, sym("M", "r"), "start"))
out.append(text(462, 162, "−" + sym("H", "c"), "start"))
out.append(text(687, 188, '<tspan font-style="italic">H</tspan>'))
out.append(text(535, 34, '<tspan font-style="italic">M</tspan>'))
out.append(text(640, 58, "saturation"))
out.append(text(604, 118, "dotted:", "start", RED) + text(604, 135, "first curve", "start", RED))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
