"""The kidneys on the posterior abdominal wall, and a coronal section of the left kidney.

Left: front view; the person's right is on the left of the drawing. Levels approximate (left
kidney T12 to L3, right slightly lower). Right: coronal section of a left kidney with its hilum
towards the midline; pyramids are placed by angle around the renal sinus.
Used by content/anatomy/urogenital-system/kidney-gross-anatomy.md.
Run: python figures/anatomy/urogenital-system/kidney-anatomy.py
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
from math import cos, radians, sin
W, H = 760, 430
text(10, 18, "Position and vessels (front view)", size=13, extra=BOLD)
# vertebral levels
for k, v in enumerate(("T11", "T12", "L1", "L2", "L3", "L4")):
    y = 48 + 52 * k
    add(f'<rect x="146" y="{y}" width="60" height="42" rx="6" fill="{OCHRE}" fill-opacity="0.15" stroke="{OCHRE}"/>')
    text(8, y + 25, v, size=11)
    line(f"M32 {y + 21}H142", OCHRE, 0.6, ' stroke-dasharray="2 5"')
# inferior vena cava and aorta; right renal artery passes behind the vena cava
line("M196 54V322L216 352M196 322L174 352", RED, 15)
line("M196 201H118", RED, 7)
line("M196 194H266", RED, 7)
line("M158 54V350", BLUE, 18)
line("M158 188H112", BLUE, 9)
line("M158 184Q196 168 268 180", BLUE, 9)
line("M194 150Q206 160 206 214", RED, 5)
# ureters and pelves
line("M112 214Q128 224 126 262Q122 320 134 372", GREEN, 5)
line("M260 206Q242 214 244 256Q248 320 232 372", GREEN, 5)
# kidneys and adrenals
shape("M88 140C54 142 44 178 48 212C50 262 70 298 92 294C112 270 118 250 110 230C104 214 104 200 112 188C122 160 110 138 88 140Z", RED, 0.35)
shape("M290 108C324 110 336 146 332 182C330 234 310 272 288 268C268 264 262 236 270 206C276 190 276 178 268 164C258 136 268 106 290 108Z", RED, 0.35)
shape("M74 140L96 112L114 144Q92 130 74 140Z", OCHRE, 0.7)
shape("M262 118Q266 92 286 88Q304 92 306 110Q280 98 262 118Z", OCHRE, 0.7)
for x, y, s, d in ((106, 34, "vena cava", ""), (212, 34, "aorta", ""),
                   (40, 98, "adrenal gland", "M84 102L92 118"), (222, 72, "adrenal gland", "M282 76L286 88"),
                   (36, 318, "right kidney", "M72 306L78 292"), (310, 274, "left kidney", "M316 260L312 250"),
                   (256, 318, "ureter", ""), (213, 226, "SMA", ""),
                   (211, 126, "left renal", "M232 143L230 168"), (211, 139, "vein", ""),
                   (8, 390, "right renal artery:", "M100 378Q138 330 134 205"),
                   (8, 403, "behind the vena cava", "")):
    text(x, y, s, size=11)
    if d:
        line(d, INK, 0.9)

# --- coronal section, left kidney ---
text(404, 18, "Coronal section of the left kidney", size=13, extra=BOLD)
CX, CY, A, B = 548, 206, 112, 158


def e(f, a):
    """Point at fraction f of the way from the centre to the outer surface, at angle a (0 = lateral)."""
    return round(CX + f * A * cos(radians(a))), round(CY - f * B * sin(radians(a)))


def curve(f, a0, a1, step=10):
    n = max(2, round(abs(a1 - a0) / step))
    return "L".join("{} {}".format(*e(f, a0 + (a1 - a0) * k / n)) for k in range(n + 1))


x0, y0 = e(1, 128)
x1, y1 = e(1, -128)
hil = f"Q{x0 - 6} {y0 + 40} {CX - 58} {CY - 34}V{CY + 34}Q{x1 - 6} {y1 - 40} {x1} {y1}"
shape(f"M{curve(1, -128, 128, 8)}{hil}Z", RED, 0.18, INK, 3)
shape(f"M{curve(0.42, -120, 120, 20)}L{CX - 58} {CY - 34}V{CY + 34}Z", OCHRE, 0.2, "none")
ANG = (105, 70, 35, 0, -35, -70, -105)
line(f"M{CX - 20} {CY - 26}L{CX - 40} {CY}L{CX - 20} {CY + 26}M{CX - 40} {CY}H{CX - 6}", GREEN, 9)
for a in ANG:
    (ax, ay), (bx, by), (tx, ty) = e(0.78, a + 13), e(0.78, a - 13), e(0.47, a)
    mx, my = e(0.83, a)
    shape(f"M{ax} {ay}Q{mx} {my} {bx} {by}L{tx} {ty}Z", RED, 0.45, INK, 1.2)
    cx, cy = e(0.455, a)
    hub = (CX - 20, CY - 26) if a > 30 else (CX - 20, CY + 26) if a < -30 else (CX - 6, CY)
    line(f"M{hub[0]} {hub[1]}L{cx} {cy}", GREEN, 5)
line(f"M{CX - 40} {CY}Q{CX - 74} {CY + 6} {CX - 78} {CY + 50}V{CY + 180}", GREEN, 9)
# artery and its branches (upper half only)
line(f"M{CX - 116} {CY - 26}H{CX - 62}", RED, 6)
sx, sy = e(0.28, 60)
for a in (52, 17):
    i0, i1 = e(0.34, a), e(0.8, a)
    line(f"M{CX - 62} {CY - 26}L{sx - 10} {sy - 4}L{i0[0]} {i0[1]}L{i1[0]} {i1[1]}", RED, 2.6)
    line(f"M{curve(0.82, a - 14, a + 14, 5)}", RED, 2.6)
    for b in (-10, 0, 10):
        q0, q1 = e(0.82, a + b), e(0.94, a + b)
        line(f"M{q0[0]} {q0[1]}L{q1[0]} {q1[1]}", RED, 1.6)
LX = 664
for x, y, s, tgt in ((LX, 60, "interlobular", e(0.93, 52)), (LX, 73, "arteries", None), (LX, 104, "arcuate artery", e(0.82, 42)),
                     (LX, 140, "interlobar", e(0.62, 17)), (LX, 153, "artery", None), (LX + 6, 200, "pyramid", e(0.72, 0)),
                     (LX + 6, 213, "(medulla)", None), (LX, 262, "renal column", e(0.68, -17)), (LX, 298, "cortex", e(0.9, -48)),
                     (LX - 6, 334, "minor calyx", e(0.36, -35)), (LX - 24, 366, "capsule", e(1, -72)),
                     (404, 110, "renal sinus", (CX - 50, CY - 30)), (404, 123, "(fat)", None),
                     (404, 166, "renal artery", (CX - 108, CY - 28)), (404, 222, "renal", (CX - 58, CY + 6)), (404, 235, "pelvis", None),
                     (404, 312, "ureter", (CX - 80, CY + 104)), (478, 408, "major calyx", (CX - 26, CY + 20))):
    text(x, y, s, size=11)
    if tgt:
        sx0 = x - 4 if x > 600 else (x + 70 if s != "major calyx" else x + 30)
        sy0 = y - 4 if s != "major calyx" else y - 12
        if s in ("renal", "ureter", "renal artery"):
            sx0 = x + 42
        if s == "renal artery":
            sy0 = y + 3
        line(f"M{sx0} {sy0}L{tgt[0]} {tgt[1]}", INK, 0.9)
save()
