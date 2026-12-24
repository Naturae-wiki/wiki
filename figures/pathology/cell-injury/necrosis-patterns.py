"""Six small schematic fields of tissue: normal, and five patterns of necrosis.

The drawings show what is kept and what is lost; they are not to scale.
Used by content/pathology/cell-injury/patterns-of-necrosis.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/cell-injury/necrosis-patterns.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 690, 432
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="middle", c=INK):
    text(x, y, s, anchor, c, ' font-weight="bold" font-size="13"')


def path(d, c=INK, w=1.5, fill="none", extra=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8, extra=""):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w, "none", extra)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white"):
    """Rounded box with centred lines of text."""
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle")


PALE = "#f3ead9"
PW, PH = 210, 118


def panel(i, name, lines, fill="white"):
    """Frame number i (0 to 5) with its name above and two lines of text below; returns its corner."""
    x, y = 12 + 228 * (i % 3), 28 + 206 * (i // 3)
    title(x + PW // 2, y - 9, name)
    for k, s in enumerate(lines):
        text(x + PW // 2, y + PH + 17 + 15 * k, s, "middle")
    o.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" fill="{fill}" stroke="{INK}"/>')
    return x, y


def grid(x, y, nuclei, dash=""):
    """Three rows of five cells drawn as one path; nuclei as dots."""
    d = "".join(f"M{x + 42 * i} {y}v{PH}" for i in range(1, 5)) + "".join(f"M{x} {y + 39 * j}h{PW}" for j in (1, 2))
    path(d, INK, 1.2, "none", dash)
    if nuclei:
        path("".join(f"M{x + 21 + 42 * i} {y + 20 + 39 * j}h0" for i in range(5) for j in range(3)), BLUE, 14, "none",
             ' stroke-linecap="round"')


def dots(pts, c, w):
    path("".join(f"M{a} {b}h0" for a, b in pts), c, w, "none", ' stroke-linecap="round"')


def scatter(x, y, n, w=PW, h=PH, m=8):
    """n reproducible, spread-out points in a w by h field."""
    return [(x + m + int((0.618 * k % 1) * (w - 2 * m)), y + m + int((k + 0.5) / n * (h - 2 * m))) for k in range(n)]


x, y = panel(0, "Normal tissue", ["cells with outlines", "and nuclei"])
grid(x, y, True)
x, y = panel(1, "Coagulative", ["outlines kept, nuclei gone:", "infarct of heart or kidney"], "#ecdcd8")
grid(x, y, False)
x, y = panel(2, "Liquefactive", ["no structure left, a fluid:", "abscess, brain infarct"])
path(f"M{x} {y + 30}q30 -22 60 -6t70 -8t80 10v92h-210z", OCHRE, 1.5, PALE)
dots(scatter(x, y + 34, 26, PW, 84), BLUE, 6)
x, y = panel(3, "Caseous", ["crumbly debris with a rim", "of macrophages: tuberculosis"])
path(f"M{x + 105} {y + 14}q74 2 74 44t-74 46t-74 -46t74 -44z", OCHRE, 1.5, PALE)
dots(scatter(x + 40, y + 24, 34, 130, 70, 6), INK, 2)
rim = [(x + 105 + round(88 * cos(k * 6.283 / 22)), y + 59 + round(51 * sin(k * 6.283 / 22))) for k in range(22)]
dots(rim, BLUE, 8)
x, y = panel(4, "Fat", ["shadows of fat cells and", "calcium soaps: pancreatitis"])
for i in range(4):
    for j in range(2):
        a, b = x + 28 + 51 * i, y + 26 + 66 * j
        dead = i < 2
        o.append(f'<circle cx="{a}" cy="{b}" r="22" fill="{PALE if dead else "white"}" stroke="{INK}"'
                 + (' stroke-dasharray="4 3"' if dead else "") + "/>")
        if dead:
            path(f"M{a - 12} {b - 6}h8m6 -4h7m-16 12h9m5 2h7m-18 7h8", OCHRE, 4)
        else:
            dots([(a + 18, b + 8)], BLUE, 7)
text(x + 52, y + 63, "dead", "middle")
text(x + 156, y + 63, "living", "middle")
x, y = panel(5, "Fibrinoid", ["bright material in the wall", "of a small artery: vasculitis"])
cx, cy = x + 105, y + 59
o.append(f'<circle cx="{cx}" cy="{cy}" r="42" fill="white" stroke="{INK}" stroke-width="22"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="42" fill="white" stroke="#f3ead9" stroke-width="19"/>')
path(f"M{cx} {cy - 42}A42 42 0 0 1 {cx + 30} {cy + 30}", RED, 19)
text(cx, cy + 4, "lumen", "middle")
dots([(cx + 62 + 8 * (k % 3), cy - 34 + 13 * k) for k in range(6)], BLUE, 6)
text(345, 424, "Blue dots: nuclei (in the fluid, the caseous rim and beside the artery, those of inflammatory cells).", "middle")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
