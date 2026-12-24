"""Nondisjunction of one chromosome pair in meiosis I (top) and in meiosis II (bottom).

One homologue is drawn filled (red), the other as a dashed outline (blue), so the two are told
apart without colour. A replicated chromosome is two sister chromatids joined at the centromere.
For each gamete the script counts the copies of this chromosome it carries and, from that, how
many copies a zygote has after fertilisation by a normal gamete (one copy): 3 is a trisomy,
1 a monosomy, 2 normal.
Used by content/pathology/genetic-and-developmental-disease/chromosomal-disorders.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/genetic-and-developmental-disease/nondisjunction.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 700, 450
ROW_Y = (125, 330)                 # centre row of each scenario
X_PARENT, X_MI, X_GAM = 70, 215, 370
X_LABEL = 420

# Contents: lists of (homologue, replicated?)
#   "A" = red filled homologue, "B" = blue dashed homologue
SCENARIOS = [
    ("Error in meiosis I: homologues fail to separate",
     [[("A", True), ("B", True)], []],
     [[("A", False), ("B", False)], [("A", False), ("B", False)], [], []]),
    ("Error in meiosis II: sister chromatids fail to separate",
     [[("A", True)], [("B", True)]],
     [[("A", False), ("A", False)], [], [("B", False)], [("B", False)]]),
]


def chromatid(x, y, kind):
    """One chromatid, 26 px tall, centred at (x, y)."""
    if kind == "A":
        return f'<rect x="{x - 4}" y="{y - 13}" width="8" height="26" rx="4" fill="{RED}"/>'
    return (f'<rect x="{x - 4}" y="{y - 13}" width="8" height="26" rx="4" fill="white" '
            f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="3 2"/>')


def chromosome(x, y, kind, replicated):
    if not replicated:
        return chromatid(x, y, kind)
    s = chromatid(x - 5, y, kind) + chromatid(x + 5, y, kind)
    return s + f'<circle cx="{x}" cy="{y}" r="3" fill="{INK}"/>'


def cell(x, y, r, contents):
    out = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f6f1ea" stroke="{INK}" stroke-width="1.5"/>']
    n = len(contents)
    step = 22 if contents and contents[0][1] else 13
    for i, (kind, rep) in enumerate(contents):
        cx = round(x + (i - (n - 1) / 2) * step)
        out.append(chromosome(cx, y, kind, rep))
    return "".join(out)


def arrow(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1.3" '
            f'marker-end="url(#ah)"/>')


def text(x, y, s, size=13, anchor="start", weight="normal", color=INK):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{color}">{s}</text>')


RESULT = {3: ("n + 1", "trisomy (3 copies)", RED), 1: ("n − 1", "monosomy (1 copy)", BLUE),
          2: ("n", "normal (2 copies)", GREEN)}

parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
         f'viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
         f'markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>',
         text(X_PARENT, 22, "Meiotic cell", 12, "middle"),
         text(X_MI, 22, "After meiosis I", 12, "middle"),
         text(X_GAM, 22, "Gametes", 12, "middle"),
         text(X_LABEL + 10, 22, "Zygote after fertilisation by a normal gamete", 12)]

for (title, mi, gametes), y in zip(SCENARIOS, ROW_Y):
    parts.append(text(20, y - 78, title, 13, weight="bold"))
    parts.append(cell(X_PARENT, y, 36, [("A", True), ("B", True)]))
    mi_y = (y - 40, y + 40)
    for cy, cont in zip(mi_y, mi):
        parts.append(cell(X_MI, cy, 28, cont))
        parts.append(arrow(X_PARENT + 38, y + (cy - y) * 0.35, X_MI - 31, cy))
    gam_y = [y - 60, y - 20, y + 20, y + 60]
    for k, (gy, cont) in enumerate(zip(gam_y, gametes)):
        src = mi_y[k // 2]
        parts.append(cell(X_GAM, gy, 17, cont))
        parts.append(arrow(X_MI + 29, src + (gy - src) * 0.3, X_GAM - 20, gy))
        copies = len(cont) + 1                 # plus the one copy from the normal gamete
        gam_label, zyg, col = RESULT[copies]
        parts.append(text(X_LABEL - 25 + 30, gy + 4, gam_label, 12, "start", "bold", col))
        parts.append(text(X_LABEL + 50, gy + 4, "→ " + zyg, 12, "start", "normal", col))

# legend
parts.append(chromatid(40, H - 18, "A") + text(52, H - 13, "one homologue", 12))
parts.append(chromatid(170, H - 18, "B") + text(182, H - 13, "the other homologue", 12))
parts.append(chromosome(330, H - 18, "A", True) + text(346, H - 13,
             "replicated chromosome (two sister chromatids)", 12))
parts.append("</svg>")

out = Path(__file__).with_suffix(".svg")
out.write_text("".join(parts) + "\n")
print(out, out.stat().st_size, "bytes")
