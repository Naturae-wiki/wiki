"""The four chambers and valves of the heart seen from the front, and the layers of its wall.

Left: schematic opened heart. The person's right is on the left of the drawing. The aorta passes
behind the pulmonary trunk. Wall thicknesses are indicative only (left ventricle much thicker
than right). Right: layers met on the way out from a chamber, not to scale.
Used by content/anatomy/cardiorespiratory-system/heart-anatomy.md.
Run: python figures/anatomy/cardiorespiratory-system/heart-chambers.py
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
W, H = 760, 430
text(10, 18, "Chambers, valves and flow (front view, schematic)", size=13, extra=BOLD)
add(f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
    f'<path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>')
ARR = ' marker-end="url(#a)"'
# great vessels: aorta first (behind), pulmonary trunk over it
add(f'<path d="M322 248C322 190 262 170 262 84L294 84C294 150 356 180 356 248Z" fill="#edd9d4" stroke="{RED}" stroke-width="1.6"/>')
# atria, with thin walls
shape("M145 238V150Q146 146 150 146H226Q230 146 230 150V238Z", BLUE, 0.22, INK, 4)
shape("M366 238V150Q367 146 371 146H446Q450 146 450 150V238Z", RED, 0.18, INK, 4)
# ventricular muscle, then cavities
shape("M138 242Q172 342 276 364Q330 424 388 414Q476 352 478 242Z", OCHRE, 0.4, INK, 1.4)
add('<path d="M148 246H278L290 324Q292 354 272 345Q180 322 148 246Z" fill="#fff"/>')
shape("M148 246H278L290 324Q292 354 272 345Q180 322 148 246Z", BLUE, 0.22, INK, 1.2)
add('<path d="M320 246H450Q446 324 384 380Q344 392 332 324Z" fill="#fff"/>')
shape("M320 246H450Q446 324 384 380Q344 392 332 324Z", RED, 0.18, INK, 1.2)
add(f'<path d="M242 248C242 190 312 160 312 84L346 84C346 176 276 196 276 248Z" fill="#d5dfe6" stroke="{BLUE}" stroke-width="1.6"/>')
# veins
shape("M156 146V92H184V146", BLUE, 0.22, BLUE)
shape("M145 200H116Q100 200 100 216V252H126V226H145", BLUE, 0.22, BLUE)  # inferior vena cava, from below
for y in (160, 192):
    shape(f"M450 {y}H492V{y + 18}H450", RED, 0.18, RED)
# atrioventricular valves with chordae and papillary muscles
line("M148 242L184 270M230 242L194 270", RED, 3)
line("M366 242L402 270M448 242L412 270", RED, 3)
line("M184 270L204 312M194 270L210 312M402 270L382 330M412 270L390 330", INK, 1)
shape("M194 330Q206 296 220 336Z", OCHRE, 0.8, INK, 1)
shape("M377 376Q384 318 400 362Z", OCHRE, 0.8, INK, 1)
# semilunar valves
line("M243 236Q252 246 259 236Q266 246 275 236M323 236Q332 246 339 236Q346 246 355 236", RED, 3)
# flow arrows
line("M170 104V136", INK, 1.6, ARR)
line("M113 248V225Q113 213 125 213H140", INK, 1.6, ARR)
line("M189 206V258", INK, 1.6, ARR)
line("M259 300V262", INK, 1.6, ARR)
line("M327 138V104", INK, 1.6, ARR)
line("M488 169H456M488 201H456", INK, 1.6, ARR)
line("M407 206V258", INK, 1.6, ARR)
line("M339 300V262", INK, 1.6, ARR)
line("M279 124V104", INK, 1.6, ARR)
for x, y, s in ((187, 184, "RA"), (408, 184, "LA"), (232, 292, "RV"), (356, 318, "LV")):
    text(x, y, s, "middle", 15, BOLD)
text(248, 74, "aorta", "middle")
text(330, 74, "pulmonary trunk", "start")
text(150, 74, "superior", "middle", 11)
text(150, 87, "vena cava", "middle", 11)
text(54, 210, "inferior", "middle", 11)
text(54, 223, "vena cava", "middle", 11)
text(498, 178, "pulmonary", size=11)
text(498, 191, "veins (4)", size=11)
LAB = (("tricuspid valve", 6, 268, "M98 264L164 256"), ("(3 cusps)", 6, 281, ""),
       ("right ventricle:", 6, 330, "M98 326L170 311"), ("thin wall", 6, 343, ""),
       ("mitral valve", 498, 250, "M494 246L434 252"), ("(2 cusps)", 498, 263, ""),
       ("left ventricle:", 498, 306, "M494 302L456 312"), ("thick wall", 498, 319, ""),
       ("papillary muscle", 460, 384, "M457 380L390 362"), ("and chordae", 460, 397, ""),
       ("septum", 262, 416, "M288 403L307 330"))
for s, x, y, d in LAB:
    text(x, y, s, size=11)
    if d:
        line(d)
for x, y, s in ((194, 104, "pulmonary"), (194, 117, "valve"), (194, 130, "(3 cusps)"),
                (498, 112, "aortic valve"), (498, 125, "(3 cusps)")):
    text(x, y, s, size=11)
line("M238 134L250 236M494 108L358 132L350 236")
# --- wall layers ---
text(604, 18, "Layers of the wall", size=13, extra=BOLD)
y = 40
for name, h, fill, op in (("chamber (blood)", 40, RED, 0.18), ("endocardium", 12, INK, 0.45), ("myocardium", 118, OCHRE, 0.45),
                          ("epicardium", 32, GREEN, 0.5), ("pericardial cavity", 26, BLUE, 0.12),
                          ("serous, parietal", 14, GREEN, 0.5), ("fibrous pericardium", 30, INK, 0.25)):
    add(f'<rect x="606" y="{y}" width="24" height="{h}" fill="{fill}" fill-opacity="{op}" stroke="{INK}"/>')
    text(638, y + h / 2 + (-2 if name == "epicardium" else 4), name, size=11)
    y += h
text(638, 237, "(serous, visceral)", size=11)
text(604, 338, "inside at the top,", size=11)
text(604, 352, "outside at the bottom;", size=11)
text(604, 366, "not to scale", size=11)
text(604, 392, "R, L: the person's", size=11)
text(604, 406, "right and left", size=11)
text(604, 420, "A atrium, V ventricle", size=11)
save()
