"""Neuromuscular junction, and the safety factor as quanta released against quanta needed.

Used by content/neuroscience/motor-systems/neuromuscular-junction.md.
Bars: 25 quanta released and 12.5 needed (safety factor 2); halving the quantal size doubles
the need; repeated use lowers release by 30 per cent. Failure = Poisson P(k < need).
Not to scale. Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/motor-systems/neuromuscular-junction.py
"""
from math import ceil, exp, factorial
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 400
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">',
     f'<defs><marker id="k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']
B = ' font-weight="bold"'


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def lead(d):
    o.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')


text(200, 18, "One nerve terminal on a muscle fibre", "middle", extra=B)
# terminal, coming from the left
o.append(f'<path d="M20 74H90Q120 44 200 44Q320 44 330 104Q332 142 296 142H120Q88 142 88 104H20" fill="none" stroke="{BLUE}" stroke-width="3"/>')
text(24, 64, "motor axon", c=BLUE)
folds = (130, 180, 230, 280)
for x in folds:  # vesicles above each crest region
    for dx, dy in ((14, 126), (34, 126), (24, 106)):
        if x + dx < 312:
            o.append(f'<circle cx="{x + dx}" cy="{dy}" r="8" fill="#fff" stroke="{OCHRE}" stroke-width="2"/>')
text(200, 76, "vesicles of acetylcholine", "middle", OCHRE)
# basal lamina with esterase
o.append(f'<path d="M70 158H350" stroke="{RED}" stroke-width="2" stroke-dasharray="3 5"/>')
# muscle membrane with folds
d = "M20 174H122"
for x in folds:
    d += f"Q{x - 4} 174 {x - 4} 184V214Q{x} 224 {x + 4} 214V184Q{x + 4} 174 {x + 12} 174H{x + 38}"
o.append(f'<path d="{d}H364M372 174H390" fill="none" stroke="{INK}" stroke-width="2.5"/>')
for x in folds:  # receptors on crests
    o.append(f'<path d="M{x + 14} 174H{x + 36}" stroke="{GREEN}" stroke-width="7" stroke-linecap="butt"/>')
o.append(f'<path d="M96 174H120" stroke="{GREEN}" stroke-width="7" stroke-linecap="butt"/>')
for x in folds:  # sodium channels in depths
    o.append(f'<path d="M{x - 5} 206V214M{x + 5} 206V214" stroke="{BLUE}" stroke-width="5" stroke-linecap="butt"/>')
# T-tubule and SR
o.append(f'<path d="M364 174V262M372 174V262" stroke="{INK}" stroke-width="2"/>')
for x in (334, 376):
    o.append(f'<rect x="{x}" y="220" width="26" height="40" rx="8" fill="none" stroke="{OCHRE}" stroke-width="2"/>')
text(20, 162, "cleft")
for n, (s, c) in enumerate((("acetylcholinesterase in the cleft (red dashes)", RED), ("receptors on the crests (green bars)", GREEN), ("sodium channels in the depths (blue bars)", BLUE), ("transverse tubule (black) between two sacs of", INK), ("sarcoplasmic reticulum (ochre)", INK))):
    text(20, 290 + 17 * n, s, c=c)
text(24, 250, "muscle fibre")
o.append(f'<path d="M300 236H326" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#k)"/>')
text(294, 240, "impulse spreads", "end")
# bars
x0, y0, s = 440, 290, 6.4
text(550, 18, "Released and needed", "middle", extra=B)
text(550, 36, "quanta per impulse", "middle")
o.append(f'<path d="M{x0} 70V{y0}H{x0 + 235}" fill="none" stroke="{INK}"/>')
for v in (0, 10, 20, 30):
    o.append(f'<path d="M{x0 - 5} {round(y0 - s * v)}H{x0}" stroke="{INK}"/>')
    text(x0 - 9, round(y0 - s * v) + 4, str(v), "end", extra=' font-size="11"')
cases = ((25, 12.5, ("healthy", "")), (25, 25, ("half the", "receptors")), (17.5, 25, ("same, after", "repeated use")))
for i, (m, need, lab) in enumerate(cases):
    x = x0 + 14 + 76 * i
    o.append(f'<rect x="{x}" y="{round(y0 - s * m)}" width="24" height="{round(s * m)}" fill="{OCHRE}"/>')
    o.append(f'<rect x="{x + 28}" y="{round(y0 - s * need)}" width="24" height="{round(s * need)}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
    text(x + 26, y0 + 18, lab[0], "middle", extra=' font-size="11"')
    text(x + 26, y0 + 32, lab[1], "middle", extra=' font-size="11"')
    fail = sum(exp(-m) * m**k / factorial(k) for k in range(ceil(need)))
    print(m, need, "fail", round(fail, 4))
    text(x + 26, y0 + 54, f"{100 * fail:.1f} %" if fail < 0.1 else f"{100 * fail:.0f} %", "middle", RED, B)
text(550, y0 + 74, "computed share of impulses that fail", "middle", RED)
o.append(f'<rect x="{x0 + 10}" y="52" width="12" height="12" fill="{OCHRE}"/><rect x="{x0 + 105}" y="52" width="12" height="12" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>')
text(x0 + 27, 62, "released")
text(x0 + 122, 62, "needed")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
