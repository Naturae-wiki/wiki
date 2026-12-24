"""Healing by first and second intention, the phases and the strength of the scar.

Used by content/pathology/inflammation-and-repair/cutaneous-wound-healing.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/wound-healing.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 590
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
PALE = "#f3ead9"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, extra=""):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    o.append(f'<text x="{x}" y="{y}"{a}{f}{extra}>{s}</text>')


def title(x, y, s, anchor="start", c=INK):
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


from math import exp, log10

SKIN = "#ecd9c6"


def wound(x, y, half, stage):
    """Section through skin at centre x, surface y; half = half-width of the gap; stage 0, 1, 2."""
    w, d = 84, 62
    path(f"M{x - w} {y}H{x + w}V{y + d}H{x - w}Z", "none", 0, SKIN)
    if stage < 2:
        fill = "#c98a7d" if stage == 0 else "#e7b3a4"
        path(f"M{x - half} {y}L{x - max(2, half - 8)} {y + d - 8}H{x + max(2, half - 8)}L{x + half} {y}Z", RED, 1.2, fill)
    if stage == 1:
        for i in range(-1, 2):
            if half > 10 or i == 0:
                xx = x + i * half // 2
                path(f"M{xx} {y + d - 10}q-4 -12 0 -22q4 -8 0 -14", RED, 1.6)
    if stage == 2:
        path(f"M{x - half} {y}L{x - max(2, half - 5)} {y + d - 8}H{x + max(2, half - 5)}L{x + half} {y}Z", OCHRE, 1.2, "white")
        for k in range(10, d - 10, 9):
            path(f"M{x - max(3, half - 4)} {y + k}h{2 * max(3, half - 4)}", OCHRE, 1.3)
    # epidermis: blue band, open over the gap at first, creeping inwards, closed at the end
    gap = {0: half, 1: 0 if half < 10 else half - 11, 2: 0}[stage]
    path(f"M{x - w} {y - 2}H{x - gap}M{x + gap} {y - 2}H{x + w}", BLUE, 5)
    if stage == 0:
        path(f"M{x - half} {y - 5}q{half} -9 {2 * half} 0Z", INK, 1, "#6b4a3f")


for x, s in ((222, "first day"), (400, "end of first week"), (578, "after months")):
    text(x, 18, s, "middle")
title(12, 50, "First intention")
text(12, 67, "edges brought")
text(12, 82, "together")
title(12, 152, "Second intention")
text(12, 169, "gap left open,")
text(12, 184, "fills from below")
for i, x in enumerate((222, 400, 578)):
    wound(x, 36, (5, 4, 3)[i], i)
    wound(x, 138, (46, 34, 16)[i], i)
arrow(340, 118, 360, 118, INK)
arrow(460, 118, 440, 118, INK)
text(400, 122, "contraction", "middle", INK, ' font-size="11"')
path("M20 222h22", BLUE, 5)
text(48, 226, "epidermis")
o.append(f'<rect x="132" y="214" width="22" height="13" fill="#c98a7d" stroke="{RED}"/>')
text(160, 226, "clot")
o.append(f'<rect x="206" y="214" width="22" height="13" fill="#e7b3a4" stroke="{RED}"/>')
text(234, 226, "granulation tissue with new vessels")
o.append(f'<rect x="490" y="214" width="22" height="13" fill="white" stroke="{OCHRE}"/>')
path("M490 218h22M490 223h22", OCHRE, 1.2)
text(518, 226, "collagen scar")
path("M12 242H678", INK, 1)
title(12, 264, "The phases overlap (time on a logarithmic scale)")
X0, X1 = 130, 660


def tx(day):
    return round(X0 + (log10(day) + 2) / (log10(365) + 2) * (X1 - X0))


for i, (name, a, b, c) in enumerate((("haemostasis", 0.01, 0.2, INK), ("inflammation", 0.04, 7, RED),
                                     ("proliferation", 3, 28, GREEN), ("remodelling", 14, 365, OCHRE))):
    y = 278 + 24 * i
    text(120, y + 13, name, "end", c)
    o.append(f'<rect x="{tx(a)}" y="{y}" width="{tx(b) - tx(a)}" height="16" rx="3" fill="{c}" fill-opacity="0.35" stroke="{c}"/>')
Y0 = 548


def strength(day):
    return 80 * (1 - exp(-day / 7 / 10.4))


def py(s):
    return round(Y0 - s * 1.4)


path(f"M{X0} {py(104)}V{Y0}H{X1 + 8}")
text(X0 + 8, py(104) + 4, "strength, % of uninjured skin")
for s in (0, 20, 40, 60, 80, 100):
    path(f"M{X0} {py(s)}h-5")
    text(X0 - 9, py(s) + 4, s, "end")
path(f"M{X0} {py(80)}H{X1}", INK, 1, "none", ' stroke-dasharray="4 4"')
text(X0 + 8, py(80) + 16, "the scar does not pass about 80 %")
for d, s in ((0.01, "15 min"), (0.0417, "1 h"), (1, "1 day"), (7, "1 week"), (21, "3 weeks"), (90, "3 months"), (365, "1 year")):
    path(f"M{tx(d)} {Y0}v5")
    text(tx(d), Y0 + 19, s, "middle", INK, ' font-size="11"')
path("M" + "L".join(f"{tx(d)} {py(strength(d))}" for d in (0.01, .5, 1, 2, 4, 7, 11, 16, 21, 30, 42, 60, 90, 130, 180, 250, 365)), GREEN, 2.6)
for d in (21, 365):
    o.append(f'<circle cx="{tx(d)}" cy="{py(strength(d))}" r="5" fill="{GREEN}"/>')
text(tx(21) - 10, py(20) - 4, "20 %", "end", GREEN)
text(tx(365) - 4, py(80) - 10, "80 %", "end", GREEN)
text(X0 + 8, Y0 + 36, "dots: reported values; curve: the model in the worked example")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
