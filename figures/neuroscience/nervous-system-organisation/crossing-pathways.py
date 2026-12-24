"""Where three long pathways cross the midline, and what a cut through the left half of the cord does.

Three panels seen from behind (left of the body on the left): fine touch crosses in the medulla, pain
and temperature cross at once in the cord, the command to muscle crosses in the medulla on its way down.
Dots are cell bodies. The hatched block is a lesion of the left half of the cord. Schematic.
Used by content/neuroscience/nervous-system-organisation/divisions-of-the-nervous-system.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/neuroscience/nervous-system-organisation/crossing-pathways.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 440
CORTEX, THAL, MED, LES, CORD, BODY = 62, 128, 196, 256, 312, 380  # heights of the levels
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">'
       '<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
       f'<path d="M0 0V6" stroke="{INK}" stroke-width="2"/></pattern></defs>']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(d, col, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"{extra}/>')


def dot(x, y, col):
    out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}" stroke="#fff"/>')


def head(x, y, col, up=True):
    d = -1 if up else 1
    out.append(f'<path d="M{x - 7} {y}H{x + 7}L{x} {y + 11 * d}Z" fill="{col}"/>')


for y, s in [(CORTEX, "cortex"), (THAL, "thalamus"), (MED, "medulla"), (LES, "cut"), (CORD, "spinal cord"), (BODY, "body")]:
    text(4, y + 4, s, "start", ' font-size="11"')
    if y != LES:
        out.append(f'<path d="M78 {y}H674" stroke="{INK}" stroke-width=".5" stroke-dasharray="1 4"/>')

for c, name, col in [(180, "fine touch", BLUE), (380, "pain and temperature", OCHRE), (580, "movement", RED)]:
    text(c, 20, name, extra=f' fill="{col}" font-weight="bold" font-size="13"')
    out.append(f'<path d="M{c} 34V396" stroke="{INK}" stroke-dasharray="6 4"/>')
    # medulla and cord outline
    out.append(f'<path d="M{c - 44} 178V214L{c - 30} 230V334H{c + 30}V230L{c + 44} 214V178Z" fill="{INK}" fill-opacity=".07" stroke="{INK}" stroke-width=".8"/>')
    out.append(f'<rect x="{c - 30}" y="{LES - 9}" width="30" height="18" fill="url(#h)" stroke="{INK}"/>')
    text(c - 58, 412, "left", extra=' font-size="11"')
    text(c + 58, 412, "right", extra=' font-size="11"')

# fine touch: left skin, up the same side, crosses in the medulla
c = 180
line(f"M{c - 58} {BODY}V{CORD}H{c - 16}V{LES + 9}", BLUE)
line(f"M{c - 16} {LES - 9}V{MED}L{c + 22} {MED - 22}V{THAL}L{c + 40} {CORTEX + 8}", BLUE)
dot(c - 58, CORD + 22, BLUE); dot(c - 16, MED, BLUE); dot(c + 22, THAL, BLUE)
head(c + 40, CORTEX + 8, BLUE)
# pain: each side crosses at once in the cord
c = 380
line(f"M{c - 58} {BODY}V{CORD + 8}H{c - 14}L{c + 18} {CORD - 14}V{THAL}L{c + 40} {CORTEX + 8}", OCHRE)
line(f"M{c + 58} {BODY}V{CORD + 8}H{c + 14}L{c - 18} {CORD - 14}V{LES + 9}M{c - 18} {LES - 9}V{THAL}L{c - 40} {CORTEX + 8}", GREEN, ' stroke-dasharray="7 4"')
for s, col in [(-1, OCHRE), (1, GREEN)]:
    dot(c + 58 * s, CORD + 30, col); dot(c + 14 * s, CORD + 8, col); dot(c - 18 * s, THAL, col); head(c - 40 * s, CORTEX + 8, col)
# movement: right cortex, crosses in the medulla, down the left side
c = 580
line(f"M{c + 40} {CORTEX}L{c + 22} {THAL}V{MED - 14}L{c - 16} {MED + 8}V{LES - 9}M{c - 16} {LES + 9}V{CORD}H{c - 58}V{BODY - 8}", RED)
dot(c + 40, CORTEX, RED); dot(c - 16, CORD, RED); head(c - 58, BODY - 8, RED, False)

text(180, 432, "left side: lost", extra=f' fill="{BLUE}"')
text(380, 432, "left: kept (solid), right: lost (dashed)", extra=f' fill="{OCHRE}"')
text(580, 432, "left side: lost", extra=f' fill="{RED}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
