"""Ascending route of pain with descending control, and sensitisation as a shift of the stimulus-response curve.

Right: response = slope * (T - threshold) above threshold, 0 below. Resting skin: threshold 43 deg C, slope 8;
sensitised skin: threshold 39 deg C, slope 12. The 43 deg C is the opening temperature of TRPV1
(Schaible et al. 2011, doi 10.1186/ar3305); the other values are illustrative.
Used by content/neuroscience/sensory-systems/nociception-and-pain.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/nociception-and-pain.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 390
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


def path(d, c=INK, w=2.4, extra="", fill="none"):
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{extra}/>')


def cell(x, y, c, n=""):
    o.append(f'<circle cx="{x}" cy="{y}" r="8" fill="white" stroke="{c}" stroke-width="2.2"/>')
    if n:
        text(x, y + 4, n, "middle", c)


B = ' font-weight="bold" font-size="12"'
G = "#8b8378"
text(10, 18, "The route, seen from behind", extra=B)
# brain, brainstem, cord section
path("M170 34C120 24 74 44 70 78C68 104 100 116 142 116L146 222H194L198 116C240 116 272 104 270 78C266 44 220 24 170 34Z", G, 1.2, "", "#f4efe6")
path("M100 290C100 256 140 246 170 252C200 246 240 256 240 290C240 326 206 336 170 336C134 336 100 326 100 290Z", G, 1.2, "", "#f4efe6")
path("M170 34V222M170 252V336", G, 1, ' stroke-dasharray="2 4"')
path("M146 222L128 253M194 222L212 253", G, 1, ' stroke-dasharray="2 4"')
text(60, 56, "left", "end")
text(280, 56, "right")
# neurons 1, 2, 3
path("M14 326H40C60 326 70 266 86 262L134 270", RED)
cell(74, 276, RED, "1")
path("M146 274C160 280 176 306 218 304V240C218 224 186 236 186 200V106", BLUE)
cell(140, 274, BLUE, "2")
path("M190 92C196 70 206 60 216 50", OCHRE)
path("M208 52L217 49L217 58", OCHRE)
cell(188, 98, OCHRE, "3")
text(14, 344, "skin", c=RED)
text(10, 250, "nociceptor", c=RED)
text(200, 98, "thalamus", c=OCHRE)
text(280, 74, "cortex")
path("M276 70H224", G, 1)
text(250, 306, "crosses in the cord,", c=BLUE)
text(250, 319, "climbs on the right", c=BLUE)
# descending control
D = ' stroke-dasharray="6 4"'
path("M160 158V188M160 204C160 236 138 240 138 258", GREEN, 2.4, D)
for y in (150, 196):
    o.append(f'<rect x="153" y="{y - 7}" width="14" height="14" fill="white" stroke="{GREEN}" stroke-width="2.2"/>')
path("M131 260H146", GREEN, 3.4)
text(138, 147, "midbrain:", "end", GREEN)
text(138, 160, "periaqueductal grey", "end", GREEN)
text(138, 194, "medulla", "end", GREEN)
text(138, 207, "(ventromedial)", "end", GREEN)
text(170, 354, "spinal cord, back at the top", "middle")
text(10, 380, "Solid: ascending neurons 1 to 3. Dashed: descending control.")
# sensitisation
X, Y, SX, SY, T0 = 430, 300, 16, 2, 36
text(404, 18, "Sensitisation (schematic)", extra=B)
text(404, 38, "response of the pain system")
r = lambda T, th, s: max(0, s * (T - th))
path(f"M{X} 50V{Y}H{X + 14 * SX}", INK, 1.2)
P = lambda T, v: f"{X + round(SX * (T - T0))} {Y - round(SY * v)}"
path(f"M{P(39, 0)}L{P(43, r(43, 39, 12))}V{Y}Z", "none", 0, ' fill-opacity=".25"', OCHRE)
path(f"M{P(43, 0)}V{Y - round(SY * r(43, 39, 12))}L{P(48, 108)}V{Y - 80}Z", "none", 0, ' fill-opacity=".18"', RED)
path(f"M{P(36, 0)}L{P(43, 0)}L{P(49, 48)}", BLUE, 2.6)
path(f"M{P(36, 0)}L{P(39, 0)}L{P(49, 120)}", RED, 2.6, D)
for T in (36, 39, 43, 48):
    path(f"M{X + SX * (T - T0)} {Y}v4", INK, 1.2)
    text(X + SX * (T - T0), Y + 17, T, "middle")
text(X + 7 * SX, Y + 35, "skin temperature (°C)", "middle")
text(X + 134, 78, "sensitised", "end", RED)
text(X + 134, 91, "(after injury)", "end", RED)
text(X + 176, 252, "normal", c=BLUE)
text(X + 72, 200, "allodynia", "end")
path(f"M{X + 60} 206L{X + 96} 276", G, 1)
text(X + 90, 160, "hyperalgesia", "end")
path(f"M{X + 92} 162L{X + 150} 190", G, 1)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
print([(T, r(T, 43, 8), r(T, 39, 12)) for T in (37, 41, 43, 48)])
