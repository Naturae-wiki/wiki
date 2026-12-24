"""Left: share of midazolam left after gut wall and liver (means of Gorski 1998). Right: computed curves, one compartment, k = 0.4/h, ka = 2/h, F = 0.31."""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID = 'text-anchor="middle"'
BOLD = ' font-weight="bold"'


def start(w, h):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    for k, c in (("i", INK), ("r", RED), ("b", BLUE)):
        s.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    return s


def text(x, y, s, a="", c=INK):
    o.append(f'<text x="{x}" y="{y}" fill="{c}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, f="none", a=""):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def circle(x, y, r, c=INK, f="none", a=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="1.5" {a}/>')


def rect(x, y, w, h, c=INK, f="none", a=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{c}" {a}/>')


def save():
    o.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")


from math import exp

o = start(680, 350)
text(170, 22, "Share of the swallowed drug that is left", MID + BOLD)
text(515, 22, "Same amount into a vein or swallowed", MID + BOLD)
# bars: 2 px per percent, baseline 270
BASE = 270
path(f"M40 {BASE}H320", INK, 1.5)
for i, (lab, alone, inh) in enumerate((("enters gut wall", 100, 100), ("after gut wall", 42, 83), ("after liver", 31, 75))):
    x = 48 + 94 * i
    for dx, v, c, f in ((0, alone, BLUE, "#c5d3de"), (38, inh, OCHRE, "url(#h)")):
        rect(x + dx, BASE - 2 * v, 34, 2 * v, c, f)
        text(x + dx + 17, BASE - 2 * v - 6, str(v), MID + BOLD, c)
    text(x + 36, BASE + 18, lab, MID)
o.append(f'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="{OCHRE}"/></pattern></defs>')
rect(48, 306, 16, 12, BLUE, "#c5d3de")
text(72, 317, "midazolam alone, %")
rect(48, 328, 16, 12, OCHRE, "url(#h)")
text(72, 339, "with an inhibitor of CYP3A, %")
# curves
X0, Y0, SX, SY = 390, 270, 27, 2
K, KA, F = 0.4, 2.0, 0.31
path(f"M{X0} 50V{Y0}H{X0 + 280}", INK, 1.5)
iv = [(t / 4, 100 * exp(-K * t / 4)) for t in range(41)]
po = [(t / 4, 100 * F * KA / (KA - K) * (exp(-K * t / 4) - exp(-KA * t / 4))) for t in range(41)]


def pts(c):
    return "L".join(f"{round(X0 + SX * t)} {round(Y0 - SY * v)}" for t, v in c)


path(f"M{pts(iv)}L{X0 + 270} {Y0}L{X0} {Y0}z", "none", 0, "#c5d3de", 'opacity="0.5"')
path(f"M{pts(po)}L{X0 + 270} {Y0}z", "none", 0, "#d9b3ab")
path("M" + pts(iv), BLUE, 2.2)
path("M" + pts(po), RED, 2.2, "none", 'stroke-dasharray="6 3"')
for t in (0, 2, 4, 6, 8, 10):
    path(f"M{X0 + SX * t} {Y0}v5", INK, 1)
    text(X0 + SX * t, Y0 + 18, str(t), MID)
for v in (50, 100):
    path(f"M{X0} {Y0 - SY * v}h-5", INK, 1)
    text(X0 - 9, Y0 - SY * v + 4, str(v), 'text-anchor="end"')
text(X0 + 135, Y0 + 36, "time, h", MID)
text(X0 + 8, 48, "concentration, % of the starting value")
text(470, 130, "into a vein: area 250", BOLD, BLUE)
text(520, 208, "swallowed: area 78", BOLD, RED)
text(X0, 325, "Ratio of areas: F = 77.5 / 250 = 0.31")
print(100 / K, 100 * F / K)
save()
