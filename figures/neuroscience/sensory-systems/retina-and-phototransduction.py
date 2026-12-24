"""ON and OFF signals from one photoreceptor, and an edge seen through centre and surround.

Used by content/neuroscience/sensory-systems/retina-and-phototransduction.md.
Left: schematic voltages (first-order steps, no scale). Right: output = light at the point
minus 0.8 times the mean of its two neighbours, computed here for light 1 1 1 2 2 2.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/retina-and-phototransduction.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


B = ' font-weight="bold"'
S = ' font-size="11"'

# left: traces
text(165, 18, "One receptor, two messages", "middle", extra=B)
X0, ON, OFF, X1 = 170, 200, 280, 320
o.append(f'<rect x="{ON}" y="34" width="{OFF - ON}" height="346" fill="{OCHRE}" opacity="0.16"/>')
text((ON + OFF) // 2, 48, "light on", "middle", OCHRE, S)


def trace(y, sign, c):
    p = []
    for x in range(X0, X1 + 1, 5):
        if x <= ON:
            v = 0
        elif x <= OFF:
            v = 1 - exp(-(x - ON) / 7)
        else:
            v = exp(-(x - OFF) / 7)
        p.append(f"{x},{round(y - sign * 30 * v)}")
    o.append(f'<path d="M{X0} {y}H{X1}" stroke="{INK}" stroke-dasharray="2 4"/>')
    o.append(f'<polyline points="{" ".join(p)}" fill="none" stroke="{c}" stroke-width="2.5"/>')


def cell(y, name, sub, c):
    o.append(f'<rect x="14" y="{y - 22}" width="140" height="44" rx="8" fill="none" stroke="{c}" stroke-width="2"/>')
    text(84, y - 3, name, "middle", c, B)
    text(84, y + 13, sub, "middle", extra=S)


cell(90, "photoreceptor", "light: goes down", INK)
trace(78, -1, INK)
cell(232, "ON bipolar cell", "light: goes up", RED)
trace(247, 1, RED)
cell(346, "OFF bipolar cell", "light: goes down", BLUE)
trace(331, -1, BLUE)
text(24, 134, "less glutamate in light", extra=S)
o.append(f'<path d="M48 142V204M48 204l-5 -8M48 204l5 -8" fill="none" stroke="{RED}" stroke-width="2"/>')
text(58, 164, "mGluR6:", c=RED, extra=S)
text(58, 179, "sign inverted (&#8722;)", c=RED, extra=S)
o.append(f'<path d="M14 90H6V346H11M11 346l-5 -4M11 346l-5 4" fill="none" stroke="{BLUE}" stroke-width="2"/>')
text(24, 280, "channel receptor:", c=BLUE, extra=S)
text(24, 295, "sign kept (+)", c=BLUE, extra=S)

# right: edge
L = [1, 1, 1, 2, 2, 2]
ext = [L[0]] + L + [L[-1]]
R = [round(ext[i] - 0.8 * (ext[i - 1] + ext[i + 1]) / 2, 2) for i in range(1, 7)]
print(R)
text(525, 18, "Reporting an edge", "middle", extra=B)
x0, step, u = 400, 42, 60
for vals, y0, c, name in ((L, 178, OCHRE, "light on each point"), (R, 330, GREEN, "output: own light &#8722; 0.8 &#215; mean of neighbours")):
    text(388 if c == GREEN else x0, y0 - (134 if c == OCHRE else 88), name, c=INK, extra=S)
    for i, v in enumerate(vals):
        h = round(u * abs(v) * (0.9 if c == OCHRE else 1))
        x = x0 + i * step
        y = y0 - h if v > 0 else y0
        o.append(f'<rect x="{x}" y="{y}" width="30" height="{h}" fill="{c}" fill-opacity="0.35" stroke="{c}" stroke-width="1.5"/>')
        s = (str(v) if v >= 0 else "&#8722;" + str(-v))
        text(x + 15, y - 5 if v > 0 else y + h + 14, s, "middle")
    o.append(f'<path d="M{x0 - 8} {y0}H{x0 + 6 * step - 2}" stroke="{INK}"/>')
o.append(f'<path d="M{x0 + 3 * step - 6} 60V200M{x0 + 3 * step - 6} 262V362" stroke="{INK}" stroke-dasharray="4 4"/>')
text(x0 + 3 * step - 6, 378, "edge", "middle")
text(x0 + 50, 218, "uniform", "middle", extra=S)
text(x0 + 200, 218, "uniform", "middle", extra=S)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
