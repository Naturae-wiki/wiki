"""HLA mismatch counting, cytotoxic crossmatch, and cPRA against donor number.

Used by content/immunology/transplant-immunology/histocompatibility-matching.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/transplant-immunology/mismatches-crossmatch-and-cpra.py
"""
from math import log
from pathlib import Path

W, H = 690, 430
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


text(20, 20, "Counting mismatches", bold=True)
RECIPIENT = {"A": ["A1", "A2"], "B": ["B8", "B44"], "DR": ["DR4", "DR17"]}
DONOR = {"A": ["A2", "A3"], "B": ["B7", "B8"], "DR": ["DR4", "DR15"]}
text(170, 44, "recipient", "middle")
text(420, 44, "donor", "middle")
count = 0
for i, g in enumerate(RECIPIENT):
    y = 54 + 36 * i
    text(20, y + 20, "HLA-" + g, bold=True)
    for j in (0, 1):
        r, d = RECIPIENT[g][j], DONOR[g][j]
        new = d not in RECIPIENT[g]
        count += new
        box(105 + 68 * j, y, 60, 28, "#dbe5ec")
        text(135 + 68 * j, y + 19, r, "middle")
        box(355 + 68 * j, y, 60, 28, "#ecdcd8" if new else "#dbe5ec", RED if new else INK, 0, 3 if new else 1)
        text(385 + 68 * j, y + 19, d, "middle", bold=new)
text(510, 73, "Thick red frame: donor")
text(510, 89, "antigen that the")
text(510, 105, "recipient lacks.")
text(510, 137, f"Mismatches: {count} of 6", bold=True)

text(20, 194, "Cytotoxic crossmatch", bold=True)
for y, pos in ((206, True), (312, False)):
    box(20, y, 280, 98, "#ecdcd8" if pos else "#e6ecdd")
    cx, cy = 68, y + 48
    dash = ' stroke-dasharray="6 5"' if pos else ""
    raw(f'<circle cx="{cx}" cy="{cy}" r="24" fill="#f3ead9" stroke="{INK}" stroke-width="2"{dash}/>')
    raw(f'<circle cx="{cx}" cy="{cy}" r="11" fill="{OCHRE}"/>')
    if pos:
        for s in (-1, 1):
            x = cx + 36 * s
            raw(f'<path d="M{x + 9 * s} {cy}H{x}l{-9 * s} -8M{x} {cy}l{-9 * s} 8" stroke="{RED}" stroke-width="3" fill="none"/>')
        t = ["Positive", "Antibody of the recipient", "binds; complement makes", "holes in the donor cell."]
    else:
        t = ["Negative", "No antibody strong enough", "to use complement;", "the donor cell stays whole."]
    for k, s in enumerate(t):
        text(126, y + 25 + 19 * k, s, bold=k == 0)

X0, Y0, PW, PH, N = 380, 380, 280, 160, 100
text(340, 194, "Chance of at least one donor without DSA", bold=True)
raw(f'<path d="M{X0} {Y0 - PH}V{Y0}H{X0 + PW}" fill="none" stroke="{INK}"/>')
for p in (0, 50, 100):
    y = Y0 - PH * p // 100
    raw(f'<path d="M{X0 - 4} {y}H{X0}" stroke="{INK}"/>')
    text(X0 - 8, y + 4, f"{p} %", "end")
for n in (0, 50, 100):
    x = X0 + PW * n // N
    raw(f'<path d="M{x} {Y0}v4" stroke="{INK}"/>')
    text(x, Y0 + 18, n, "middle")
text(X0 + PW // 2, Y0 + 34, "donors offered", "middle")
for c, col, dash, lx, ly in ((0.5, GREEN, "2 4", 392, 212), (0.95, BLUE, "", 476, 258), (0.99, RED, "8 5", 540, 330)):
    pts = " ".join(f"{X0 + round(PW * n / N)},{Y0 - round(PH * (1 - c ** n))}" for n in list(range(0, 10)) + list(range(10, N + 1, 5)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    raw(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"{d}/>')
    half = log(0.5) / log(c)
    print(c, "n for 50 %:", round(half, 1), "at 100:", round(1 - c ** 100, 3), "at 20:", round(1 - c ** 20, 3))
    text(lx, ly, f"cPRA {round(100 * c)} %", c=col, bold=True)

raw("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
