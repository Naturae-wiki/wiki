"""Point-to-point and broadcast signalling, and the effect of gain on an input-output curve.

Used by content/neuroscience/circuits-and-plasticity/neuromodulation.md.
Right: r = 100 / (1 + exp(-g (x - 5))) for g = 0.5, 1 and 3, read at the inputs x = 4 and x = 6.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/circuits-and-plasticity/neuromodulation.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 340
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     f'<defs><marker id="e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def cell(x, y, c=BLUE, r=8):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{c}" stroke-width="2"/>')


text(10, 18, "Point to point", extra=B)
for k in range(3):
    y = 40 + 26 * k
    o.append(f'<path d="M34 {y}H120" stroke="{INK}" stroke-width="1.6" marker-end="url(#e)"/>')
    cell(26, y)
    cell(130, y)
text(160, 44, "one sender, one target,")
text(160, 60, "at a synapse;")
text(160, 80, "milliseconds")

text(10, 134, "Broadcast", extra=B)
# diffusion halos, then targets, then the axon with varicosities
var = []
branches = (170, 206, 242)
for j, y in enumerate(branches):
    for x in (112, 160, 208, 256):
        var.append((x + 12 * (j % 2), y))
o.append("".join(f'<circle cx="{x}" cy="{y}" r="21" fill="{OCHRE}" fill-opacity=".2"/>' for x, y in var))
for j, y in enumerate((152, 188, 224, 260)):
    for x in (90, 136, 184, 232, 280):
        cell(x + (6 if j % 2 else 0), y, r=6)
o.append(f'<path d="M36 206H280M60 206Q72 170 90 170H268M60 206Q72 242 90 242H268" fill="none" stroke="{OCHRE}" stroke-width="2"/>')
o.append("".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{OCHRE}"/>' for x, y in var))
cell(26, 206, OCHRE, 10)
text(10, 290, "one sender, very many targets: transmitter leaves")
text(10, 306, "swellings of the axon (dots) and spreads (shaded);")
text(10, 322, "up to seconds or longer")

# right
X0, Y0, SX, SY = 410, 282, 24, 2.3
text(372, 18, "Same inputs, different gain", extra=B)
o.append(f'<path d="M{X0} 44V{Y0}H{X0 + 10 * SX + 6}" fill="none" stroke="{INK}"/>')
for v in (0, 50, 100):
    y = round(Y0 - SY * v)
    o.append(f'<path d="M{X0} {y}h-4" stroke="{INK}"/>')
    text(X0 - 7, y + 4, str(v), "end")
for x in (0, 2, 4, 6, 8, 10):
    o.append(f'<path d="M{X0 + SX * x} {Y0}v4" stroke="{INK}"/>')
    text(X0 + SX * x, Y0 + 17, str(x), "middle")
text(X0 + 8, 40, "firing rate (spikes/s)")
text(X0 + 5 * SX, Y0 + 36, "input (arbitrary units)", "middle")


def r(x, g):
    return 100 / (1 + exp(-g * (x - 5)))


for x in (4, 6):
    o.append(f'<path d="M{X0 + SX * x} {Y0}V{round(Y0 - SY * r(x, 3)) if x == 6 else round(Y0 - SY * r(x, .5))}" stroke="{INK}" stroke-dasharray="2 4"/>')
for g, c, d in ((0.5, GREEN, ' stroke-dasharray="7 4"'), (1, BLUE, ""), (3, RED, ' stroke-dasharray="2 4"')):
    pts = "L".join(f"{round(X0 + SX * i / 4)} {round(Y0 - SY * r(i / 4, g))}" for i in range(0, 41))
    o.append(f'<path d="M{pts}" fill="none" stroke="{c}" stroke-width="2.4"{d}/>')
    o.append("".join(f'<circle cx="{X0 + SX * x}" cy="{round(Y0 - SY * r(x, g))}" r="4" fill="{c}"/>' for x in (4, 6)))
    print(g, r(4, g), r(6, g), r(6, g) - r(4, g), r(7, g), r(9, g), r(9, g) - r(7, g))
text(X0 + 88, 72, "high gain:", "end", RED)
text(X0 + 88, 87, "95 \u2212 5", "end", RED)
text(X0 + 158, 180, "medium:", "start", BLUE)
text(X0 + 158, 195, "73 \u2212 27", "start", BLUE)
text(X0 + 158, 225, "low:", "start", GREEN)
text(X0 + 158, 240, "62 \u2212 38", "start", GREEN)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
