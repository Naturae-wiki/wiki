"""The seven routes of the Baltimore classification, from the genome in the particle to messenger RNA.

DNA strands are straight lines, RNA strands wavy lines; plus strands point right, minus strands point left.

Used by content/microbiology/viruses/baltimore-classification.md.

Writes a small hand-built SVG next to this script.
Run: python figures/microbiology/viruses/baltimore-routes.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 474
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start"):
    text(x, y, s, anchor, INK, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    """Straight arrow with a filled head drawn as its own path."""
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def strand(x, y, kind, sign, n=5):
    """One strand 80 units long; the arrowhead marks its 3' end."""
    c = BLUE if kind == "D" else RED
    if kind == "D":
        path(f"M{x} {y}h{16 * n}", c, 2.5)
    else:
        path(f"M{x} {y}" + "q4 -6 8 0t8 0" * n, c, 2)
    e, s = (x + 16 * n, 1) if sign == "+" else (x, -1)
    path(f"M{e + 7 * s} {y}l{-8 * s} -4v8Z", c, 1, c)
    text(x - 14 if sign == "+" else x + 16 * n + 8, y + 4, "+" if sign == "+" else "−", "middle" if sign == "+" else "start", c,
         ' font-weight="bold"')


title(20, 22, "Genome in the particle")
title(262, 22, "Made in the cell first")
title(660, 22, "Messenger RNA", "end")
P, R, T = "DNA to RNA", "RNA to RNA", "RNA to DNA"
rows = (("I", "double-stranded DNA", "herpesviruses", "D+-", None, None, P),
        ("II", "single-stranded DNA", "parvoviruses", "D-", "D+-", "DNA to DNA", P),
        ("III", "double-stranded RNA", "rotaviruses", "R+-", None, None, R),
        ("IV", "single-stranded RNA, plus", "hepatitis C virus (the genome itself can serve as messenger)", "R+", "R-", R, R),
        ("V", "single-stranded RNA, minus", "influenza viruses", "R-", None, None, R),
        ("VI", "RNA, plus, copied into DNA", "HIV", "R+", "D+-", T, P),
        ("VII", "DNA with a gap", "hepatitis B virus", "gap", "D+-", "gap repaired", P))
for i, (num, name, ex, gen, mid, e1, e2) in enumerate(rows):
    y = 62 + 62 * i
    if i:
        path(f"M20 {y - 32}H660", INK, 0.5)
    text(20, y + 5, num, extra=' font-weight="bold" font-size="15"')
    text(20, y + 24, f"{name}: {ex}", extra=' font-size="11"')

    def draw(x, code):
        if code == "gap":
            strand(x, y + 7, "D", "-")
            strand(x, y - 5, "D", "+", 3)
        else:
            for k, q in enumerate(code[1:]):
                strand(x, y + (12 * k - 5 if len(code) == 3 else 0), code[0], q)

    draw(80, gen)
    if mid:
        arrow(192, y, 282, y)
        text(235, y - 7, e1, "middle", extra=' font-size="11"')
        draw(306, mid)
        arrow(414, y, 534, y)
    else:
        arrow(192, y, 534, y)
    text(474, y - 7, e2, "middle", extra=' font-size="11"')
    strand(560, y, "R", "+")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
