"""The forearm as a lever held at a right angle, and the three classes of lever in the body.

Left: biceps brachii attached 4.5 cm from the elbow axis, forearm and hand weight 15 N at 15 cm,
a mass of 5 kg (49 N) in the hand at 35 cm. Forces from balance of moments and of forces.
Right: order of fulcrum, effort and load in three examples; arrow lengths there are not to scale.
Used by content/anatomy/musculoskeletal-system/muscle-attachments-and-actions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/anatomy/musculoskeletal-system/elbow-and-lever-classes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
BONE = "#efe6d6"
W, H = 680, 420
A, WF, AF, WL, AL = 0.045, 15.0, 0.15, 49.0, 0.35       # m, N, m, N, m
F = (WF * AF + WL * AL) / A
R = F - WF - WL
print("moment", round(WF * AF + WL * AL, 2), "N m; biceps", round(F), "N; joint", round(R), "N")

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}"><defs>']
for c, col in (("r", RED), ("b", BLUE), ("o", OCHRE)):
    out.append(f'<marker id="{c}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="4" markerHeight="4" '
               f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{col}"/></marker>')
out.append("</defs>")
COL = {"r": RED, "b": BLUE, "o": OCHRE}


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, fill="none", stroke=INK, w=1.3, extra=""):
    out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{extra}/>')


def arrow(x, y1, y2, c, w=3):
    path(f"M{x} {y1}V{y2}", stroke=COL[c], w=w, extra=f' marker-end="url(#{c})"')


SMALL = ' font-size="11"'
BOLD = ' font-weight="bold"'
X0, SC, Y = 75, 800, 262                                # elbow axis, px per metre, forearm line
px = lambda m: round(X0 + SC * m)
text(200, 20, "forearm held at a right angle", extra=BOLD)
# humerus and scapula edge
path(f"M{X0-11} 75H{X0+11}V{Y-14}H{X0-11}Z", BONE)
path(f"M{X0-24} 48Q{X0} 34 {X0+42} 46L{X0+38} 62Q{X0} 56 {X0-18} 76Z", BONE)
# biceps: long muscle from the scapula to the radius
xb = px(A)
path(f"M{xb} 56Q{xb+3} 80 {xb-7} 100Q{xb-19} 140 {xb-5} 176L{xb-1} {Y-8}H{xb+2}L{xb+6} 176Q{xb+20} 140 {xb+8} 100Q{xb+7} 80 {xb+3} 56Z",
     "#d9aaa0", RED)
# forearm bones and hand
path(f"M{X0-14} {Y-8}H{px(.31)}V{Y+8}H{X0-14}Z", BONE)
path(f"M{px(.31)} {Y-8}Q{px(.36)} {Y-14} {px(.375)} {Y-4}Q{px(.37)} {Y+10} {px(.31)} {Y+8}Z", BONE)
out.append(f'<circle cx="{X0}" cy="{Y}" r="5" fill="{INK}"/>')
arrow(xb, Y - 10, 188, "r", 4)
text(xb + 28, 122, "biceps", "start", f' fill="{RED}"')
text(xb + 28, 190, f"pull {F:.0f} N", "start", f' fill="{RED}"')
arrow(px(AF), Y, Y + 34, "b")
text(px(AF) + 8, Y + 34, "forearm 15 N", "start", f' fill="{BLUE}"')
arrow(px(AL), Y, Y + 58, "b")
text(px(AL) - 12, Y + 58, "load 49 N", "end", f' fill="{BLUE}"')
arrow(X0, Y + 14, Y + 52, "o")
text(X0 - 6, Y + 72, f"humerus pushes, {R:.0f} N", "start", f' fill="{OCHRE}"')
text(32, 160, "humerus", extra=f' transform="rotate(-90 32 160)" dy="14"')
for v, y in ((A, 352), (AF, 374), (AL, 396)):
    path(f"M{X0} {y-4}v8M{px(v)} {y-4}v8M{X0} {y}H{px(v)}", w=1)
    text(px(v) + 7, y + 4, f"{v*100:g} cm", "start", SMALL)

path("M405 10V410", w=.7)
text(545, 20, "three orders of the same parts", extra=BOLD)
rows = ((75, "first class: fulcrum between", "head on the neck", (430, "r"), (500, "f"), (570, "b")),
        (195, "second class: load between", "standing on the toes", (570, "r"), (430, "f"), (490, "b")),
        (315, "third class: effort between", "biceps at the elbow", (465, "r"), (430, "f"), (570, "b")))
for y, name, ex, *marks in rows:
    text(425, y - 24, name, "start")
    path(f"M425 {y+30}H575V{y+37}H425Z", BONE)
    for x, k in marks:
        if k == "f":
            # the pivot sits where its push on the bar comes from: above it in the third class
            path(f"M{x} {y+29}l-10 -17h20Z" if name.startswith("third") else f"M{x} {y+38}l-10 17h20Z", INK)
        else:
            up = k == "r" and not name.startswith("first")
            arrow(x, y + 28 if up else (y - 8), y - 8 if up else y + 28, k)
            text(x + 7, y + 6, "effort" if k == "r" else "load", "start", f' font-size="11" fill="{COL[k]}"')
    text(425, y + 72, ex, "start", SMALL)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
