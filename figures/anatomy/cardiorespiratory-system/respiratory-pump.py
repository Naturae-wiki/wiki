"""The chest wall as a pump: diaphragm, rib movement and the lever of the external intercostals.

Left: front section, diaphragm at the end of a quiet breath out (solid) and in (dashed).
Right top: ribs from the side before and after being raised. Right bottom: two ribs hinged
on the spine; a fibre pulls the lower rib on a longer lever than the upper one.
Movements are drawn larger than in quiet breathing.
Used by content/anatomy/cardiorespiratory-system/respiratory-muscles-and-thoracic-wall.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 450
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
     f'<path d="M0 0 L8 4 L0 8 Z" fill="{INK}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
AR = ' marker-end="url(#a)"'
B = ' font-weight="bold"'


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, fill="none", e=""):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


# ---- left: front section
t(10, 18, "Front section", w=B)
p("M162 56 Q92 78 74 160 Q58 250 62 340 L78 340 Q76 316 80 290 Q88 196 134 190 Q168 192 186 232 Q196 238 206 236 Q222 204 256 204 Q296 212 304 296 Q308 318 306 340 L322 340 Q326 250 310 160 Q292 78 222 56 Q206 70 192 70 Q178 70 162 56 Z", "none", 0, "#eef3f6")
# ribs in cross-section along both walls
for i, (y, xl, xr) in enumerate([(84, 112, 272), (118, 88, 296), (152, 75, 309), (186, 68, 316), (220, 64, 320),
                                 (254, 61, 323), (288, 60, 324), (322, 60, 324)]):
    for x, s in ((xl, 1), (xr, -1)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="10" fill="#e9dcc3" stroke="{INK}" transform="rotate({s*12} {x} {y})"/>')
# heart
p("M176 128 Q206 112 224 134 Q252 172 244 206 Q216 222 190 222 Q166 172 176 128 Z", RED, 1.2, "#f1dfda")
t(208, 176, "heart", "middle", RED)
t(122, 146, "right", "middle", BLUE)
t(122, 160, "lung", "middle", BLUE)
t(276, 146, "left", "middle", BLUE)
t(276, 160, "lung", "middle", BLUE)
# diaphragm, two positions
p("M70 338 Q74 316 78 290 Q88 196 134 190 Q168 192 186 230 Q196 238 208 234 Q224 204 256 204 Q296 212 304 296 Q310 320 314 338", RED, 3)
p("M70 338 Q78 326 86 306 Q98 232 138 226 Q170 228 188 254 Q198 260 210 256 Q226 238 254 238 Q286 244 296 308 Q304 326 314 338", RED, 2, e=' stroke-dasharray="6 4"')
p("M136 196 V218", e=AR)
p("M256 210 V230", e=AR)
t(136, 262, "liver", "middle", "#7d746c")
t(252, 270, "stomach", "middle", "#7d746c")
p("M44 250 V330", INK, 1.2, e=' marker-start="url(#a)"' + AR)
t(10, 364, "Arrow at the left: zone where the diaphragm")
t(10, 379, "lies against the ribs; it shortens on breathing in.")
p("M12 397 H40", RED, 3)
t(46, 401, "diaphragm, end of a breath out")
p("M12 415 H40", RED, 2, e=' stroke-dasharray="6 4"')
t(46, 419, "end of a breath in")
t(10, 440, "Movements are exaggerated.")

# ---- right top: ribs from the side, front of the body on the left
t(400, 18, "Side view: ribs swing up", w=B)
p("M620 34 V206", "#b8aea2", 9)
t(636, 60, "spine")
R = 150
for k, y0 in enumerate((52, 82, 112, 142)):
    r = R - 10 + 5 * k
    for ang, c, w, e in ((30, INK, 3, ""), (17, OCHRE, 2.5, ' stroke-dasharray="6 4"')):
        x1, y1 = 616 - r * cos(radians(ang)), y0 + r * sin(radians(ang))
        p(f"M616 {y0} L{x1:.0f} {y1:.0f}", c, w, e=e)
f = lambda ang, r, y0: (616 - r * cos(radians(ang)), y0 + r * sin(radians(ang)))
for ang, c, e in ((30, INK, ""), (17, OCHRE, ' stroke-dasharray="6 4"')):
    (xa, ya), (xb, yb) = f(ang, 140, 52), f(ang, 155, 142)
    p(f"M{xa-6:.0f} {ya-4:.0f} L{xb-6:.0f} {yb+4:.0f}", c, 5, e=e)
p("M470 226 L458 196", e=AR)
t(400, 240, "sternum moves up and forwards")

# ---- right bottom: lever
t(400, 272, "Why the pull raises both ribs", w=B)
p("M620 284 V420", "#b8aea2", 9)
ang = 14
up, lo = (lambda r: (616 - r * cos(radians(ang)), 296 + r * sin(radians(ang)))), (lambda r: (616 - r * cos(radians(ang)), 356 + r * sin(radians(ang))))
for q in (up, lo):
    x, y = q(190)
    p(f"M616 {q(0)[1]:.0f} L{x:.0f} {y:.0f}", INK, 4)
a, b = 60, 130
(xa, ya), (xb, yb) = up(a), lo(b)
p(f"M{xa:.0f} {ya:.0f} L{xb:.0f} {yb:.0f}", RED, 3.5)
t(508, 356, "fibre", "end", RED)
(x0, y0), (x1, y1) = up(4), up(a)
p(f"M{x0:.0f} {y0-10:.0f} L{x1:.0f} {y1-10:.0f}", BLUE, 1.5)
t(590, 288, "a", "middle", BLUE, B)
(x0, y0), (x1, y1) = lo(4), lo(b)
p(f"M{x0:.0f} {y0+10:.0f} L{x1:.0f} {y1+10:.0f}", BLUE, 1.5)
t(552, 398, "b", "middle", BLUE, B)
t(400, 440, "b is longer than a: net turn is upwards")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
