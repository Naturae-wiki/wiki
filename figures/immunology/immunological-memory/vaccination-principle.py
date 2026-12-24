"""The principle of vaccination, and an outbreak in a highly vaccinated group.

Used by content/immunology/immunological-memory/vaccination.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immunological-memory/vaccination-principle.py
"""
from math import atan2, cos, exp, log, log10, sin
from pathlib import Path

W, H = 690, 446
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']


def text(x, y, s, anchor="start", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{round(x)}" y="{round(y)}"{a}{f}{b}>{s}</text>')


def path(d, c=INK, w=1.5, fill="none", dash=""):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{e}/>')


def arrow(x1, y1, x2, y2, c=INK, w=1.8, h=8):
    a = atan2(y2 - y1, x2 - x1)
    p = [(round(x2 - h * cos(a + s)), round(y2 - h * sin(a + s))) for s in (-0.45, 0.45)]
    path(f"M{x1} {y1}L{x2} {y2}", c, w)
    path(f"M{x2} {y2}L{p[0][0]} {p[0][1]}L{p[1][0]} {p[1][1]}Z", c, 1, c)


def box(x, y, w, h, lines, c=INK, fill="white", first_bold=False):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.6"/>')
    y0 = y + h // 2 + 4 - 15 * (len(lines) - 1) // 2
    for i, s in enumerate(lines):
        text(x + w // 2, y0 + 15 * i, s, "middle", c if first_bold and i == 0 else INK, first_bold and i == 0)


def curve(pts, c, w=2.2, dash=""):
    path("M" + "L".join(f"{round(x)} {round(y)}" for x, y in pts), c, w, "none", dash)


text(345, 18, "Principle: rehearse with the antigen, without the disease", "middle", INK, True)
STEPS = [
    (10, 118, ["vaccine", "antigen +", "danger signal"], OCHRE),
    (154, 128, ["lymph node", "clones selected,", "first response"], INK),
    (308, 150, ["what stays", "antibody, memory", "B and T cells"], BLUE),
]
for x, w, lines, c in STEPS:
    box(x, 32, w, 62, lines, c, "white", True)
arrow(128, 63, 152, 63)
arrow(282, 63, 306, 63)
box(500, 26, 180, 34, ["enough antibody: stopped"], GREEN)
box(500, 68, 180, 46, ["too little: recall needs days,", "in time if the disease is slow"], OCHRE)
arrow(458, 58, 498, 44)
arrow(458, 68, 498, 86)
path("M10 130H680", INK, 0.7, "none", "3 3")

# Worked example: 1000 children, coverage c, effectiveness ve, attack rate a in the unvaccinated
PALE = {BLUE: "#d5dfe5", RED: "#e8d8d5"}
N, C, VE, A = 1000, 0.95, 0.95, 0.9
vac, unv = N * C, N * (1 - C)
cv, cu = vac * A * (1 - VE), unv * A
text(165, 152, f"{N} children, {C:.0%} vaccinated".replace("%", " %"), "middle", INK, True)
for (n, k, y, c, name) in ((round(vac), round(cv), 192, BLUE, "vaccinated"), (round(unv), round(cu), 402, RED, "not vaccinated")):
    cols, s = 40, 7
    rows = -(-n // cols)
    x0 = 25
    text(x0, y - 7, f"{n} {name}: {k} ill ({k / n:.1%})".replace("%", " %"), "start", c, True)
    full, rest = divmod(n, cols)
    d = f"M{x0} {y}H{x0 + cols * s}V{y + full * s}"
    d += f"H{x0 + rest * s}V{y + rows * s}H{x0}Z" if rest else f"H{x0}Z"
    path(d, c, 1.2, PALE[c])
    full, rest = divmod(k, cols)
    d = f"M{x0} {y}" + (f"H{x0 + cols * s}V{y + full * s}" if full else "")
    d += f"H{x0 + rest * s}V{y + (full + 1) * s}H{x0}Z" if rest else f"H{x0}Z"
    path(d, INK, 0.8, INK)
text(25, 436, "black: ill; the areas are to scale")

# Share of cases who were vaccinated, against coverage
X0, Y0, PW, PH = 400, 398, 245, 205
text(X0 + PW // 2, 152, "Vaccinated share of all cases", "middle", INK, True)
text(X0 + PW // 2, 169, "for a vaccine of 0, 80 or 95 % effectiveness", "middle")


def share(c, ve):
    return c * (1 - ve) / (c * (1 - ve) + 1 - c)


path(f"M{X0} {Y0 - PH}V{Y0}H{X0 + PW}")
for k in (0, 25, 50, 75, 100):
    path(f"M{X0 + PW * k // 100} {Y0}v5", INK, 1)
    text(X0 + PW * k / 100, Y0 + 19, k, "middle")
    path(f"M{X0 - 5} {Y0 - PH * k // 100}h5", INK, 1)
    text(X0 - 9, Y0 - PH * k / 100 + 4, k, "end")
text(X0 + PW // 2, Y0 + 37, "children vaccinated (%)", "middle")
o.append(f'<text transform="translate({X0 - 42} {Y0 - 50}) rotate(-90)">share of cases (%)</text>')
CS = [i / 20 for i in range(18)] + [0.88, 0.91, 0.93, 0.95, 0.965, 0.98, 0.99, 1]
for ve, c, d in ((0, OCHRE, "2 4"), (0.8, RED, "8 4"), (0.95, BLUE, "")):
    curve([(X0 + PW * q, Y0 - PH * share(q, ve)) for q in CS], c, 2.4, d)
q = share(C, VE)
o.append(f'<circle cx="{round(X0 + PW * C)}" cy="{round(Y0 - PH * q)}" r="5" fill="{BLUE}"/>')
text(X0 + 82, Y0 - 90, "0 %", "end", OCHRE)
text(X0 + 160, Y0 - 62, "80 %", "end", RED)
text(X0 + 214, Y0 - 7, "95 %", "end", BLUE)
text(X0 + PW * C + 10, Y0 - PH * q + 5, f"{q:.0%}".replace("%", " %"), "start", BLUE, True)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
