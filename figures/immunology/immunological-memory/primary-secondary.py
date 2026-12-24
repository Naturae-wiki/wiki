"""Antibody after a first and a second exposure (schematic), and measured recall to hepatitis B vaccine.

Used by content/immunology/immunological-memory/primary-and-secondary-immune-responses.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immunological-memory/primary-secondary.py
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


# Left and middle: schematic courses after a first and a second exposure, logarithmic scale
LO, HI, Y0, PH = 0, 4, 300, 220   # decades shown
PW, DAYS = 160, 42


def rise(t, lag, peak, top, fall, base):
    """log10 of the level: straight rise from base between lag and peak, then half-life `fall` days."""
    if t <= lag:
        return base
    if t <= peak:
        return base + (top - base) * sin(1.5708 * (t - lag) / (peak - lag))
    return top - (t - peak) * log10(2) / fall


def panel(x0, title, series):
    text(x0 + PW // 2, 20, title, "middle", INK, True)
    path(f"M{x0} {Y0 - PH - 10}V{Y0}H{x0 + PW}")
    for d in range(0, 43, 14):
        path(f"M{round(x0 + PW * d / DAYS)} {Y0}v5", INK, 1)
        text(x0 + PW * d / DAYS, Y0 + 19, d, "middle")
    text(x0 + PW // 2, Y0 + 37, "days after exposure", "middle")
    for c, dash, args in series:
        pts = [(x0 + PW * t / DAYS, Y0 - PH * (rise(t, *args) - LO) / (HI - LO)) for t in range(DAYS + 1)]
        curve([(x, max(y, Y0 - PH)) for x, y in pts], c, 2.6, dash)


panel(40, "First exposure", [(OCHRE, "6 4", (5, 13, 1.7, 6, 0.0)), (BLUE, "", (7, 26, 2.2, 60, 0.0))])
panel(235, "Second exposure", [(OCHRE, "6 4", (5, 13, 1.7, 6, 0.0)), (BLUE, "", (3, 14, 3.8, 60, 1.0))])
for k in range(5):
    path(f"M35 {Y0 - PH * k // 4}h5", INK, 1)
    text(31, Y0 - PH * k // 4 + 4, 10 ** k if k < 4 else "10⁴", "end")
o.append('<text transform="translate(14 60)" font-size="11">antibody (arbitrary units, log scale)</text>')
text(150, 160, "IgG", "start", BLUE, True)
text(78, 195, "IgM", "start", OCHRE, True)
text(330, 80, "IgG", "start", BLUE, True)
text(290, 195, "IgM", "start", OCHRE, True)

# Right: measured, hepatitis B antibody before and one month after one more vaccine dose
X0, PW2 = 470, 205
text(570, 20, "Measured: hepatitis B", "middle", INK, True)
text(570, 37, "one new dose at age 12 to 13", "middle")
DATA = [("under 6.2", 3.1, 476.1), ("6.2 to 10", 7.7, 1739.8), ("10 or more", 70.9, 10792.2)]
SC = 220 / 4.3


def yy(v):
    return Y0 - SC * log10(v)


path(f"M{X0} {Y0 - 226}V{Y0}H{X0 + PW2}")
for k in range(5):
    path(f"M{X0 - 5} {round(yy(10 ** k))}h5", INK, 1)
    text(X0 - 9, yy(10 ** k) + 4, 10 ** k if k < 4 else "10⁴", "end")
path(f"M{X0} {round(yy(10))}H{X0 + PW2}", INK, 1, "none", "2 3")
for i, (name, a, b) in enumerate(DATA):
    x = X0 + 12 + 66 * i
    for dx, v, c, op in ((0, a, OCHRE, 0.55), (26, b, BLUE, 0.55)):
        o.append(f'<rect x="{x + dx}" y="{round(yy(v))}" width="24" height="{Y0 - round(yy(v))}" fill="{c}" fill-opacity="{op}" stroke="{INK}"/>')
    text(x + 25, yy(b) - 6, f"× {b / a:.0f}", "middle", INK, True)
    text(x + 25, Y0 + 19, name, "middle")
text(X0 + 100, Y0 + 37, "mIU/mL before the dose", "middle")
o.append(f'<rect x="{X0 - 10}" y="{Y0 + 48}" width="12" height="12" fill="{OCHRE}" fill-opacity="0.55" stroke="{INK}"/>')
text(X0 + 7, Y0 + 58, "before")
o.append(f'<rect x="{X0 + 70}" y="{Y0 + 48}" width="12" height="12" fill="{BLUE}" fill-opacity="0.55" stroke="{INK}"/>')
text(X0 + 87, Y0 + 58, "one month after")
text(215, Y0 + 58, "schematic, not measured", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
