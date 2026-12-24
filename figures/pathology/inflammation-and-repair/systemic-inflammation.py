"""How cytokines act on brain, liver and marrow, and the rise and fall of CRP.

Used by content/pathology/inflammation-and-repair/systemic-effects-of-inflammation.md.

Writes a small hand-built SVG next to this script.
Run: python figures/pathology/inflammation-and-repair/systemic-inflammation.py
"""
from math import atan2, cos, sin
from pathlib import Path

W, H = 690, 560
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


HALF, V = 19.0, 0.050          # plasma half-life in h, plasma volume in L/kg
K = 0.693147 / HALF            # fraction removed per hour
S0, S1 = 1.5, 103.4            # synthesis in micrograms per kg per hour: health, highest measured


def level(t, on=8, off=72):
    """CRP in mg/L; high synthesis between hours `on` and `off`."""
    base, top = (s / K / V / 1000 for s in (S0, S1))
    if t <= on:
        return base
    if t <= off:
        return top + (base - top) * 2.718282 ** (-K * (t - on))
    return base + (level(off, on, off) - base) * 2.718282 ** (-K * (t - off))


title(12, 20, "From a local inflammation to three distant organs")
box(12, 116, 128, 62, ["inflamed tissue:", "macrophages and", "other cells"], RED, PALE)
path("M140 147H178", RED, 2)
text(159, 134, "blood", "middle", RED, ' font-size="11"')
title(218, 140, "TNF", "middle", RED)
title(218, 157, "IL-1", "middle", RED)
title(218, 174, "IL-6", "middle", RED)
o.append(f'<ellipse cx="218" cy="152" rx="38" ry="38" fill="none" stroke="{RED}" stroke-width="1.6"/>')
rows = [(34, BLUE, ["BRAIN: endothelium", "makes PGE2, which acts", "on the hypothalamus"],
         ["set point rises: FEVER", "vessels of the skin narrow,", "muscles shiver"]),
        (118, OCHRE, ["LIVER: hepatocytes", "change what they", "secrete (mainly IL-6)"],
         ["ACUTE-PHASE RESPONSE", "up: CRP, fibrinogen, hepcidin", "down: albumin, transferrin"]),
        (202, GREEN, ["BONE MARROW:", "G-CSF frees and", "multiplies neutrophils"],
         ["LEUKOCYTOSIS", "immature forms appear in", "blood: the left shift"])]
for y, c, a, b in rows:
    arrow(255 if y != 118 else 257, {34: 138, 118: 152, 202: 166}[y], 294, y + 33, c)
    box(296, y, 160, 66, a, c)
    arrow(456, y + 33, 474, y + 33, c)
    box(476, y, 204, 66, b, c, PALE)
path("M12 288H678", INK, 1)
title(12, 312, "C-reactive protein in plasma, computed from its synthesis and removal")
X0, Y0 = 60, 512


def px(t):
    return round(X0 + t * 3.4)


def py(c):
    return round(Y0 - c * 2.8)


o.append(f'<rect x="{px(8)}" y="{py(62)}" width="{px(72) - px(8)}" height="{Y0 - py(62)}" fill="{PALE}"/>')
path(f"M{X0} {py(64)}V{Y0}H{px(180)}")
for t in range(0, 169, 24):
    path(f"M{px(t)} {Y0}v5")
    text(px(t), Y0 + 19, t, "middle")
for c in (0, 20, 40, 60):
    path(f"M{X0} {py(c)}h-5")
    text(X0 - 9, py(c) + 4, c, "end")
text(px(84), Y0 + 38, "hours after the stimulus", "middle")
text(X0 + 5, py(64) + 2, "mg/L")
path("M" + "L".join(f"{px(t)} {py(level(t))}" for t in range(0, 181, 4)), OCHRE, 2.6)
text(px(32), py(14), "liver makes", "start", OCHRE)
text(px(32), py(14) + 15, "about 70 times", "start", OCHRE)
text(px(32), py(14) + 30, "more", "start", OCHRE)
peak = level(72)
text(px(74), py(peak) - 2, f"{peak:.0f} mg/L when the signal stops")
half = level(91)
o.append(f'<circle cx="{px(91)}" cy="{py(half)}" r="4" fill="{OCHRE}"/>')
text(px(93) + 4, py(half) - 2, f"19 h later: {half:.0f} mg/L, about half")
text(px(116), py(18), "the fall depends on removal,")
text(px(116), py(18) + 15, "not on a new signal")

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
