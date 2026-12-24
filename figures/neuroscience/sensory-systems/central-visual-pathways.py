"""The visual pathway from above, with three cuts and the field losses they cause.

Used by content/neuroscience/sensory-systems/central-visual-pathways.md.
The losses on the right are derived in the script from the fibres each cut contains.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/sensory-systems/central-visual-pathways.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 470
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round" stroke-linecap="round">']


def text(x, y, s, a="start", c=INK, extra=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}"{extra}>{s}</text>')


B = ' font-weight="bold"'
S = ' font-size="11"'
CX = 205
# visual field: left half = blue, solid; right half = red, dashed
text(CX, 16, "Visual field", "middle", extra=B)
for x0, x1, c, d, t in ((55, CX, BLUE, "", "left half"), (CX, 355, RED, ' stroke-dasharray="7 5"', "right half")):
    o.append(f'<path d="M{x0} 50H{x1}" stroke="{c}" stroke-width="7" stroke-linecap="butt"{d}/>')
    text((x0 + x1) // 2, 38, t, "middle", c)
o.append(f'<path d="M{CX} 42v16" stroke="{INK}" stroke-width="2"/>')
# eyes: front (lens) up, retina at the back (below)
EY = 120
for ex, name in ((130, "left eye"), (280, "right eye")):
    o.append(f'<circle cx="{ex}" cy="{EY}" r="27" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    o.append(f'<path d="M{ex} {EY + 27}A27 27 0 0 0 {ex + 27} {EY}" fill="none" stroke="{BLUE}" stroke-width="6"/>')
    o.append(f'<path d="M{ex} {EY + 27}A27 27 0 0 1 {ex - 27} {EY}" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="7 6"/>')
    text(ex, EY - 33, name, "middle", extra=S)
text(CX, 126, "nasal", "middle", extra=S)
text(CX, 140, "sides", "middle", extra=S)
text(64, 124, "temporal", "middle", extra=S)
text(346, 124, "temporal", "middle", extra=S)


def fib(d, c):
    dash = ' stroke-dasharray="7 5"' if c == RED else ""
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"{dash}/>')


# fibres: left eye nasal (left field, crosses), left eye temporal (right field, stays), mirror
fib("M136 147C140 200 180 205 205 222C250 250 292 262 296 318", BLUE)
fib("M124 147C120 210 106 250 106 318", RED)
fib("M274 147C270 200 230 205 205 222C160 250 118 262 114 318", RED)
fib("M286 147C290 210 304 250 304 318", BLUE)
text(CX, 196, "optic chiasm", "middle", extra=S)
for x, c in ((110, RED), (300, BLUE)):
    o.append(f'<ellipse cx="{x}" cy="333" rx="38" ry="15" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="1.5"/>')
    text(x, 337, "LGN", "middle", extra=B)
fib("M110 348C110 380 150 385 160 412", RED)
fib("M300 348C300 380 260 385 250 412", BLUE)
for x, c, t in ((150, RED, "left V1"), (260, BLUE, "right V1")):
    o.append(f'<rect x="{x - 42}" y="413" width="84" height="30" rx="12" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="1.5"/>')
    text(x, 432, t, "middle", extra=B)
text(330, 384, "optic radiation", "middle", extra=S)
text(352, 278, "optic tract", "middle", extra=S)
text(334, 178, "optic nerve", "middle", extra=S)
# cuts
for x0, y0, x1, y1, lab, lx, ly in ((108, 172, 152, 172, "A", 94, 177), (205, 206, 205, 240, "B", 205, 256), (90, 282, 136, 290, "C", 76, 287)):
    o.append(f'<path d="M{x0} {y0}L{x1} {y1}" stroke="{INK}" stroke-width="4"/>')
    text(lx, ly, lab, "middle", extra=' font-weight="bold" font-size="15"')
text(CX, 462, "seen from above, front at the top", "middle", extra=S)

# fibres contained in each cut: (eye, half of the field)
cuts = {
    "A": ("left optic nerve", {("L", "left"), ("L", "right")}),
    "B": ("middle of the chiasm", {("L", "left"), ("R", "right")}),
    "C": ("left optic tract", {("L", "right"), ("R", "right")}),
}
text(545, 16, "What each cut removes", "middle", extra=B)
text(500, 44, "left eye", "middle")
text(600, 44, "right eye", "middle")
for i, (k, (name, lost)) in enumerate(cuts.items()):
    y = 98 + i * 128
    for eye, x in (("L", 500), ("R", 600)):
        o.append(f'<circle cx="{x}" cy="{y}" r="38" fill="none" stroke="{INK}" stroke-width="1.5"/>')
        for half, sw in (("left", 0), ("right", 1)):
            if (eye, half) in lost:
                o.append(f'<path d="M{x} {y - 38}A38 38 0 0 {sw} {x} {y + 38}Z" fill="{INK}"/>')
        o.append(f'<path d="M{x} {y - 38}V{y + 38}" stroke="{INK if (eye, "left") not in lost or (eye, "right") not in lost else "#ffffff"}"/>')
    text(436, y + 6, k, "middle", extra=' font-weight="bold" font-size="15"')
    text(550, y + 56, name, "middle", extra=S)
text(550, 440, "black = not seen", "middle")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
