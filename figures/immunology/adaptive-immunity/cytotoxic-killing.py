"""How a cytotoxic T cell kills, and how damage from several hits adds up.

Left: contact, granules, perforin pores, granzymes, and the second route through Fas.
Right: damage that halves every 57 min, for one hit every 18 min and every 60 min (threshold invented).
Used by content/immunology/adaptive-immunity/cytotoxic-t-lymphocytes.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/adaptive-immunity/cytotoxic-killing.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def circle(x, y, r, fill="white", c=INK, w=1.5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')


def rect(x, y, w, h, fill="white", c=INK, sw=1.5, rx=0, extra=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
             f'stroke="{c}" stroke-width="{sw}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def curve(pts, c, w=2.2, extra=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", extra)


# ---- left: the contact
title(12, 20, "The contact, in section")
rect(12, 40, 330, 128, LBLUE, BLUE, 2, 26)
text(26, 62, "cytotoxic T cell", c=BLUE)
rect(12, 200, 330, 206, LOCHRE, OCHRE, 2, 26)
text(26, 396, "infected cell", c=OCHRE)

# receptor and peptide-MHC
path("M56 154V178M64 154V178", BLUE, 3)
path("M52 212V194Q52 188 60 188Q68 188 68 194V212", OCHRE, 3)
circle(60, 184, 4, RED, RED, 1)
text(26, 146, "TCR, CD8")
text(26, 228, "MHC I with")
text(26, 242, "peptide")

# granules moving to the contact
for x, y in ((150, 92), (196, 84), (178, 126)):
    circle(x, y, 12, "white", RED, 1.8)
    for dx, dy in ((-4, -3), (4, -2), (0, 5)):
        circle(x + dx, y + dy, 2, RED, RED, 0.5)
text(216, 88, "granules")
arrow(178, 141, 178, 162, RED)
# one granule open at the membrane, contents in the gap
for x, y in ((166, 178), (178, 182), (190, 178), (172, 188), (185, 189)):
    circle(x, y, 2, RED, RED, 0.5)
# pore in the target membrane
rect(168, 196, 20, 9, "white", "none", 0)
path("M168 192V212M188 192V212", RED, 4)
text(200, 192, "perforin pore", c=RED)
arrow(178, 212, 178, 242, RED)
text(178, 258, "granzyme B", "middle", RED, ' font-weight="bold"')
arrow(154, 264, 128, 288, RED)
arrow(202, 264, 222, 288, RED)
text(112, 302, "caspase 3", "middle")
text(226, 302, "mitochondrion", "middle")
arrow(210, 308, 188, 338, INK)
arrow(122, 308, 156, 338, INK)
text(172, 356, "apoptosis", "middle", INK, ' font-weight="bold" font-size="14"')

# Fas route
path("M300 156V180", BLUE, 3)
path("M292 178H308", BLUE, 3)
path("M300 186V218M292 186H308", GREEN, 3)
text(286, 148, "FasL", c=BLUE)
text(290, 222, "Fas", "end", GREEN)
arrow(300, 222, 300, 252, GREEN)
text(296, 268, "caspase 8", "middle", GREEN)
path("M306 276V350H222", GREEN, 1.8)
arrow(230, 350, 216, 350, GREEN)

# ---- right: additive damage
T_HALF, LIMIT = 57, 2.2
X0, Y0, SX, SY = 400, 400, 260 / 240, 80
title(368, 20, "Damage: hits against repair")
text(368, 42, "one hit = 1; damage halves every 57 min")


def hits(tau, n, end):
    pts, d = [(0, 0)], 0.0
    for k in range(n):
        t = k * tau
        pts.append((t, d))
        d += 1
        pts.append((t, d))
        nxt = (k + 1) * tau if k < n - 1 else end
        for j in range(1, 5):
            pts.append((t + (nxt - t) * j / 4, d * 0.5 ** ((nxt - t) * j / 4 / T_HALF)))
        if d >= LIMIT:
            pts = pts[:-4]
            break
        d = pts[-1][1]
    print(tau, "min: hits", k + 1, "peak", round(max(p[1] for p in pts), 3))
    return [(X0 + SX * t, Y0 - SY * v) for t, v in pts]


path(f"M{X0} 110V{Y0}H{X0 + 264}", INK, 1.2)
for v in (0, 1, 2, 3):
    text(X0 - 8, Y0 - SY * v + 4, f"{v}", "end", INK, ' font-size="11"')
    path(f"M{X0 - 4} {Y0 - SY * v}H{X0}", INK, 1)
for t in (0, 60, 120, 180, 240):
    path(f"M{round(X0 + SX * t)} {Y0}V{Y0 + 4}", INK, 1)
    text(round(X0 + SX * t), Y0 + 17, f"{t}", "middle", INK, ' font-size="11"')
text(X0 + 130, Y0 + 34, "time (min)", "middle")
yl = round(Y0 - SY * LIMIT)
path(f"M{X0} {yl}H{X0 + 262}", INK, 1.2, "none", ' stroke-dasharray="3 4"')
text(X0 + 262, yl - 7, "limit for death (invented)", "end")
fast, slow = hits(18, 9, 240), hits(60, 4, 240)
curve(fast, RED)
curve(slow, BLUE, 2, ' stroke-dasharray="7 3"')
x, y = (round(v) for v in fast[-1])
path(f"M{x - 5} {y - 5}L{x + 5} {y + 5}M{x - 5} {y + 5}L{x + 5} {y - 5}", RED, 2.5)
text(x - 26, y - 22, "every 18 min: dies at hit 3", c=RED)
text(X0 + 264, 382, "every 60 min: survives", "end", BLUE)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
