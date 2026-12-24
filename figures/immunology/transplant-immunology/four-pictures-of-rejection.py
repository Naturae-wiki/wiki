"""Hyperacute, acute and chronic rejection in kidney tissue, and their usual timing.

Used by content/immunology/transplant-immunology/graft-rejection.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/transplant-immunology/four-pictures-of-rejection.py
"""
from math import cos, log10, pi, sin
from pathlib import Path

W, H = 690, 372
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




def ring(cx, cy, r, n, size, fill):
    """Ring of n cells around (cx, cy)."""
    for i in range(n):
        a = 2 * pi * i / n
        raw(f'<circle cx="{round(cx + r * cos(a))}" cy="{round(cy + r * sin(a))}" r="{size}" fill="{fill}" stroke="{INK}"/>')


def antibody(cx, cy, r, deg):
    """Y shape inside a vessel, arms on the wall at radius r."""
    raw(f'<path transform="translate({cx} {cy}) rotate({deg})" d="M{r - 20} 0H{r - 10}l8 -6M{r - 10} 0l8 6" '
        f'stroke="{RED}" stroke-width="2.5" fill="none"/>')


def tcell(x, y, r=9):
    raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLUE}" stroke="{INK}"/>')
    text(x, y + 4, "T", "middle", "#ffffff", True)


titles = [("Hyperacute", "antibodies made earlier"), ("Acute, by T cells", "tubule under attack"),
          ("Acute, by antibodies", "capillary inflamed"), ("Chronic", "artery wall thickened")]
CY = 122
for i, (a, b) in enumerate(titles):
    x = 10 + 170 * i
    box(x, 10, 160, 250, "#faf6ee", "#b9ae9a")
    text(x + 80, 30, a, "middle", bold=True)
    text(x + 80, 47, b, "middle")

# hyperacute: vessel with antibodies all round and a clot
cx = 90
ring(cx, CY, 52, 16, 9, "#f3ead9")
for k in range(8):
    antibody(cx, CY, 43, 45 * k)
raw(f'<path d="M{cx - 20} {CY - 6}l12 -13l16 3l13 12l-5 15l-17 9l-15 -8z" fill="{OCHRE}" stroke="{INK}"/>')
text(cx, CY + 5, "clot", "middle", "#ffffff", True)

# T cell-mediated: tubule
cx = 260
ring(cx, CY, 34, 11, 10, "#e6ecdd")
for dx, dy in ((-60, -30), (-62, 18), (-28, 56), (24, 58), (58, 30), (60, -22), (20, -58)):
    tcell(cx + dx, CY + dy)
for dx, dy in ((-34, 0), (18, 30), (22, -27)):
    tcell(cx + dx, CY + dy, 8)

# antibody-mediated: capillary with C4d and cells in the lumen
cx = 430
raw(f'<circle cx="{cx}" cy="{CY}" r="42" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="7 5"/>')
ring(cx, CY, 53, 16, 9, "#f3ead9")
for k in range(6):
    antibody(cx, CY, 42, 60 * k + 30)
for dx, dy in ((-10, -8), (11, -3), (-2, 12)):
    raw(f'<circle cx="{cx + dx}" cy="{CY + dy}" r="9" fill="#dbe5ec" stroke="{INK}"/>')
    raw(f'<circle cx="{cx + dx}" cy="{CY + dy}" r="4" fill="{INK}"/>')

# chronic: artery
cx = 600
raw(f'<circle cx="{cx}" cy="{CY}" r="60" fill="#d9a79c" stroke="{INK}"/>')
raw(f'<circle cx="{cx}" cy="{CY}" r="44" fill="#ecdcb8" stroke="{INK}" stroke-dasharray="4 3"/>')
raw(f'<circle cx="{cx}" cy="{CY}" r="21" fill="#ffffff" stroke="{INK}"/>')
text(cx, CY - 27, "scar", "middle")
text(cx, CY + 4, "blood", "middle")

notes = [("Y shapes: antibodies.", "Complement and clots", "close the vessels."),
         ("T cells crowd between", "the tubules and enter", "their walls (tubulitis)."),
         ("Green dashes: C4d.", "White cells collect in", "the small vessels."),
         ("Scar tissue grows inside", "the vessel wall; the", "blood's path narrows.")]
for i, n in enumerate(notes):
    for k, s in enumerate(n):
        text(18 + 170 * i, 212 + 17 * k, s)

# time axis, logarithmic, in days
X0, X1, Y = 30, 670, 352
LO, HI = log10(1 / 1440), log10(3652)


def px(days):
    return round(X0 + (X1 - X0) * (log10(days) - LO) / (HI - LO))


text(10, 286, "Usual time after blood flow is restored (logarithmic scale)", bold=True)
for a, b, c, f, name in ((3 / 1440, 1, RED, "#ecdcd8", "hyperacute"), (7, 365, BLUE, "#dbe5ec", "acute"), (400, 3652, OCHRE, "#f3ead9", "chronic")):
    box(px(a), 298, px(b) - px(a), 30, f, c, 0, 2)
    text((px(a) + px(b)) // 2, 318, name, "middle", bold=True)
raw(f'<path d="M{X0} {Y - 12}H{X1}" stroke="{INK}"/>')
for d, s in ((1 / 1440, "1 min"), (1 / 24, "1 hour"), (1, "1 day"), (7, "1 week"), (30, "1 month"), (365, "1 year"), (3652, "10 years")):
    raw(f'<path d="M{px(d)} {Y - 12}v6" stroke="{INK}"/>')
    text(px(d), Y + 9, s, "end" if d > 3000 else "middle")

raw("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
