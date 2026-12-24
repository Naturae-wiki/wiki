"""Where the balance of a cortical circuit can tip, and a model of activity spreading in it.

Used by content/neuroscience/neurological-disorders/epilepsy.md.
Right: x[n+1] = m x[n] (1 - x[n]), x[0] = 0.01, with m = 2 (1 - h) and h the fraction of spread
prevented by inhibition. All values are assumed; the point is the change of behaviour at m = 1.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/neurological-disorders/epilepsy.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 344
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">', "<defs>"]
o.append(f'<marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{GREEN}"/></marker>')
o.append(f'<marker id="r" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M5 0V10" stroke="{RED}" stroke-width="3"/></marker></defs>')
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def line(d, c=INK, m="", w=2, extra=""):
    e = f' marker-end="url(#{m})"' if m else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{e}{extra}/>')


def num(x, y, n):
    o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>')
    text(x, y + 4, n, "middle", "white", ' font-weight="bold"')


text(8, 18, "Where the balance can tip", extra=B)
for x in (74, 254):                              # pyramidal cells
    o.append(f'<path d="M{x} 62L{x + 26} 108H{x - 26}Z" fill="white" stroke="{GREEN}" stroke-width="2.5"/>')
    text(x, 102, "E", "middle", GREEN, ' font-weight="bold"')
o.append(f'<circle cx="164" cy="176" r="20" fill="white" stroke="{RED}" stroke-width="2.5"/>')
text(164, 180, "I", "middle", RED, ' font-weight="bold"')
line("M92 74Q164 36 232 74", GREEN, "g")
line("M226 98Q164 120 118 103L104 98", GREEN, "g")
line("M66 112Q80 178 138 178", GREEN, "g")
line("M176 158Q196 122 226 112", RED, "r", 2.5)
line("M152 158Q134 122 104 112", RED, "r", 2.5)
num(164, 55, 1)
num(74, 48, 2)
num(212, 142, 3)
num(196, 188, 4)
num(288, 126, 5)
for i, (n, s) in enumerate((("1", "stronger or new excitatory links"),
                            ("2", "ion channels that make a cell fire too easily"),
                            ("3", "weaker GABA release or receptors"),
                            ("4", "interneurons lost, or unable to fire"),
                            ("5", "surroundings: potassium, glutamate, chloride"))):
    text(10, 226 + 17 * i, n, extra=' font-weight="bold"')
    text(26, 226 + 17 * i, s)
text(8, 322, "E: excitatory cell, arrows. I: inhibitory", c=INK)
text(8, 337, "interneuron, bars.", c=INK)

X0, Y0 = 392, 262
X = lambda n: round(X0 + 7 * n)
Y = lambda x: round(Y0 - 700 * x)
text(352, 18, "Activity spreading in a network (model)", extra=B)
line(f"M{X0} {Y(0.3)}V{Y0}H{X(40) + 6}", w=1.5)
for v in (0, 0.1, 0.2, 0.3):
    line(f"M{X0} {Y(v)}h-4", w=1.5)
    text(X0 - 7, Y(v) + 4, f"{round(100 * v)}%", "end")
for n in range(0, 41, 10):
    line(f"M{X(n)} {Y0}v4", w=1.5)
    text(X(n), Y0 + 17, n, "middle")
text(X(20), Y0 + 34, "rounds of transmission", "middle")
text(352, 40, "cells active in each round")
for h, c, dash in ((0.6, BLUE, ' stroke-dasharray="7 4"'), (0.5, OCHRE, ' stroke-dasharray="2 4"'), (0.35, RED, "")):
    m = 2 * (1 - h)
    x, pts = 0.01, []
    for n in range(41):
        pts.append(x)
        x = m * x * (1 - x)
    print(h, m, pts[10], pts[20], pts[40], 1 - 1 / m)
    line("M" + "L".join(f"{X(n)} {Y(p)}" for n, p in enumerate(pts)), c, w=2.5, extra=dash)
    if h == 0.35:
        text(X(40), Y(pts[-1]) - 10, "inhibition 0.35: m = 1.3, runs away", "end", c)
    elif h == 0.5:
        text(X(40), Y(pts[-1]) - 12, "0.50: m = 1.0, lingers", "end", c)
text(352, 316, "Dashed line on the axis: inhibition 0.60, m = 0.8, dies out.", c=BLUE)
text(352, 332, "m: cells recruited by one active cell, at the start.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
