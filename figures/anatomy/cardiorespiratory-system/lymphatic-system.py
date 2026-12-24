"""Where lymph is collected, filtered and returned: drainage territories, a lymphatic capillary, a lymph node.

Left: body from the front, so its right side is on the left of the picture; positions are schematic.
Right: the overlapping wall cells of a lymphatic capillary (top) and a cut lymph node (bottom), not to scale.
Used by content/anatomy/cardiorespiratory-system/lymphatic-system-anatomy.md.
Run: python figures/anatomy/cardiorespiratory-system/lymphatic-system.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 490
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="11" fill="{INK}" '
       f'stroke-linecap="round" stroke-linejoin="round">', "<defs>"]
for i, c in (("a", INK), ("g", GREEN)):
    out.append(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
               f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
BODY = ("M170 28C190 28 198 44 195 62C193 74 188 80 186 88L188 98C204 104 228 104 236 122C246 160 256 220 262 262"
        "L246 266C238 226 226 180 216 158C218 200 218 230 222 262C226 310 220 380 214 440H182L172 300H168"
        "L158 440H126C120 380 114 310 118 262C122 230 122 200 124 158C114 180 102 226 94 266L78 262"
        "C84 220 94 160 104 122C112 104 136 104 152 98L154 88C152 80 147 74 145 62C142 44 150 28 170 28Z")
out.append(f'<clipPath id="c"><path d="{BODY}"/></clipPath></defs>')


def text(x, y, s, anchor="start", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(d, col=INK, w=1.2, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>')


def dot(x, y, r, col, op=1):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" fill-opacity="{op}" stroke="{INK}" stroke-width="1"/>')


B = ' font-weight="bold"'
text(10, 16, "Territories and return to the blood", extra=B)
out.append(f'<g clip-path="url(#c)"><path d="M70 20H270V450H70Z" fill="{GREEN}" fill-opacity=".14"/>'
           f'<path d="M70 20H170V186H121L112 275H70Z" fill="{OCHRE}" fill-opacity=".42"/></g>')
line(BODY)
line("M170 30V186H123", INK, 1, ' stroke-dasharray="3 3"')
# veins: internal jugular and subclavian on both sides, joining to the superior vena cava
line("M158 72L157 116M184 72L185 116M112 124Q138 114 157 118L166 130M230 124Q204 114 185 118L166 130L165 150", BLUE, 5,
     ' stroke-opacity=".75"')
# organs
out.append(f'<path d="M166 136Q174 132 180 138L181 154Q176 164 170 156Q162 162 161 150Z" fill="{RED}" '
           f'fill-opacity=".35" stroke="{INK}"/>')
out.append(f'<ellipse cx="205" cy="204" rx="8" ry="13" transform="rotate(-20 205 204)" fill="{RED}" fill-opacity=".6" stroke="{INK}"/>')
# ducts
line("M170 236Q174 190 172 170Q172 150 182 134Q188 126 185 119", GREEN, 2.6)
line("M150 134Q152 126 156 120", OCHRE, 2.6)
line("M148 294L168 246M192 294L172 246M184 252Q176 250 172 242", GREEN, 1.6)
out.append(f'<ellipse cx="170" cy="240" rx="5" ry="9" fill="{GREEN}" stroke="{INK}"/>')
line("M148 294Q140 350 142 430M192 294Q200 350 198 430M222 146Q236 190 250 250M118 146Q104 190 90 250", GREEN, 1,
     ' stroke-dasharray="5 3"')
for x, y in ((150, 82), (149, 94), (191, 82), (192, 94), (118, 140), (124, 146), (222, 140), (216, 146),
             (144, 288), (150, 294), (190, 294), (196, 288), (178, 250), (184, 256)):
    dot(x, y, 3.4, "#ffffff")


def lab(x, y, s, px, py, anchor="start"):
    text(x, y, s, anchor)
    ex = x - 4 if anchor == "start" else x + 4
    line(f"M{ex} {y - 4}L{px} {py}", INK, .8)


lab(262, 70, "neck nodes", 197, 92)
lab(262, 92, "left venous angle:", 188, 116)
text(262, 106, "thoracic duct ends")
lab(270, 140, "axillary nodes", 227, 141)
lab(270, 164, "thymus", 184, 148)
lab(270, 188, "thoracic duct", 175, 182)
lab(270, 208, "spleen", 215, 205)
lab(280, 240, "cisterna chyli", 177, 239)
lab(280, 292, "nodes of the groin", 201, 289)
lab(76, 70, "right", 153, 118, "end")
text(76, 84, "lymphatic", "end")
text(76, 98, "duct", "end")
text(120, 462, "RIGHT", "middle")
text(222, 462, "LEFT", "middle")
out.append(f'<path d="M10 474h12v10h-12z" fill="{OCHRE}" fill-opacity=".42" stroke="{INK}" stroke-width=".8"/>'
           f'<path d="M180 474h12v10h-12z" fill="{GREEN}" fill-opacity=".14" stroke="{INK}" stroke-width=".8"/>')
text(27, 483, "to the right venous angle")
text(197, 483, "to the left venous angle, by the thoracic duct")

# ---- lymphatic capillary
text(420, 16, "Lymphatic capillary: a one-way door", extra=B)
for k in range(4):
    x = 440 + 56 * k
    line(f"M{x} {60 if k else 62}L{x + 66} 50", GREEN, 5)
    line(f"M{x} 104L{x + 66} 114", GREEN, 5)
    line(f"M{x + 60} 47L{x + 66} 32M{x + 60} 117L{x + 66} 132", INK, .9)
line("M440 62Q428 82 440 104", GREEN, 5)
for k in (1, 2, 3):
    x = 440 + 56 * k
    line(f"M{x + 26} 34Q{x + 10} 57 {x - 12} 74", INK, 1.2, ' marker-end="url(#a)"')
line("M480 88H650", GREEN, 2, ' marker-end="url(#g)"')
text(656, 92, "lymph")
text(668, 148, "anchoring filaments", "end")
text(420, 172, "Fluid pushes the inner flaps open and enters;")
text(420, 187, "pressure from inside closes the flaps.")

# ---- lymph node, bean shaped, hilum on the right
text(420, 226, "Lymph node: a filter", extra=B)
out.append(f'<path d="M540 246C480 246 446 290 446 342C446 396 482 436 540 436C588 436 610 404 604 376C600 362 584 356 584 342'
           f'C584 328 600 322 604 306C608 278 588 246 540 246Z" fill="{GREEN}" fill-opacity=".13" stroke="{INK}" stroke-width="2.4"/>')
out.append(f'<path d="M548 292C512 294 494 318 494 342C494 368 512 390 548 390C566 386 566 362 582 344C566 326 566 296 548 292Z" '
           f'fill="{OCHRE}" fill-opacity=".3" stroke="{INK}" stroke-width=".8" stroke-dasharray="3 3"/>')
for t in range(5):
    a = pi * (0.68 + 0.16 * t)
    x, y = round(536 + 70 * cos(a)), round(341 - 72 * sin(a))
    dot(x, y, 11, BLUE, .4)
    ox, oy = 536 + 92 * cos(a), 341 - 98 * sin(a)
    line(f"M{round(536 + 124 * cos(a))} {round(341 - 126 * sin(a))}L{round(ox)} {round(oy)}", GREEN, 3,
         ' marker-end="url(#g)"')
line("M584 342H652", GREEN, 4, ' marker-end="url(#g)"')
line("M590 330H640", RED, 2.4)
line("M590 354H640", BLUE, 2.4)
text(656, 334, "artery")
text(656, 358, "vein")
text(530, 338, "medulla", "middle")
lab(618, 262, "follicle in", 512, 280)
text(618, 276, "the cortex")
text(420, 262, "afferent", extra=f' fill="{GREEN}"')
text(420, 276, "vessels", extra=f' fill="{GREEN}"')
text(612, 400, "at the hilum:", extra=f' fill="{GREEN}"')
text(612, 414, "efferent vessel", extra=f' fill="{GREEN}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
