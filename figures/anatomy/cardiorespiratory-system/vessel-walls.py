"""Cross-sections of an artery, a vein and the three kinds of capillary.

Top: artery and companion vein with intima, media and adventitia. Bottom: continuous, fenestrated
and discontinuous (sinusoidal) capillaries, drawn as an endothelial ring on a basement membrane,
with the size of gaps exaggerated. Schematic, not to scale between panels.
Used by content/anatomy/cardiorespiratory-system/blood-vessel-structure.md.
Run: python figures/anatomy/cardiorespiratory-system/vessel-walls.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def add(s):
    out.append(s)


def text(x, y, s, anchor="start", size=12, extra=""):
    add(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{anchor}" font-size="{size}"{extra}>{s}</text>')


def line(d, col=INK, w=1.2, extra=""):
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def shape(d, fill, op=0.2, stroke=INK, w=1.4):
    add(f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"/>')


def save():
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}" '
            f'stroke-linejoin="round" stroke-linecap="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n")


BOLD = ' font-weight="bold"'
from math import cos, pi, sin
W, H = 720, 430


def ring(cx, cy, rx, ry, fill, op, stroke=INK, w=1.2, extra=""):
    add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}"{extra}/>')


text(130, 20, "Artery", "middle", 14, BOLD)
text(590, 20, "Vein", "middle", 14, BOLD)
AX, VX, Y = 130, 590, 122
# artery: thin adventitia, thick media, small round lumen
ring(AX, Y, 88, 88, "#f1e6d2", 1)
ring(AX, Y, 74, 74, "#dcb9b0", 1, RED, 1.6)
for r in (66, 58, 50):
    ring(AX, Y, r, r, "none", 1, RED, 1, ' stroke-dasharray="12 5"')
wavy = [(round(AX + (42 + 1.8 * (-1) ** k) * cos(pi * k / 24)), round(Y + (42 + 1.8 * (-1) ** k) * sin(pi * k / 24))) for k in range(48)]
line("M" + "L".join(f"{a} {b}" for a, b in wavy) + "Z", INK, 1.6)
ring(AX, Y, 37, 37, "#fff", 1, BLUE, 3)
# vein: thick adventitia, thin media, wide flattened lumen, valve
ring(VX, Y, 104, 80, "#f1e6d2", 1)
ring(VX, Y, 82, 59, "#dcb9b0", 1, RED, 1.6)
ring(VX, Y, 77, 54, "none", 1, RED, 1, ' stroke-dasharray="12 5"')
ring(VX, Y, 72, 49, "#fff", 1, BLUE, 3)
text(AX, Y + 4, "lumen", "middle", 12)
text(VX, Y + 4, "lumen", "middle", 12)
# labels between the two
for y, s, dA, dV in ((52, "adventitia", f"M308 48L{AX + 58} 64", f"M412 48L{VX - 78} 78"),
                     (92, "media", f"M330 88L{AX + 62} 106", f"M390 88L{VX - 76} 104"),
                     (132, "internal elastic lamina", f"M286 128L{AX + 44} 126", ""),
                     (172, "intima (endothelium)", f"M290 168L{AX + 34} 140", f"M432 168L{VX - 60} 150")):
    text(360, y, s, "middle", 12)
    line(dA)
    if dV:
        line(dV)
text(AX, 228, "thick media, round lumen", "middle", 11)
text(VX, 228, "thin media, wide lumen that flattens", "middle", 11)
# --- capillaries ---
line("M20 244H700", INK, 0.8, ' stroke-dasharray="3 4"')
text(20, 264, "Capillaries: one layer of endothelium on a basement membrane", size=13, extra=BOLD)
CY = 334


def arc(cx, r, a, b, col, w):
    p = [round(v) for v in (cx + r * cos(a), CY + r * sin(a), cx + r * cos(b), CY + r * sin(b))]
    line(f"M{p[0]} {p[1]}A{r} {r} 0 {int(b - a > pi)} 1 {p[2]} {p[3]}", col, w)


for cx, r, n, gap, bm, name, where, note in (
        (120, 40, 2, 0.03, 0, "continuous", "muscle, lung, skin, brain", "junctions sealed"),
        (360, 40, 14, 0.13, 0, "fenestrated", "endocrine glands, glomerulus", "small pores through the cells"),
        (600, 44, 6, 0.36, 1, "discontinuous (sinusoid)", "liver, spleen, bone marrow", "large gaps, broken membrane")):
    step = 2 * pi / n
    for k in range(n):
        arc(cx, r, k * step + gap / 2, (k + 1) * step - gap / 2, BLUE, 5)
    if bm:
        for k in range(n):
            arc(cx, r + 7, k * step + 0.3, (k + 1) * step - 0.3, OCHRE, 2)
    else:
        add(f'<circle cx="{cx}" cy="{CY}" r="{r + 7}" fill="none" stroke="{OCHRE}" stroke-width="2"/>')
    add(f'<ellipse cx="{cx}" cy="{CY - r + 5}" rx="11" ry="5" fill="{BLUE}"/>')
    text(cx, 400, name, "middle", 12, BOLD)
    text(cx, 414, where, "middle", 11)
    text(cx, 427, note, "middle", 11, ' font-style="italic"')
text(200, 304, "endothelium", size=11)
line("M196 302L160 318", BLUE)
text(184, 376, "basement membrane", size=11)
line("M182 370L164 350", OCHRE)
save()
