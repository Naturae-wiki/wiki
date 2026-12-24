"""Three classes of joint in section, and six shapes of synovial joint with their free rotations.

Schematic, not to scale; the joint space of the synovial joint is drawn much too wide.
Used by content/anatomy/musculoskeletal-system/joint-classification.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/musculoskeletal-system/joint-classes-and-types.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
BONE, CART, FLUID = "#efe6d6", "#9fbdd1", "#eaf1f5"
W, H = 680, 470
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">'
       f'<defs><marker id="a" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="4.5" markerHeight="4.5" '
       f'orient="auto-start-reverse"><path d="M0 0L8 4L0 8z" fill="{RED}"/></marker></defs>']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, fill="none", stroke=INK, w=1.3, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{extra}/>')


def turn(d, both=True):
    s = ' marker-end="url(#a)"' + (' marker-start="url(#a)"' if both else "")
    path(d, stroke=RED, w=2, extra=s)


def lead(x1, y1, x2, y2):
    path(f"M{x1} {y1}L{x2} {y2}", w=.8)


B = ' font-weight="bold"'
# 1 fibrous: a suture, seen as a cut through two flat bones
text(95, 20, "fibrous", extra=B)
seam = "L88 85L102 97L86 109L104 121L90 133L96 145"
path("M20 75H96" + seam + "H20Z", BONE)
path("M170 75H96" + seam + "H170Z", BONE)
path("M96 75" + seam, stroke=OCHRE, w=7)
text(50, 115, "bone")
text(140, 115, "bone")
text(95, 180, "dense collagen", extra=f' fill="{OCHRE}"')
lead(96, 167, 96, 150)
text(95, 200, "suture of the skull", extra=' font-size="11"')

# 2 cartilaginous: a secondary joint (intervertebral disc)
text(280, 20, "cartilaginous", extra=B)
path("M225 40H335Q327 65 335 88H225Q233 65 225 40Z", BONE)
path("M225 132H335Q327 155 335 172H225Q233 155 225 132Z", BONE)
path("M225 88H335V94H225ZM225 126H335V132H225Z", CART)
path("M225 94H335Q345 110 335 126H225Q215 110 225 94Z", "#d9c79c")
text(280, 68, "bone")
text(280, 157, "bone")
text(280, 114, "fibrocartilage", extra=' font-size="11"')
text(280, 200, "disc between vertebrae", extra=' font-size="11"')

# 3 synovial joint, cut lengthwise
text(500, 20, "synovial", extra=B)
path("M459 66C436 80 436 125 457 139H543C564 125 564 80 541 66Z", FLUID, "none")
path("M478 34H522V58Q548 66 546 84Q524 104 500 104Q476 104 454 84Q452 66 478 58Z", BONE)
path("M454 84Q476 104 500 104Q524 104 546 84L548 92Q526 111 500 111Q474 111 452 92Z", CART, w=.8)
path("M452 104Q476 123 500 123Q524 123 548 104L550 111Q526 130 500 130Q474 130 450 111Z", CART, w=.8)
path("M450 111Q474 130 500 130Q526 130 550 111Q552 142 522 150V178H478V150Q448 142 450 111Z", BONE)
for s in (-1, 1):
    x = lambda v: 500 + s * v
    path(f"M{x(41)} 66C{x(66)} 80 {x(66)} 125 {x(43)} 139", stroke=INK, w=4)
    path(f"M{x(47)} 78C{x(57)} 90 {x(57)} 115 {x(49)} 128", stroke=RED, w=2)
text(500, 82, "bone")
text(500, 168, "bone", extra=' font-size="11"')
text(595, 62, "capsule", "start")
lead(592, 60, 560, 84)
text(595, 88, "synovial", "start", f' fill="{RED}"')
text(595, 102, "membrane", "start", f' fill="{RED}"')
lead(592, 93, 557, 99)
text(595, 134, "fluid", "start", f' fill="{BLUE}"')
lead(592, 129, 546, 104)
text(432, 92, "articular", "end", f' fill="{BLUE}"')
text(432, 106, "cartilage", "end", f' fill="{BLUE}"')
lead(435, 98, 468, 100)
text(500, 200, "space drawn far too wide", extra=' font-size="11"')

path("M20 218H660", w=.7)
text(340, 240, "shapes of synovial joint and the rotations they leave free", extra=B)
X = [68, 176, 285, 394, 503, 612]
names = (("plane", "slides, no main axis"), ("hinge", "1 axis"), ("pivot", "1 axis"),
         ("condyloid", "2 axes"), ("saddle", "2 axes"), ("ball-and-socket", "3 axes"))
for x, (n, a) in zip(X, names):
    text(x, 424, n)
    text(x, 442, a, extra=' font-size="11"')
# plane
x = X[0]
path(f"M{x-34} 300H{x+22}V328H{x-34}Z", BONE)
path(f"M{x-22} 332H{x+34}V360H{x-22}Z", BONE)
turn(f"M{x-28} 285H{x+28}")
# hinge: spool in a half ring, axis towards the reader
x = X[1]
path(f"M{x-32} 330A32 32 0 0 0 {x+32} 330H{x+20}A20 20 0 0 1 {x-20} 330Z", BONE)
path(f"M{x-9} 362H{x+9}V398H{x-9}Z", BONE)
out.append(f'<circle cx="{x}" cy="326" r="17" fill="{BONE}" stroke="{INK}" stroke-width="1.3"/>')
out.append(f'<circle cx="{x}" cy="326" r="3" fill="{RED}"/>')
path(f"M{x-7} 310V270H{x+7}V310", BONE)
turn(f"M{x-34} 300A44 44 0 0 1 {x-14} 284")
turn(f"M{x+14} 284A44 44 0 0 1 {x+34} 300")
# pivot: peg in a ring
x = X[2]
path(f"M{x-9} 285H{x+9}V395H{x-9}Z", BONE)
path(f"M{x-34} 340A34 11 0 0 0 {x+34} 340V352A34 11 0 0 1 {x-34} 352Z", BONE)
path(f"M{x-34} 340A34 11 0 0 1 {x-10} 330M{x+10} 330A34 11 0 0 1 {x+34} 340")
path(f"M{x} 262V400", stroke=RED, w=1, extra=' stroke-dasharray="5 3"')
turn(f"M{x-20} 276A20 7 0 0 0 {x+20} 276")
# condyloid: oval head in an oval cup
x = X[3]
path(f"M{x-40} 330Q{x} 372 {x+40} 330L{x+34} 352Q{x+12} 368 {x+10} 398H{x-10}Q{x-12} 368 {x-34} 352Z", BONE)
path(f"M{x-8} 280V308A34 17 0 1 0 {x+8} 308V280", BONE)
turn(f"M{x-32} 292Q{x} 256 {x+32} 292")
turn(f"M{x+42} 312Q{x+52} 326 {x+44} 342")
# saddle: two saddles crossed at right angles
x = X[4]
path(f"M{x-38} 326Q{x} 368 {x+38} 326L{x+34} 362Q{x+14} 372 {x+12} 398H{x-12}Q{x-14} 372 {x-34} 362Z", BONE)
path(f"M{x-10} 280V306Q{x-28} 312 {x-30} 328Q{x} 358 {x+30} 328Q{x+28} 312 {x+10} 306V280", BONE)
path(f"M{x-14} 336Q{x} 318 {x+14} 336", w=1)
turn(f"M{x-32} 292Q{x} 256 {x+32} 292")
turn(f"M{x+42} 308Q{x+52} 322 {x+44} 338")
# ball and socket
x = X[5]
path(f"M{x-34} 326A34 34 0 0 0 {x+34} 326H{x+25}A25 25 0 0 1 {x-25} 326Z", BONE)
path(f"M{x-12} 358H{x+12}V398H{x-12}Z", BONE)
path(f"M{x-7} 280V304A22 22 0 1 0 {x+7} 304V280", BONE)
turn(f"M{x-32} 292Q{x} 256 {x+32} 292")
turn(f"M{x+40} 308Q{x+50} 322 {x+42} 338")
turn(f"M{x-17} 288A17 6 0 0 0 {x+17} 288")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
