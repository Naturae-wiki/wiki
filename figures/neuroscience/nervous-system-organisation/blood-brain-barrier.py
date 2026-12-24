"""Cross-section of a brain capillary, routes through its wall, and extraction against PS/F.

Used by content/neuroscience/nervous-system-organisation/blood-brain-barrier.md.
Right: E = 1 - exp(-PS/F). The three points differ by a factor of 10 in permeability; assumed values.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/nervous-system-organisation/blood-brain-barrier.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 366
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">', "<defs>"]
for n, c in (("e", INK), ("b", BLUE), ("g", GREEN), ("r", RED), ("y", OCHRE)):
    o.append(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
o.append("</defs>")
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def line(d, c=INK, m="", w=2, extra=""):
    e = f' marker-end="url(#{m})"' if m else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{e}{extra}/>')


text(8, 18, "Routes through the capillary wall (not to scale)", extra=B)
text(8, 44, "BLOOD", extra=' font-weight="bold"')
text(8, 250, "BRAIN", extra=' font-weight="bold"')
# two endothelial cells
for x, w in ((8, 144), (156, 264)):
    o.append(f'<rect x="{x}" y="92" width="{w}" height="62" rx="8" fill="{OCHRE}" fill-opacity=".18" stroke="{OCHRE}" stroke-width="1.8"/>')
text(16, 148, "endothelial cell", c=OCHRE)
for y in (100, 108, 116):
    line(f"M150 {y}h8", INK, w=4)
# basement membrane, pericyte, end-feet
o.append(f'<rect x="8" y="160" width="412" height="7" fill="{INK}" fill-opacity=".25"/>')
o.append(f'<ellipse cx="60" cy="178" rx="46" ry="10" fill="white" stroke="{BLUE}" stroke-width="1.8"/>')
text(60, 182, "pericyte", "middle", BLUE)
for x, w in ((8, 124), (138, 88), (232, 88), (326, 94)):
    o.append(f'<rect x="{x}" y="194" width="{w}" height="20" rx="8" fill="{GREEN}" fill-opacity=".2" stroke="{GREEN}" stroke-width="1.4"/>')
text(70, 208, "astrocyte end-foot", "middle", GREEN)
# routes
line("M154 58V88", RED, "", 2.5)
line("M146 84L162 96M162 84L146 96", RED, w=2.5)
text(134, 52, "1 blocked", "middle", RED)
line("M206 58V186", INK, "e", 2.5)
text(212, 52, "2 dissolves", "middle")
line("M268 58V186", GREEN, "g", 2.5)
o.append(f'<rect x="260" y="86" width="16" height="12" fill="{GREEN}"/><rect x="260" y="148" width="16" height="12" fill="{GREEN}"/>')
text(274, 52, "3 carrier", "middle", GREEN)
line("M320 130V62", RED, "r", 2.5)
o.append(f'<circle cx="320" cy="92" r="7" fill="{RED}"/>')
text(330, 52, "4 pump", "middle", RED)
line("M386 58V80M386 158V186", BLUE, "b", 2.5)
o.append(f'<path d="M377 92a9 9 0 0 0 18 0" fill="white" stroke="{BLUE}" stroke-width="2"/><circle cx="386" cy="122" r="9" fill="white" stroke="{BLUE}" stroke-width="2"/><path d="M377 154a9 9 0 0 1 18 0" fill="white" stroke="{BLUE}" stroke-width="2"/>')
text(390, 52, "5 vesicle", "middle", BLUE)
for i, s in enumerate(("1 between the cells: closed by tight junctions (black)",
                       "2 through the membranes: oxygen, carbon dioxide",
                       "3 by a carrier: glucose (GLUT1), amino acids",
                       "4 pumped back to the blood: many drugs, toxins",
                       "5 in vesicles, after binding a receptor: transferrin")):
    text(8, 278 + 17 * i, s)

X0, Y0 = 476, 256
X = lambda l: round(X0 + 52 * (l + 2.5))           # l = log10(PS/F)
Y = lambda v: round(Y0 - 180 * v)
text(442, 18, "Share taken up in one pass", extra=B)
line(f"M{X0} {Y(1)}V{Y0}H{X(1.5) + 4}", w=1.5)
for v in (0, 0.5, 1):
    line(f"M{X0} {Y(v)}h-4", w=1.5)
    text(X0 - 7, Y(v) + 4, f"{round(100 * v)}%", "end")
for l, s in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
    line(f"M{X(l)} {Y0}v4", w=1.5)
    text(X(l), Y0 + 17, s, "middle")
text(X(-0.5), Y0 + 34, "PS / F (log scale)", "middle")
E = lambda r: 1 - exp(-r)
ls = [-2.5 + i / 10 for i in range(41)]
line("M" + "L".join(f"{X(l)} {Y(E(10 ** l))}" for l in ls), BLUE, w=2.5)
for r, n in ((3, "A"), (0.3, "B"), (0.03, "C")):
    l = log10(r)
    o.append(f'<circle cx="{X(l)}" cy="{Y(E(r))}" r="5" fill="{RED}"/>')
    text(X(l) - 10, Y(E(r)) - 7, f"{n}: {round(100 * E(r))}%", "end", RED)
    print(n, r, E(r))
text(442, 314, "A to B to C: each step a tenfold lower")
text(442, 329, "permeability. For A, blood flow sets")
text(442, 344, "the supply; for C, the wall does.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
