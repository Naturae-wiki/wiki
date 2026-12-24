"""Body cavities, the serous membrane around an organ, and the nine regions and four quadrants.

Left: median section of head and trunk, anterior to the left, with the five cavities numbered.
Middle: an organ pushed into a closed serous sac, giving visceral and parietal layers (gap
exaggerated). Right: the abdominal regions as seen by an observer facing the person, with the
point of the worked example placed by its coordinates (assumed plane distances, in cm).
Schematic. Used by content/anatomy/body-organization/body-cavities-and-regions.md.
Run: python figures/anatomy/body-organization/body-cavities.py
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
W, H = 760, 420

# --- 1. median section ---
text(10, 18, "Cavities, median section", size=13, extra=BOLD)
shape("M97 118C95 104 78 108 74 98C70 90 72 84 64 80C68 70 70 66 71 56C76 26 100 26 118 26C150 26 166 48 162 74"
      "C160 92 148 98 146 110C146 130 172 140 176 180C178 225 158 255 168 290C178 325 176 345 160 366L74 366"
      "C52 345 46 320 48 290C50 250 42 220 48 182C54 150 94 142 97 118Z", INK, 0.05)
shape("M82 58C84 40 102 34 120 35C144 36 154 52 152 70C150 84 140 90 132 86C118 82 80 82 82 58Z", OCHRE, 0.35)
line("M139 86C137 112 142 126 157 156C168 190 148 250 154 282C160 306 166 318 162 338", OCHRE, 7)
shape("M106 138C82 148 62 164 57 212Q100 176 141 226C146 200 144 170 128 142Z", BLUE, 0.25)
line("M57 215Q100 179 141 229", RED, 4)
shape("M56 220Q100 186 140 234C136 250 137 262 140 280L62 318C54 290 54 250 56 220Z", GREEN, 0.25)
shape("M141 285L64 322C68 344 84 354 104 354C130 354 148 336 150 312C148 300 144 292 141 285Z", RED, 0.22)
for n, x, y in ((1, 116, 65), (3, 100, 172), (4, 96, 262), (5, 110, 334)):
    text(x, y, n, "middle", 14, BOLD)
text(181, 164, 2, "middle", 14, BOLD)
line("M174 160L160 163")
for k, s in enumerate(("1 cranial cavity", "2 vertebral canal", "3 thoracic cavity", "4 abdominal cavity", "5 pelvic cavity")):
    text(188, 66 + 17 * k, s, size=11)
text(192, 230, "diaphragm", size=11)
line("M189 226L140 222")
text(192, 285, "pelvic inlet", size=11)
line("M189 281L144 283")
text(30, 388, "anterior", "middle", 11)
text(192, 388, "posterior", "middle", 11)

# --- 2. serous sac ---
text(320, 18, "Serous membrane", size=13, extra=BOLD)
CX, CY = 388, 170


def p(r, a):
    return f"{round(CX + r * sin(radians(a)))} {round(CY + r * cos(radians(a)))}"


add(f'<circle cx="{CX}" cy="{CY}" r="38" fill="{INK}" fill-opacity="0.12" stroke="{INK}"/>')
shape(f"M{p(43, 16)}A43 43 0 1 0 {p(43, -16)}L{p(62, -11)}A62 62 0 1 1 {p(62, 11)}Z", BLUE, 0.25, BLUE, 2.4)
line(f"M{CX - 5} {CY + 38}V{CY + 78}M{CX + 5} {CY + 38}V{CY + 78}", RED, 3)
text(CX, CY + 4, "organ", "middle")
text(CX, 60, "body wall side", "middle", 11, ' font-style="italic"')
text(CX, 84, "parietal layer", "middle", 11)
line(f"M{CX} 88V107", BLUE)
text(322, 292, "visceral layer,", size=11)
text(322, 306, "on the organ", size=11)
line(f"M340 280L{p(43, -40)}", BLUE)
text(420, 262, "root: layers", size=11)
text(420, 276, "continuous,", size=11)
text(420, 290, "vessels enter", size=11)
line(f"M418 258L{CX + 9} 236")
text(388, 330, "blue: cavity, a thin film", "middle", 11)
text(388, 344, "of fluid (gap exaggerated)", "middle", 11)

# --- 3. regions; x = cm to the person's left of the midline, y = cm above the umbilicus ---
text(496, 18, "Regions of the abdomen", size=13, extra=BOLD)
GX, GY, S = 623, 114, 5.1           # px position of the umbilicus and px per cm
MCL, SUB, TUB = 9, 5, -4            # assumed distances of the planes, cm
PX, PY = -11, -6                    # worked example point: 11 cm to the right, 6 cm below
x1, x2, y1, y2 = (round(v) for v in (GX - MCL * S, GX + MCL * S, GY - SUB * S, GY - TUB * S))
XL, XR, YT, YB = 493, 753, 44, 186
add(f'<rect x="{XL}" y="{YT}" width="{XR - XL}" height="{YB - YT}" rx="16" fill="{GREEN}" fill-opacity="0.12" stroke="{INK}"/>')
line(f"M{x1} {YT}V{YB}M{x2} {YT}V{YB}M{XL} {y1}H{XR}M{XL} {y2}H{XR}", INK, 1.2)
for cx, names in ((round((XL + x1) / 2), ("hypochond.", "lateral", "inguinal")),
                  (GX, ("epigastric", "umbilical", "pubic")),
                  (round((XR + x2) / 2), ("hypochond.", "lateral", "inguinal"))):
    for cy, s in zip((70, 104, 172), names):
        text(cx, cy, s, "middle", 11)
ex, ey = round(GX + PX * S), round(GY - PY * S)
line(f"M{ex - 4} {ey - 4}l8 8m0 -8l-8 8", RED, 2.4)
text(ex - 18, ey + 4, "P", size=12, extra=BOLD)
add(f'<circle cx="{GX}" cy="{GY}" r="2.5"/>')
text(XL, 202, "person's right", size=11)
text(XR, 202, "person's left", "end", 11)
QY = 292
text(496, 232, "Quadrants", size=13, extra=BOLD)
add(f'<rect x="{XL + 20}" y="244" width="220" height="96" rx="14" fill="{OCHRE}" fill-opacity="0.12" stroke="{INK}"/>')
line(f"M{GX} 244V340M{XL + 20} {QY}H{XR - 20}")
for x, y, s in ((568, 272, "right upper"), (678, 272, "left upper"), (572, 314, "right lower"), (678, 314, "left lower")):
    text(x, y, s, "middle", 11)
line("M530 326l8 8m0 -8l-8 8", RED, 2.4)
text(543, 334, "P", size=12, extra=BOLD)
for k, s in enumerate(("P: 11 cm to the right of the midline,", "6 cm below the umbilicus (example).",
                       "Vertical lines: midclavicular. Horizontal:", "subcostal and transtubercular planes.")):
    text(488, 360 + 15 * k, s, size=11)
save()
