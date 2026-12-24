"""Physiology — adrenal hormones and the stress response.

Left: layers of the adrenal gland with product and driver.
Right: model curves with assumed half-lives (adrenaline 2 min, cortisol 60 min)
and assumed release times (0-10 min and 5-35 min), each scaled to its own peak.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H = 384
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 {H}" width="680" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs>' + "".join(
         f'<marker id="{n}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
         f'orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="{c}"/></marker>'
         for n, c in (("a", INK), ("r", RED), ("b", BLUE), ("g", GREEN))) + '</defs>',
     f'<rect width="680" height="{H}" fill="#fff"/>']


def t(x, y, s, anchor="start", c=INK, extra=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{anchor}" fill="{c}" {extra}>{s}</text>')


def p(d, c=INK, w=1.5, extra=""):
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>')


def ar(d, m="a", w=2, extra=""):
    col = {"a": INK, "r": RED, "b": BLUE, "g": GREEN}[m]
    p(d, col, w, f'marker-end="url(#{m})" {extra}')


def box(x, y, w, h, c, lines, fill="#fff"):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    for i, s in enumerate(lines):
        t(x + w / 2, y + h / 2 + 4 + 16 * (i - (len(lines) - 1) / 2), s, "middle", INK,
          'font-weight="bold"' if i == 0 else "")


import math

B = 'font-weight="bold"'
S = 'font-size="11"'
t(20, 22, "What each layer makes, and what drives it", extra=B)
rows = [("capsule", 14, "#d9d2c5", None, None, INK),
        ("glomerulosa", 44, "#dbe6ee", "aldosterone", "angiotensin II, potassium", BLUE),
        ("fasciculata", 112, "#f5ead3", "cortisol", "ACTH", OCHRE),
        ("reticularis", 40, "#ecd9d4", "androgens (DHEA)", "ACTH", RED),
        ("medulla", 74, "#dfe8d6", "adrenaline, noradrenaline", "sympathetic nerves", GREEN)]
y = 48
t(75, 41, "outside", "middle", extra=S)
for n, h, f, prod, drive, c in rows:
    o.append(f'<rect x="20" y="{y}" width="110" height="{h}" fill="{f}" stroke="{INK}"/>')
    m = y + h // 2
    if prod:
        t(75, m + 4, n, "middle")
        ar(f"M130 {m} H156", "a", 1.5)
        t(162, m, prod, c=c, extra=B)
        t(162, m + 15, "driven by " + drive, extra=S)
    y += h
t(75, y + 16, "centre of the gland", "middle", extra=S)
t(20, y + 38, "Capsule and layers from outside inwards; not to scale.", extra=S)

# right: model time courses after a stress of 10 min
X = lambda m: 400 + 2 * m
Y = lambda v: 300 - 200 * v
t(372, 22, "Two waves after a 10-minute stress (model)", extra=B)
ar("M400 300 H668", w=1.5)
ar("M400 300 V72", w=1.5)
t(392, 60, "level / its own peak")
for m in (0, 30, 60, 90, 120):
    p(f"M{X(m)} 300 v5")
    t(X(m), 318, m, "middle")
t(668, 336, "minutes from the start", "end")
t(392, 104, "1", "end")
t(392, 304, "0", "end")
o.append(f'<rect x="{X(0)}" y="{Y(1)}" width="20" height="200" fill="{INK}" opacity="0.1"/>')


def wave(on, off, half):
    """first-order loss, constant input between on and off, scaled to peak 1"""
    k, top = math.log(2) / half, 1 - math.exp(-math.log(2) / half * (off - on))
    out = []
    for m in range(0, 126, 1):
        v = 0 if m < on else (1 - math.exp(-k * (m - on))) / top if m <= off else math.exp(-k * (m - off))
        if m % 3 == 0 or m in (on, off) or m < 24:
            out.append(f"{X(m)} {Y(v):.0f}")
    return "M" + " L".join(out)


p(wave(0, 10, 2), GREEN, 2.5)
p(wave(5, 35, 60), OCHRE, 2.5, 'stroke-dasharray="8 4"')
t(428, 92, "adrenaline", c=GREEN, extra=B)
t(500, 116, "cortisol", c=OCHRE, extra=B)

o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
