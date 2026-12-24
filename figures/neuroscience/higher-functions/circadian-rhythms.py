"""The feedback loop of the clock genes, and how light at different body times shifts the clock.

Used by content/neuroscience/higher-functions/circadian-rhythms.md.
Right: model phase response s(p) = a sin(2 pi p / 24), a = 1 h (assumed), p in hours after the
temperature minimum. With a free-running period of 24.15 h the balance is where s = 0.15 h.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/higher-functions/circadian-rhythms.py
"""
from math import asin, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">', "<defs>"]
for n, c in (("e", INK), ("g", GREEN), ("y", OCHRE)):
    o.append(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
o.append("</defs>")
B = ' font-weight="bold" font-size="12"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def box(x, y, w, h, lines, c):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="white" stroke="{c}" stroke-width="1.8"/>')
    y0 = y + h // 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 14 * i, s, "middle", c)


def line(d, c=INK, m="", w=2, extra=""):
    e = f' marker-end="url(#{m})"' if m else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{e}{extra}/>')


text(8, 18, "Inside one clock cell", extra=B)
o.append(f'<rect x="8" y="30" width="294" height="246" rx="26" fill="none" stroke="{INK}" stroke-width="1.5"/>')
o.append(f'<rect x="20" y="42" width="270" height="122" rx="20" fill="{BLUE}" fill-opacity=".08" stroke="{BLUE}" stroke-dasharray="5 3"/>')
text(278, 156, "nucleus", "end", BLUE)
box(36, 64, 92, 40, ["CLOCK +", "BMAL1"], GREEN)
box(186, 64, 92, 40, ["genes", "PER, CRY"], INK)
line("M130 84H182", GREEN, "g")
text(156, 58, "switch on", "middle", GREEN)
line("M232 106V198", INK, "e")
text(226, 180, "hours", "end")
box(166, 202, 124, 40, ["proteins PER, CRY", "accumulate"], INK)
# inhibition back to the activator
line("M162 222H82V114", RED)
line("M68 110H96", RED, w=3)
text(88, 130, "block it", c=RED)
line("M228 244V258H172", INK, "e", 1.5, ' stroke-dasharray="4 3"')
text(166, 262, "broken down: restart", "end")
line("M300 312Q322 200 290 114L284 100", OCHRE, "y", 2)
text(8, 300, "Light at night: eye (melanopsin cells)", c=OCHRE)
text(8, 316, "to suprachiasmatic nucleus: more PER made", c=OCHRE)
text(8, 340, "One turn takes about 24 h.")

# right: phase response
X0, Y0, SX, SY = 378, 176, 12, 88
X = lambda p: round(X0 + SX * p)
Y = lambda s: round(Y0 - SY * s)
a, need = 1.0, 0.15
s = lambda p: a * sin(2 * pi * p / 24)
p2 = asin(need / a) * 12 / pi
p1 = 12 - p2
text(336, 18, "Effect of light at each body time (model)", extra=B)
for l, r in ((0, 2), (18, 24)):
    o.append(f'<rect x="{X(l)}" y="80" width="{X(r) - X(l)}" height="192" fill="{INK}" fill-opacity=".1"/>')
o.append(f'<path d="M{X0} 80V272M{X0} {Y0}H{X(24) + 6}" fill="none" stroke="{INK}"/>')
for v in (1, 0, -1):
    o.append(f'<path d="M{X0} {Y(v)}h-4" stroke="{INK}"/>')
    text(X0 - 7, Y(v) + 4, f"{v:+d} h".replace("-", "−") if v else "0", "end")
for p in (0, 6, 12, 18, 24):
    o.append(f'<path d="M{X(p)} 272v4" stroke="{INK}"/>')
    text(X(p), 289, p, "middle")
o.append(f'<path d="M{X0} 272H{X(24)}" stroke="{INK}"/>')
text(X(12), 306, "hours after the minimum of body temperature", "middle")
line("M" + "L".join(f"{X(p / 2)} {Y(s(p / 2))}" for p in range(49)), BLUE, w=2.5)
line(f"M{X0} {Y(need)}H{X(24)}", RED, w=1.4, extra=' stroke-dasharray="5 3"')
text(X(24), Y(need) - 6, "needed: +0.15 h", "end", RED)
text(X(6), Y(1) - 8, "clock moves earlier", "middle", BLUE)
text(X(12.6), Y(-0.75), "clock moves later", "end", BLUE)
o.append(f'<circle cx="{X(p1)}" cy="{Y(need)}" r="5" fill="{GREEN}"/>')
o.append(f'<circle cx="{X(p2)}" cy="{Y(need)}" r="5" fill="white" stroke="{RED}" stroke-width="2"/>')
text(336, 326, f"Filled dot: stable balance, light at hour {p1:.1f}. Open dot: unstable.")
text(336, 341, "Grey: usual sleep.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
