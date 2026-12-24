"""Inherited defects along the arms of immunity, typical infections, and decay of maternal IgG.

Used by content/immunology/immune-disorders/primary-immunodeficiencies.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/immune-disorders/defects-and-infections.py
"""
from pathlib import Path

W, H = 690, 590
INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="start", c=INK, bold=False):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    f = "" if c == INK else f' fill="{c}"'
    b = ' font-weight="bold"' if bold else ""
    o.append(f'<text x="{x}" y="{y}"{a}{f}{b}>{s}</text>')


def raw(s):
    o.append(s)


def box(x, y, w, h, fill="none", stroke=INK, rx=0, sw=1):
    r = f' rx="{rx}"' if rx else ""
    raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{r} fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def arrow(x1, y1, x2, y2, c=INK):
    """Straight arrow, horizontal or vertical."""
    raw(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="2"/>')
    if y1 == y2:
        s = 8 if x2 > x1 else -8
        raw(f'<path d="M{x2 + s} {y2}l{-s} -5v10z" fill="{c}"/>')
    else:
        s = 8 if y2 > y1 else -8
        raw(f'<path d="M{x2} {y2 + s}l-5 {-s}h10z" fill="{c}"/>')


def cell(x, y, name, f):
    raw(f'<circle cx="{x}" cy="{y}" r="25" fill="{f}" stroke="{INK}" stroke-width="1.5"/>')
    text(x, y + 4, name, "middle", bold=True)


def defect(x, y, gene, dy=-14):
    """Cross on an arrow with the gene name."""
    raw(f'<path d="M{x - 7} {y - 7}l14 14m0 -14l-14 14" stroke="{RED}" stroke-width="3.5"/>')
    if gene:
        text(x, y + dy, gene, "middle", RED, True)


text(20, 20, "Where a defect strikes, and what gets through", bold=True)
text(570, 44, "typical infections", "middle", bold=True)
cell(50, 170, "stem", "#f3ead9")
rows = [(80, "T", "#dbe5ec", "IL2RG, JAK3", ["viruses, fungi such as", "Pneumocystis, live vaccines"]),
        (170, "B", "#dbe5ec", "BTK", ["encapsulated bacteria of", "airways, ears and sinuses"]),
        (260, "Ph", "#e6ecdd", "CYBB", ["Staphylococcus aureus,", "Aspergillus; abscesses"])]
raw(f'<path d="M76 160L180 84M76 180L180 256" stroke="{INK}" stroke-width="2"/>')
raw(f'<path d="M188 80l-11 1l6 8zM188 260l-11 -1l6 -8z" fill="{INK}"/>')
arrow(78, 170, 184, 170)
for y, n, f, gene, inf in rows:
    cell(220, y, n, f)
    box(440, y - 27, 235, 54, "#faf6ee", "#b9ae9a", 6)
    text(557, y - 5, inf[0], "middle")
    text(557, y + 13, inf[1], "middle")
    arrow(250, y, 428, y)
text(338, 95, "helps and kills", "middle")
text(338, 185, "antibodies", "middle")
text(338, 282, "oxygen burst", "middle")
text(220, 300, "phagocyte", "middle")
defect(128, 122, "")
text(22, 108, "IL2RG, JAK3", c=RED, bold=True)
defect(135, 170, "BTK", -13)
defect(338, 260, "CYBB")
raw(f'<path d="M220 107V135" stroke="{INK}" stroke-width="2"/><path d="M220 143l-5 -9h10z" fill="{INK}"/>')
raw(f'<path d="M213 113l14 14m0 -14l-14 14" stroke="{RED}" stroke-width="3.5"/>')
text(236, 125, "CD40LG", c=RED, bold=True)
text(20, 330, "complement C5 to C9", bold=True)
arrow(168, 326, 428, 326)
defect(340, 326, "any of these genes", -13)
box(440, 304, 235, 40, "#faf6ee", "#b9ae9a", 6)
text(557, 329, "Neisseria", "middle")
text(20, 352, "Red cross: step that fails when the named gene does not work.")

X0, Y0, PW, PH, DAYS, HALF = 90, 540, 330, 140, 240, 21
text(20, 386, "Mother's IgG in an infant (half-life 21 days)", bold=True)
raw(f'<path d="M{X0} {Y0 - PH}V{Y0}H{X0 + PW}" fill="none" stroke="{INK}"/>')
for p in (0, 50, 100):
    y = Y0 - PH * p // 100
    raw(f'<path d="M{X0 - 4} {y}H{X0}" stroke="{INK}"/>')
    text(X0 - 8, y + 4, f"{p} %", "end")
for m in (0, 2, 4, 6, 8):
    x = X0 + round(PW * m * 30 / DAYS)
    raw(f'<path d="M{x} {Y0}v4" stroke="{INK}"/>')
    text(x, Y0 + 18, m, "middle")
text(X0 + PW // 2, Y0 + 36, "months after birth (30 days each)", "middle")
pts = " ".join(f"{X0 + round(PW * d / DAYS)},{Y0 - round(PH * 0.5 ** (d / HALF))}" for d in range(0, DAYS + 1, 6))
raw(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
for m in (1, 3, 6):
    d = 30 * m
    v = 0.5 ** (d / HALF)
    print(m, "months", round(100 * v, 2), "%")
    raw(f'<circle cx="{X0 + round(PW * d / DAYS)}" cy="{Y0 - round(PH * v)}" r="4" fill="{RED}"/>')
text(146, 486, "37 %", bold=True)
text(218, 524, "5 %", bold=True)
text(340, 528, "0.3 %", "middle", bold=True)
for k, s in enumerate(["An infant who cannot make", "antibodies is covered at first.", "The borrowed supply fades", "within months, and then the", "infections tend to begin."]):
    text(450, 430 + 18 * k, s)

raw("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
