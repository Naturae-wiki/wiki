"""Transport of IgG across the placenta and the decline of maternal antibody after birth.

Used by content/immunology/immunological-memory/passive-immunisation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immunological-memory/passive-transfer.py
"""
from math import atan2, cos, exp, log, log10, sin
from pathlib import Path

W, H = 690, 366
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{b}>{s}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", first_bold=False):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle", c if first_bold and i == 0 else INK, first_bold and i == 0)


def curve(pts, c, w=2.2, dash=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", dash)


# Left: IgG crossing the outer cell layer of the placenta
def igg(x, y, c=BLUE, up=1):
    """A small Y: arms towards smaller y if up = 1."""
    path(f"M{x} {y}v{9 * up}M{x} {y}l-6 {-7 * up}M{x} {y}l6 {-7 * up}", c, 2.6)


text(165, 18, "How IgG crosses the placenta", "middle", INK, True)
o.append(f'<rect x="20" y="30" width="300" height="62" fill="{RED}" fill-opacity="0.13"/>')
o.append(f'<rect x="20" y="92" width="300" height="142" fill="{OCHRE}" fill-opacity="0.13" stroke="{INK}"/>')
o.append(f'<rect x="20" y="234" width="300" height="62" fill="{BLUE}" fill-opacity="0.13"/>')
text(28, 47, "mother's blood, pH 7.4", "start", RED, True)
text(28, 288, "towards the fetal blood, pH 7.4", "start", BLUE, True)
text(28, 110, "syncytiotrophoblast (one", "start")
text(28, 125, "fused cell layer)", "start")
igg(215, 72)
igg(250, 66)
arrow(232, 84, 232, 114)
o.append(f'<circle cx="232" cy="150" r="33" fill="white" stroke="{INK}" stroke-width="1.6"/>')
text(232, 137, "pH 6", "middle", INK, True)
igg(220, 154)
igg(245, 154)
# receptor cups on the vesicle wall, holding the stems
for x in (220, 245):
    path(f"M{x - 5} 163v7h10v-7", GREEN, 2.4)
text(188, 155, "FcRn holds", "end", GREEN)
text(188, 170, "the stem", "end", GREEN)
arrow(232, 186, 232, 226)
text(222, 212, "carried across", "end")
igg(222, 254)
igg(250, 250)
text(200, 262, "released", "end")
text(20, 322, "Cord IgG / mother's IgG:", "start", INK, True)
text(20, 340, "about 10 % at 17 to 22 weeks, 50 % at 28 to 32,")
text(20, 357, "120 to 130 % at term")

# Right: decline of the borrowed antibody after birth, half-life 35 days
X0, Y0, PW, PH, TMAX, HALF = 395, 300, 275, 235, 270, 35
text(X0 + PW // 2, 18, "Borrowed antibody after birth", "middle", INK, True)
text(X0 + PW // 2, 35, "half-life 35 days", "middle")


def px(t):
    return X0 + PW * t / TMAX


def py(r):  # r = level / protective level, 1/8 to 64, on a log scale
    return Y0 - PH * (log(r, 2) + 3) / 9


path(f"M{X0} {Y0 - PH}V{Y0}H{X0 + PW}")
for t in range(0, 271, 90):
    path(f"M{round(px(t))} {Y0}v5", INK, 1)
    text(px(t), Y0 + 19, t, "middle")
text(X0 + PW // 2, Y0 + 37, "days after birth", "middle")
for k in (0.25, 1, 4, 16, 64):
    path(f"M{X0 - 5} {round(py(k))}h5", INK, 1)
    text(X0 - 9, py(k) + 4, "1/4" if k < 1 else k, "end")
path(f"M{X0} {round(py(1))}H{X0 + PW}", INK, 1.4, "none", "6 4")
text(X0 + PW, py(1) - 7, "protective level", "end")
for r, c, d in ((32, BLUE, ""), (8, RED, "8 4")):
    t0 = HALF * log(r, 2)
    curve([(px(0), py(r)), (px(TMAX if r == 32 else HALF * (log(r, 2) + 3)), py(r * 0.5 ** ((TMAX if r == 32 else HALF * (log(r, 2) + 3)) / HALF)))], c, 2.6, d)
    path(f"M{round(px(t0))} {round(py(1))}V{Y0}", c, 1.2, "none", "2 3")
    o.append(f'<circle cx="{round(px(t0))}" cy="{round(py(1))}" r="4" fill="{c}"/>')
text(px(28), py(22), "32 times the level at birth: 175 days", "start", BLUE)
text(px(105) - 7, py(0.32), "8 times:", "end", RED)
text(px(105) - 7, py(0.32) + 15, "105 days", "end", RED)
o.append(f'<text transform="translate({X0 - 44} {Y0 - 20}) rotate(-90)">antibody / protective level</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
