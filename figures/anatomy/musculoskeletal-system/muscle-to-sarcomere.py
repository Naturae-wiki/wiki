"""From the whole muscle to the sarcomere, with the filaments drawn to scale.

Top: muscle, fascicle, fibre and myofibril (schematic, sizes as labelled).
Bottom: one sarcomere at 3.4 and at 2.8 micrometres, 88 px per micrometre lengthwise;
thick filament 1.66 and thin filament 1.30 micrometres (human wrist extensor, Lieber
and others 1994). Bands follow from these lengths: I = L - 1.66, H = L - 2.60.
Used by content/anatomy/musculoskeletal-system/skeletal-muscle-structure.md
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MID, END = 'text-anchor="middle"', 'text-anchor="end"'


def svg(w, h):
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    for k, c in (("r", RED), ("b", BLUE), ("g", GREEN), ("o", OCHRE), ("i", INK)):
        o.append(f'<marker id="{k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
                 f'orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')


def text(x, y, s, a=""):
    o.append(f'<text x="{x}" y="{y}" {a}>{s}</text>')


def path(d, c=INK, w=1.5, a="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" {a}/>')


def arrow(d, k="i", w=1.8, a=""):
    path(d, {"r": RED, "b": BLUE, "g": GREEN, "o": OCHRE, "i": INK}[k], w, f'marker-end="url(#{k})" {a}')


def line(pts, c, w=2.4, a=""):
    o.append(f'<polyline points="{" ".join(f"{round(x)},{round(y)}" for x, y in pts)}" fill="none" '
             f'stroke="{c}" stroke-width="{w}" {a}/>')


o = []
svg(680, 482)
LIGHT = f'fill="{RED}" fill-opacity=".25" stroke="{RED}" stroke-width="1.6"'
circ = lambda x, y, r, a=LIGHT: o.append(f'<circle cx="{x}" cy="{y}" r="{r}" {a}/>')
# muscle cut across: end face with fascicles
path("M14 82C30 40 70 34 108 40V124C70 130 30 124 14 82z", RED, 1.6, 'fill-opacity=".25"', RED)
o.append(f'<ellipse cx="108" cy="82" rx="26" ry="43" fill="white" stroke="{OCHRE}" stroke-width="4"/>')
for x, y in ((108, 54), (97, 72), (119, 72), (97, 92), (119, 92), (108, 110)):
    circ(x, y, 9)
text(72, 18, "muscle", MID + ' font-weight="bold"')
text(72, 146, "sheath: epimysium", MID + f' fill="{OCHRE}"')
# fascicle
circ(232, 82, 42, f'fill="white" stroke="{OCHRE}" stroke-width="3"')
for x, y in ((232, 82), (232, 58), (253, 70), (253, 94), (232, 106), (211, 94), (211, 70)):
    circ(x, y, 10.5)
text(232, 18, "fascicle", MID + ' font-weight="bold"')
text(232, 146, "sheath: perimysium", MID + f' fill="{OCHRE}"')
# fibre
circ(382, 82, 42, f'fill="{RED}" fill-opacity=".1" stroke="{OCHRE}" stroke-width="2"')
for i in range(-3, 4):
    for j in range(-3, 4):
        x, y = 382 + 11 * j + (5 if i % 2 else 0), 82 + 10 * i
        if (x - 382) ** 2 + (y - 82) ** 2 < 1150:
            circ(x, y, 4, f'fill="{RED}" fill-opacity=".6"')
for x, y in ((344, 72), (418, 100), (374, 121)):
    circ(x, y, 4, f'fill="{BLUE}"')
text(382, 18, "fibre = one cell", MID + ' font-weight="bold"')
text(382, 34, "10–100 µm wide", MID)
text(382, 146, "sheath: endomysium", MID + f' fill="{OCHRE}"')
text(382, 162, "blue: nuclei at the edge", MID + f' fill="{BLUE}"')
# myofibril
for k in range(4):
    x = 496 + 42 * k
    o.append(f'<rect x="{x}" y="66" width="42" height="32" fill="{RED}" fill-opacity=".12" stroke="none"/>')
    o.append(f'<rect x="{x + 10}" y="66" width="22" height="32" fill="{RED}" fill-opacity=".55"/>')
path("M496 66H664M496 98H664", RED, 1.6)
for k in range(5):
    path(f"M{496 + 42 * k} 62V102", INK, 2)
text(580, 18, "myofibril", MID + ' font-weight="bold"')
text(580, 34, "about 1 µm wide", MID)
path("M538 110v6h42v-6")
text(559, 132, "one sarcomere", MID)
text(580, 150, "dark A band, light I band", MID)
for a, b in ((140, 184), (280, 334), (430, 488)):
    arrow(f"M{a} 82H{b}")
# sarcomeres
S, C = 88, 340
for L, top, lab in ((3.4, 192, "stretched: 3.4 µm"), (2.8, 344, "shorter: 2.8 µm")):
    zl, zr = round(C - L * S / 2), round(C + L * S / 2)
    hk = round(.83 * S)
    thin = round(1.3 * S)
    text(16, top + 22, lab.split(":")[0] + ":", 'font-weight="bold"')
    text(16, top + 38, lab.split(": ")[1])
    for y in (top + 8, top + 32, top + 56, top + 80):
        path(f"M{zl} {y}h{thin}M{zr} {y}h-{thin}", BLUE, 2.6)
    for y in (top + 20, top + 44, top + 68):
        path(f"M{zl} {y}l" + " ".join(f"{(C - hk - zl) / 8:.1f} {(-1) ** i * 4 if i in (0, 7) else (-1) ** i * 8}" for i in range(8)), OCHRE, 1.2)
        path(f"M{zr} {y}l" + " ".join(f"{-(zr - C - hk) / 8:.1f} {(-1) ** i * 4 if i in (0, 7) else (-1) ** i * 8}" for i in range(8)), OCHRE, 1.2)
        path(f"M{C - hk} {y}H{C + hk}", RED, 8)
    path(f"M{C} {top}V{top + 88}", GREEN, 2, 'stroke-dasharray="4 3"')
    for x in (zl, zr):
        path(f"M{x} {top}V{top + 88}", INK, 4)
        text(x, top - 5, "Z", MID + ' font-weight="bold"')
    text(C, top - 5, "M", MID + f' fill="{GREEN}" font-weight="bold"')
    h = round((L - 2.6) * S / 2)
    y = top + 98
    path(f"M{C - hk} {y - 4}v8M{C - hk} {y}H{C + hk}M{C + hk} {y - 4}v8", RED)
    text(C - hk + 20, y + 15, "A", MID + f' fill="{RED}" font-weight="bold"')
    path(f"M{zl} {y}H{C - hk - 4}M{C + hk + 4} {y}H{zr}", BLUE)
    for x in ((zl + C - hk) // 2, (zr + C + hk) // 2):
        text(x, y + 15, "½ I", MID + f' fill="{BLUE}" font-weight="bold"')
    path(f"M{C - h} {y + 10}v8M{C - h} {y + 14}H{C + h}M{C + h} {y + 10}v8", GREEN)
    text(C, y + 31, "H", MID + f' fill="{GREEN}" font-weight="bold"')
    for i, (n, v, c) in enumerate((("A band", 1.66, RED), ("I band", L - 1.66, BLUE), ("H zone", L - 2.6, GREEN))):
        text(16, top + 58 + 16 * i, f"{n} {v:.2f} µm", f'fill="{c}"')
    if L < 3:
        continue
    text(530, top + 24, "thin filament (actin)", f'fill="{BLUE}"')
    text(530, top + 46, "thick filament (myosin)", f'fill="{RED}"')
    text(530, top + 68, "titin, a spring", f'fill="{OCHRE}"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
