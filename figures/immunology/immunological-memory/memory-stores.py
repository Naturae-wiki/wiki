"""The three stores of immunological memory, and decay curves for measured half-lives.

Used by content/immunology/immunological-memory/immunological-memory.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immunological-memory/memory-stores.py
"""
from math import atan2, cos, exp, log, log10, sin
from pathlib import Path

W, H = 690, 366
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


# Left: three stores of memory and what each does on return of the microbe
text(170, 18, "Three stores left by one response", "middle", INK, True)
box(95, 30, 150, 36, ["activated B and T cells"], INK, "#f3ead9")
ROWS = [
    (96, BLUE, "long-lived plasma cells", "bone marrow", "antibody is there already"),
    (188, GREEN, "memory B cells", "lymphoid organs, blood", "new plasma cells in days"),
    (280, RED, "memory T cells", "blood, lymph nodes, tissues", "help, cytokines, killing"),
]
path("M95 48H22V312", INK, 1.5)
for y, c, name, place, job in ROWS:
    arrow(22, y + 32, 40, y + 32)
    box(42, y, 268, 66, [name, "home: " + place, "on return: " + job], c, "white", True)

# Right: what is left of a store after t years, for a constant half-life
X0, Y0, PW, PH, TMAX = 385, 316, 245, 250, 60
text(X0 + PW // 2, 18, "Share left if the half-life is constant", "middle", INK, True)


def px(t):
    return X0 + PW * t / TMAX


def py(s):
    return Y0 - PH * s


path(f"M{X0} {Y0 - PH}V{Y0}H{X0 + PW}")
for t in range(0, 61, 20):
    path(f"M{round(px(t))} {Y0}v5", INK, 1)
    text(px(t), Y0 + 19, t, "middle")
for s in (0, 0.5, 1):
    path(f"M{X0 - 5} {round(py(s))}h5", INK, 1)
    text(X0 - 9, py(s) + 4, f"{round(100 * s)} %", "end")
text(X0 + PW // 2, Y0 + 37, "years", "middle")
CURVES = [(200, BLUE, ""), (50, GREEN, "9 4"), (11, RED, "3 3")]  # half-life in years
for th, c, d in CURVES:
    curve([(px(t), py(0.5 ** (t / th))) for t in range(0, 61, 3)], c, 2.4, d)
curve([(px(0), py(1)), (px(0.06), py(0.5)), (px(0.4), py(0.01)), (px(3), py(0))], OCHRE, 3.2)
# band for T cells, 8 to 15 years
up = [(px(t), py(0.5 ** (t / 15))) for t in range(0, 61, 4)]
lo = [(px(t), py(0.5 ** (t / 8))) for t in range(60, -1, -4)]
o.insert(1, f'<path d="M{"L".join(f"{round(x)} {round(y)}" for x, y in up + lo)}Z" fill="{RED}" fill-opacity="0.15"/>')
text(px(22), py(0.98), "measles antibody, 200 y or more", "start", BLUE)
text(px(29), py(0.735), "varicella antibody, 50 y", "start", GREEN)
text(px(20), py(0.42), "tetanus antibody, 11 y", "start", RED)
text(px(20), py(0.355), "shaded: smallpox T cells, 8 to 15 y", "start", RED)
path(f"M{round(px(19))} {round(py(0.41))}L{round(px(15))} {round(py(0.40))}", RED, 1)
text(px(37), py(0.28), "one batch of IgG,", "start", OCHRE)
text(px(37), py(0.22), "21 days", "start", OCHRE)
path(f"M{round(px(36))} {round(py(0.24))}L{round(px(1.5))} {round(py(0.03))}", OCHRE, 1)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
