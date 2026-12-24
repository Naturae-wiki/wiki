"""Chemical synapse with six numbered steps, and quanta per impulse for two release probabilities.

Used by content/neuroscience/neurons-and-synapses/synaptic-transmission.md.
The bars are binomial probabilities for n = 5 release sites. Not to scale.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/neurons-and-synapses/synaptic-transmission.py
"""
from math import comb
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     '<defs>' + "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (("k", INK), ("r", RED), ("g", GREEN))) + '</defs>']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def arrow(d, c=INK, m="k", extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" marker-end="url(#{m})"{extra}/>')


def num(x, y, n):
    o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/><text x="{x}" y="{y + 4}" text-anchor="middle" fill="#fff" font-weight="bold">{n}</text>')


def vesicle(x, y):
    o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{OCHRE}" stroke-width="2"/>')
    for dx, dy in ((-5, -3), (4, -5), (0, 4), (6, 4), (-6, 5)):
        o.append(f'<circle cx="{x + dx}" cy="{y + dy}" r="2" fill="{OCHRE}"/>')


text(200, 18, "One chemical synapse (not to scale)", "middle", INK, ' font-weight="bold"')
# terminal
o.append(f'<path d="M165 30V70Q70 80 70 150V200Q70 222 95 222H165M203 222H305Q330 222 330 200V150Q330 80 235 70V30" fill="none" stroke="{BLUE}" stroke-width="3"/>')
vesicle(150, 120)
vesicle(205, 132)
vesicle(118, 206)
# fused vesicle: omega profile
o.append(f'<path d="M165 222Q176 222 174 212A14 14 0 1 1 194 212Q192 222 203 222" fill="none" stroke="{OCHRE}" stroke-width="2.5"/>')
# postsynaptic membrane
o.append(f'<path d="M50 290H146M160 290H206M220 290H350" fill="none" stroke="{INK}" stroke-width="3"/>')
for x in (153, 213):
    for s in (-1, 1):
        o.append(f'<rect x="{x + s * 9 - 4}" y="278" width="8" height="24" rx="3" fill="{GREEN}"/>')
for x, y in ((184, 210), (178, 236), (192, 240), (170, 256), (200, 258), (184, 262), (154, 270), (214, 268), (226, 246)):
    o.append(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{OCHRE}"/>')
# calcium channel
o.append(f'<rect x="240" y="212" width="8" height="20" rx="3" fill="{RED}"/><rect x="256" y="212" width="8" height="20" rx="3" fill="{RED}"/>')
arrow("M252 250V196", RED, "r")
text(268, 200, "Ca²⁺", c=RED)
# transporter and recycling
arrow("M300 262V208", INK, "k", ' stroke-dasharray="5 4"')
arrow("M150 182Q124 172 142 142", OCHRE, "k", ' stroke-dasharray="3 4"')
arrow("M200 40V66", BLUE, "k")
arrow("M153 296V326", GREEN, "g")
arrow("M213 296V326", GREEN, "g")
num(184, 52, 1)
num(284, 176, 2)
num(214, 200, 3)
num(140, 252, 4)
num(183, 318, 5)
num(318, 250, 6)
text(20, 262, "cleft")
text(20, 276, "~20 nm", extra=' font-size="11"')
text(78, 318, "receptors", "middle", GREEN)
for i, s in enumerate(("1 impulse arrives", "2 calcium enters", "3 vesicle fuses", "4 transmitter diffuses", "5 receptor channels open", "6 removal and recycling")):
    text(30 + 175 * (i % 2), 350 + 18 * (i // 2), s)
# bars
x0, y0, sc, bw = 425, 0, 260, 15
for row, (p, c, dash) in enumerate(((0.3, BLUE, ""), (0.6, RED, ' fill-opacity="0.35"'))):
    base = 180 + 170 * row
    pr = [comb(5, k) * p**k * (1 - p) ** (5 - k) for k in range(6)]
    text(x0 + 110, base - 118, f"release probability {p}, mean {5 * p:.1f}", "middle", c)
    o.append(f'<path d="M{x0} {base - 104}V{base}H{x0 + 232}" fill="none" stroke="{INK}"/>')
    for t in (0.2, 0.4):
        y = round(base - sc * t)
        if y > base - 106:
            o.append(f'<path d="M{x0 - 4} {y}H{x0}" stroke="{INK}"/>')
            text(x0 - 7, y + 4, f"{t}", "end", extra=' font-size="11"')
    for k, v in enumerate(pr):
        x = x0 + 12 + 37 * k
        h = round(sc * v)
        o.append(f'<rect x="{x}" y="{base - h}" width="24" height="{h}" fill="{c}" stroke="{c}"{dash}/>')
        text(x + 12, base - h - 4, f"{v:.2f}" if v >= 0.005 else "&lt;0.01", "middle", extra=' font-size="11"')
        text(x + 12, base + 14, str(k), "middle", extra=' font-size="11"')
text(540, 18, "Quanta released by one impulse", "middle", INK, ' font-weight="bold"')
text(540, 36, "probability, 5 release sites", "middle")
text(540, 388, "number of quanta", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
