"""Hypothalamus: three outputs (left); vasopressin and thirst against plasma osmolality (right).

Left panel schematic. Right panel: straight lines with thresholds 280 mOsm/kg (vasopressin)
and 285 to 290 mOsm/kg (thirst); the vertical scale is relative and the slopes are illustrative.
Used by content/neuroscience/nervous-system-organisation/hypothalamus.md
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, BOLD = ' text-anchor="middle"', ' font-weight="bold"'
W, H = 680, 380
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>', '<defs>']
for k, c in (("r", RED), ("b", BLUE), ("g", GREEN)):
    o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="8" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
o.append('</defs>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}"{a}>{s}</text>')


def path(d, c, w=2, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{a}/>')


def dot(x, y, r, c):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')


# ---------- left ----------
text(14, 22, "Three ways out", BOLD)
path("M70 62Q70 44 90 44H290Q310 44 310 62V96Q310 122 270 128L228 150V210H172V150L120 128Q70 122 70 96Z", INK, 1.5, f="#f6efe3")
text(190, 64, "Hypothalamus", MID + BOLD)
# pituitary lobes
path("M172 210Q92 214 92 262Q92 306 142 306Q190 306 190 262V210Z", INK, 1.5, f="#f3e3df")
path("M194 210H228Q290 214 290 262Q290 306 242 306Q194 306 194 262Z", INK, 1.5, f="#e2ebf1")
# 1 portal route
dot(122, 92, 6, RED)
path("M122 92Q150 128 178 152", RED, 2)
path("M180 156V200Q178 232 152 250", RED, 6, ' stroke-opacity="0.45"')
path("M180 156V200Q178 232 154 249", RED, 2, ' stroke-dasharray="4 3" marker-end="url(#r)"')
text(98, 96, "1", MID + BOLD)
text(136, 274, "anterior", MID)
text(136, 290, "lobe", MID)
text(14, 172, "releasing hormones")
text(14, 188, "in portal blood")
# 2 axons to posterior lobe
dot(228, 92, 9, BLUE)
path("M228 92Q212 130 210 160V216Q214 236 234 248", BLUE, 2.5, ' marker-end="url(#b)"')
text(206, 96, "2", MID + BOLD)
text(246, 274, "posterior", MID)
text(246, 290, "lobe", MID)
path("M262 306V326", BLUE, 2, ' marker-end="url(#b)"')
text(262, 344, "vasopressin, oxytocin", MID)
path("M120 306V326", RED, 2, ' marker-end="url(#r)"')
text(120, 344, "ACTH, TSH, …", MID)
text(190, 366, "into the general circulation", MID)
# 3 axons
dot(284, 92, 6, GREEN)
path("M284 92Q336 100 338 150V180", GREEN, 2, ' stroke-dasharray="7 3" marker-end="url(#g)"')
text(266, 96, "3", MID + BOLD)
for i, s in enumerate(["to brainstem,", "cord, cortex"]):
    text(338, 198 + 15 * i, s, MID)

# ---------- right ----------
X = lambda v: round(430 + (v - 275) * 225 / 25)
Y = lambda r: round(310 - 220 * r)
text(420, 22, "Two lines of defence for water", BOLD)
text(420, 39, "relative response (illustrative slopes)")
o.append(f'<rect x="{X(285)}" y="{Y(1)}" width="{X(290) - X(285)}" height="{Y(0) - Y(1)}" fill="{OCHRE}" fill-opacity="0.18"/>')
path(f"M430 70V310H{X(300) + 8}", INK, 1.5)
for v in range(275, 301, 5):
    path(f"M{X(v)} 310v5", INK, 1.5)
    text(X(v), 329, v, MID)
text(543, 350, "plasma osmolality (mOsm/kg)", MID)
f = lambda v, t, s: max(0, (v - t) * s)
path(f"M{X(275)} {Y(0)}L{X(280)} {Y(0)}L{X(299)} {Y(f(299, 280, .05))}", BLUE, 2.5)
path(f"M{X(287.5)} {Y(0)}L{X(299)} {Y(f(299, 287.5, .05))}", OCHRE, 2.5, ' stroke-dasharray="7 4"')
text(478, 176, "vasopressin", MID)
text(478, 192, "from 280", MID)
text(630, 284, "thirst", MID)
text(630, 300, "from 285–290", MID)
o.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
