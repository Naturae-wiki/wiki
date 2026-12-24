"""Peripheral tolerance: four ways to hold a self-reactive T cell, brake against accelerator, layers of safety.

Used by content/immunology/immune-tolerance/peripheral-tolerance.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-tolerance/peripheral-tolerance-mechanisms.py
"""
from math import atan2, cos, log, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
LRED, LBLUE, LOCHRE, LGREEN = "#f2dcd7", "#d3e0ea", "#eadfc8", "#dfe8d3"
W, H = 680, 434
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


def tcell(x, y, r=24, dash=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LBLUE}" stroke="{BLUE}" stroke-width="2"{dash}/>')
    text(x, y + 5, "T", "middle", BLUE, ' font-weight="bold"')


title(12, 18, "Four ways to hold a self-reactive T cell that has left the thymus")
for i, (n, a, b) in enumerate((("ignorance", "antigen hidden, scarce", "or weakly bound"),
                               ("anergy", "signal 1, no signal 2:", "cell stays but is silent"),
                               ("deletion", "death signal, for", "example through Fas"),
                               ("suppression", "a regulatory T cell", "restrains the others"))):
    x = 93 + 165 * i
    rect(x - 80, 28, 156, 172, "white", INK, 1, 6)
    text(x, 48, n, "middle", INK, ' font-weight="bold"')
    text(x, 172, a, "middle")
    text(x, 188, b, "middle")

tcell(52, 106)
path("M94 64V148", INK, 6)
for x, y in ((122, 86), (140, 110), (118, 132)):
    path(f"M{x} {y - 8}l8 14h-16Z", RED, 1.6, LRED)

tcell(216, 106)
circle(300, 106, 24, LOCHRE, OCHRE, 2)
text(300, 111, "DC", "middle", OCHRE, ' font-weight="bold"')
path("M240 98h14M276 98h-10", BLUE, 3)
circle(260, 98, 5, RED, RED)
path("M240 116h9", BLUE, 3)
path("M254 111l10 10M264 111l-10 10", RED, 2.5)
text(258, 74, "1", "middle", INK, ' font-weight="bold"')
text(258, 144, "2 absent", "middle", RED)

tcell(388, 106, 24, ' stroke-dasharray="5 5"')
path("M411 106h16M443 106h-8", RED, 3)
path("M427 98v16", RED, 3)
text(434, 88, "Fas", "middle", RED)
for x, y, r in ((372, 76, 5), (390, 71, 4), (366, 138, 4), (398, 140, 5)):
    circle(x, y, r, LBLUE, BLUE, 1.4)
circle(464, 106, 18, LRED, RED, 2)

circle(550, 106, 24, LGREEN, GREEN, 2)
text(550, 111, "Treg", "middle", GREEN, ' font-weight="bold" font-size="11"')
path("M576 100L608 80M576 112L608 132", GREEN, 2)
path("M604 74l8 12M612 126l-8 12", GREEN, 3)
tcell(634, 76, 18)
tcell(634, 136, 18)

# ---- bottom left: CD28 against CTLA-4
title(12, 226, "Brake against accelerator (model)")
X0, Y0, PW, PH, M = 56, 392, 250, 132, 0.5


def px(v):
    return round(X0 + PW * v / M)


def py(p):
    return round(Y0 - PH * p)


path(f"M{X0} {py(1)}V{Y0}H{X0 + PW}", INK, 1.5)
for v in (0, 0.5, 1):
    path(f"M{X0 - 4} {py(v)}H{X0}", INK, 1)
    text(X0 - 8, py(v) + 4, f"{v:g}", "end")
for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
    path(f"M{px(v)} {Y0}v4", INK, 1)
    text(px(v), Y0 + 18, f"{v:g}", "middle")
text(X0 + PW // 2, Y0 + 35, "CTLA-4 per CD28 on the cell", "middle")
text(12, 246, "share of CD80 and CD86 left to CD28")
for r, c, dash in ((20, RED, ""), (1, BLUE, ' stroke-dasharray="6 4"')):
    path("M" + "L".join(f"{px(k / 40)} {py(1 / (1 + r * k / 40))}" for k in range(21)), c, 2.2, "none", dash)
circle(px(0.05), py(0.5), 4, RED, RED)
text(px(0.22), py(0.88), "equal affinity", "start", BLUE, ' font-size="11"')
text(px(0.14), py(0.44), "CTLA-4 binds 20 times", "start", RED, ' font-size="11"')
text(px(0.14), py(0.34), "more tightly", "start", RED, ' font-size="11"')

path("M330 212V424", INK, 0.8, "none", ' stroke-dasharray="4 4"')

# ---- bottom right: layers
title(346, 226, "Cells still active, of 100 that escaped")
q, common = 0.1, 0.01
rows = [("no layer", 1), ("1 layer", q), ("2 layers", q ** 2), ("3 layers", q ** 3),
        ("3 layers with a", common + (1 - common) * q ** 3)]
X1, SC = 452, 50


def lx(v):
    return round(X1 + SC * (log(v) / log(10) + 1.3))


for i, (n, s) in enumerate(rows):
    y = 242 + 30 * i
    c, f = (RED, LRED) if i == 4 else (BLUE, LBLUE)
    text(X1 - 8, y + 13 if i < 4 else y + 7, n, "end")
    rect(X1, y, lx(100 * s) - X1, 18, f, c, 1.5)
    text(lx(100 * s) + 8, y + 13, f"{round(100 * s, 1):g}", "start", c)
text(X1 - 8, 242 + 120 + 22, "common cause", "end")
path(f"M{X1} 238V396", INK, 1.5)
text(346, 412, "logarithmic scale; each layer lets 1 in 10 through,", "start", INK, ' font-size="11"')
text(346, 426, "a common cause disables all of them in 1 % of cases", "start", INK, ' font-size="11"')

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
