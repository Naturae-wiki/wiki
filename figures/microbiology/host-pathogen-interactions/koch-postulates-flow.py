"""Koch's postulates as a loop of steps, with the molecular version for a virulence gene below.

Top row: the classic postulates. A microorganism found in hosts with the disease (1) is grown in
pure culture (2), the culture causes the disease when introduced into a healthy host (3), and
the same organism is recovered from that host (4), closing the loop. Bottom row: the molecular
postulates for a gene: associated with pathogenic strains, its inactivation removes the disease
trait, and restoring it brings the trait back.
Used by content/microbiology/host-pathogen-interactions/koch-postulates.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/microbiology/host-pathogen-interactions/koch-postulates-flow.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 330
BW, BH = 138, 62           # box width and height
GAP = 32                   # horizontal gap between boxes
X0 = 18

TOP = [  # (number, line 1, line 2, colour, dash)
    ("1", "found in hosts", "with the disease", RED, ""),
    ("2", "isolated and grown", "in pure culture", OCHRE, "6 3"),
    ("3", "causes disease in", "a healthy host", RED, ""),
    ("4", "same organism", "recovered again", GREEN, "2 3"),
]
BOTTOM = [
    ("a", "gene present in", "pathogenic strains", BLUE, ""),
    ("b", "gene inactivated:", "trait lost", BLUE, "6 3"),
    ("c", "gene restored:", "trait returns", BLUE, ""),
]


def box(x, y, num, l1, l2, col, dash):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = [f'<rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="8" fill="white" stroke="{col}" '
         f'stroke-width="2.5"{d}/>',
         f'<circle cx="{x}" cy="{y}" r="11" fill="{col}"/>',
         f'<text x="{x}" y="{y + 4}" text-anchor="middle" fill="white" font-weight="bold">{num}</text>',
         f'<text x="{x + BW // 2}" y="{y + 27}" text-anchor="middle">{l1}</text>',
         f'<text x="{x + BW // 2}" y="{y + 45}" text-anchor="middle">{l2}</text>']
    return "\n".join(s)


def arrow(xa, ya, xb, yb):
    return (f'<path d="M{xa} {ya}L{xb} {yb}" stroke="{INK}" stroke-width="1.5" '
            f'marker-end="url(#a)" fill="none"/>')


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto"><path d="M0 0L10 5L0 10Z" fill="{INK}"/></marker></defs>',
     f'<text x="{X0}" y="26" font-weight="bold">Classic postulates (Koch and Loeffler, 1880s)</text>']
yt = 52
xs = [X0 + 12 + i * (BW + GAP) for i in range(len(TOP))]
for x, b in zip(xs, TOP):
    o.append(box(x, yt, *b))
for i in range(len(TOP) - 1):
    o.append(arrow(xs[i] + BW + 3, yt + BH // 2, xs[i + 1] - 4, yt + BH // 2))
# loop back from 4 to 1: re-isolated organism compared with the original
yl = yt + BH + 28
o.append(f'<path d="M{xs[3] + BW // 2} {yt + BH + 2}V{yl}H{xs[0] + BW // 2}V{yt + BH + 6}" '
         f'stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="2 3" fill="none" marker-end="url(#a)"/>')
o.append(f'<text x="{(xs[0] + xs[3] + BW) // 2}" y="{yl - 6}" text-anchor="middle" font-size="11">'
         'compared with the original isolate: identical?</text>')

yb = 214
o.append(f'<text x="{X0}" y="{yb - 26}" font-weight="bold">Molecular postulates for a virulence gene '
         '(Falkow, 1988)</text>')
xb = [X0 + 12 + i * (BW + GAP + 40) for i in range(len(BOTTOM))]
for x, b in zip(xb, BOTTOM):
    o.append(box(x, yb, *b))
for i in range(len(BOTTOM) - 1):
    o.append(arrow(xb[i] + BW + 3, yb + BH // 2, xb[i + 1] - 4, yb + BH // 2))
o.append(f'<text x="{W // 2}" y="{H - 14}" text-anchor="middle" font-size="11">'
         'Meeting the postulates is strong evidence of causation; failing one does not rule it out.</text>')
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
