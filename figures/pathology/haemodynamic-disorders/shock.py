"""Oxygen consumption against oxygen delivery with the critical point, and the pattern of the types of shock.

Model: demand 250 mL/min, greatest extraction 65 %, so consumption = min(250, 0.65 * delivery).
Delivery = cardiac output (L/min) * oxygen content (mL/L); mean pressure = output * resistance + venous pressure.
All cases are illustrative values, not patient data.
Used by content/pathology/haemodynamic-disorders/circulatory-shock.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

NEED, EMAX = 250, 0.65
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 510
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def p(d, c=INK, w=1.5, e="", f="none"):
    o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"{e}/>')


B = ' font-weight="bold"'
sx = lambda d: 60 + 560 * d / 1100
sy = lambda v: 236 - 170 * v / 300
crit = NEED / EMAX
use = lambda d: min(NEED, EMAX * d)
t(20, 20, "Oxygen used against oxygen delivered (mL per minute)", w=B)
p(f"M60 236V{sy(NEED):.0f}H{sx(crit):.0f}Z", "none", 0, f="#f0dad6")
p("M60 50V236H634", INK, 1)
for v in (0, 100, 200, 300):
    t(54, sy(v) + 4, v, "end")
for d in (0, 200, 400, 600, 800, 1000):
    t(sx(d), 252, d, "middle")
t(sx(550), 270, "oxygen delivered", "middle")
t(68, 58, "oxygen used")
p(f"M60 236L{sx(crit):.0f} {sy(NEED):.0f}H{sx(1080):.0f}", BLUE, 2.5)
p(f"M{sx(crit):.0f} 236V{sy(NEED):.0f}", INK, 1, ' stroke-dasharray="4 3"')
t(sx(crit) + 8, 226, f"critical delivery, {crit:.0f}")
t(68, 118, "oxygen debt,", c=RED)
t(68, 134, "lactate rises", c=RED)
for n, q, ca in (("A", 5, 200), ("B", 3.5, 190), ("C", 2.5, 160), ("D", 2, 140)):
    d = q * ca
    v = use(d)
    print(n, d, round(v, 1), f"extraction {v/d:.3f} missing {NEED-v:.0f}")
    o.append(f'<circle cx="{sx(d):.0f}" cy="{sy(v):.0f}" r="5" fill="{RED if d < crit else BLUE}"/>')
    side = n == "D"
    t(sx(d) + 6, sy(v) + (16 if side else -9), n, c=INK, w=B)
    if n in "AB":
        t(sx(d) + (24 if side else 0), sy(v) + (12 if side else 20), f"{100*v/d:.0f} % extracted", "start" if side else "middle")
    else:
        t(sx(d) + 18, sy(v) + (16 if side else -9), f"{100*v/d:g} %")

t(20, 304, "Pattern of each type (model values; bars to scale, dashed line = normal)", w=B)
cols = [(150, "output, L/min", 5, BLUE, 9), (285, "resistance", 18, OCHRE, 6 / 1), (420, "venous pressure", 3, GREEN, 7), (555, "mean pressure", 93, RED, 1)]
scale = {0: 9, 1: 2.5, 2: 6, 3: 0.75}
for i, (x, n, norm, c, _) in enumerate(cols):
    t(x, 328, n, c=c)
    p(f"M{x+norm*scale[i]:.0f} 336V494", INK, 1, ' stroke-dasharray="3 3"')
for r, (n, q, rs, cv) in enumerate((("Normal", 5, 18, 3), ("Hypovolaemic", 2.5, 30, 0), ("Cardiogenic", 2.5, 28, 12), ("Distributive", 8, 7, 3))):
    y = 342 + 39 * r
    m = q * rs + cv
    print(n, m)
    t(20, y + 16, n, w=B if r else "")
    for i, val in enumerate((q, rs, cv, m)):
        x, c = cols[i][0], cols[i][3]
        w = val * scale[i]
        if w:
            o.append(f'<rect x="{x}" y="{y+4}" width="{w:.0f}" height="16" fill="{c}" fill-opacity="0.45" stroke="{c}"/>')
        t(x + max(w, cols[i][2] * scale[i]) + 6, y + 17, f"{val:g}")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n")
