"""Punnett squares for autosomal dominant, autosomal recessive and X-linked recessive inheritance.

Each parent passes one of its two alleles with probability 1/2, so the four cells of a square are
equally likely. The script builds the offspring of each cross, classifies each child as affected,
carrier or unaffected, and prints the fractions under the square.
Used by content/pathology/genetic-and-developmental-disease/mendelian-disorders.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/pathology/genetic-and-developmental-disease/mendelian-inheritance-patterns.py
"""
from fractions import Fraction
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 740, 330
CELL_W, CELL_H = 72, 62

# Alleles: "D"/"d" disease/normal for the dominant cross, "A"/"a" normal/disease otherwise.
# An X-linked allele is written "X" + allele, the Y chromosome "Y".
CROSSES = [
    dict(title="Autosomal dominant", color=RED, kind="AD",
         mother=("D", "d"), father=("d", "d"), parents="affected × unaffected"),
    dict(title="Autosomal recessive", color=BLUE, kind="AR",
         mother=("A", "a"), father=("A", "a"), parents="carrier × carrier"),
    dict(title="X-linked recessive", color=GREEN, kind="XR",
         mother=("XA", "Xa"), father=("XA", "Y"), parents="carrier mother × unaffected father"),
]


def status(kind, g):
    """Return (state, sex) for a child genotype g, a pair of alleles (mother's, father's)."""
    if kind == "AD":
        return ("affected" if "D" in g else "unaffected"), None
    if kind == "AR":
        n = g.count("a")
        return ["unaffected", "carrier", "affected"][n], None
    male = "Y" in g
    xs = [a for a in g if a != "Y"]
    bad = sum(a == "Xa" for a in xs)
    if male:
        return ("affected" if bad else "unaffected"), "m"
    return ["unaffected", "carrier", "affected"][bad], "f"


def label(a):
    """Allele as SVG text, with X-linked alleles as superscripts."""
    if a.startswith("X"):
        return "X" + {"A": "ᴬ", "a": "ᵃ"}[a[1]]
    return a


def symbol(x, y, sex, state, color):
    fill = color if state == "affected" else "#ffffff"
    common = f'fill="{fill}" stroke="{color}" stroke-width="2"'
    if sex == "m":
        s = f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" {common}/>'
    elif sex == "f":
        s = f'<circle cx="{x}" cy="{y}" r="10" {common}/>'
    else:  # sex not relevant: diamond
        s = f'<path d="M{x} {y - 11}L{x + 11} {y}L{x} {y + 11}L{x - 11} {y}z" {common}/>'
    if state == "carrier":
        s += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{color}"/>'
    return s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

for k, c in enumerate(CROSSES):
    x0 = 18 + 236 * k            # left edge of the grid area
    gx, gy = x0 + 40, 84          # top-left of the 2 x 2 grid
    cx = gx + CELL_W              # centre column of the grid
    out.append(f'<text x="{cx}" y="22" text-anchor="middle" font-weight="bold" fill="{c["color"]}">'
               f'{c["title"]}</text>')
    out.append(f'<text x="{cx}" y="40" text-anchor="middle" font-size="11">{c["parents"]}</text>')
    out.append(f'<text x="{cx}" y="62" text-anchor="middle" font-size="11">father’s gametes</text>')
    out.append(f'<text transform="translate({x0 + 4} {gy + CELL_H}) rotate(-90)" text-anchor="middle" '
               f'font-size="11">mother’s gametes</text>')
    counts = {"affected": Fraction(0), "carrier": Fraction(0), "unaffected": Fraction(0)}
    by_sex = {"m": {}, "f": {}}
    for j, fa in enumerate(c["father"]):
        out.append(f'<text x="{gx + CELL_W * j + CELL_W // 2}" y="{gy - 6}" text-anchor="middle">{label(fa)}</text>')
    for i, mo in enumerate(c["mother"]):
        out.append(f'<text x="{gx - 8}" y="{gy + CELL_H * i + CELL_H // 2 + 4}" text-anchor="end">{label(mo)}</text>')
        for j, fa in enumerate(c["father"]):
            x, y = gx + CELL_W * j, gy + CELL_H * i
            st, sex = status(c["kind"], (mo, fa))
            counts[st] += Fraction(1, 4)
            if sex:
                by_sex[sex][st] = by_sex[sex].get(st, 0) + 1
            out.append(f'<rect x="{x}" y="{y}" width="{CELL_W}" height="{CELL_H}" fill="none" stroke="{INK}"/>')
            out.append(symbol(x + CELL_W // 2, y + 22, sex, st, c["color"]))
            geno = label(mo) + label(fa)
            out.append(f'<text x="{x + CELL_W // 2}" y="{y + 52}" text-anchor="middle" font-size="11">{geno}</text>')
    ty = gy + 2 * CELL_H + 22
    if c["kind"] == "XR":
        def share(d):
            n = sum(d.values())
            return ", ".join(f"{Fraction(v, n)} {s}" for s, v in d.items())
        lines = [f"sons: {share(by_sex['m'])}", f"daughters: {share(by_sex['f'])}"]
    else:
        lines = [", ".join(f"{v} {s}" for s, v in counts.items() if v)]
    for n, s in enumerate(lines):
        out.append(f'<text x="{cx}" y="{ty + 16 * n}" text-anchor="middle" font-size="11">{s}</text>')

# Legend.
ly = H - 22
items = [("d", "affected", "affected"), ("d", "carrier", "carrier (one faulty copy, healthy)"),
         ("d", "unaffected", "no faulty copy")]
for x, (sex, st, text) in zip((120, 250, 540), items):
    out.append(symbol(x, ly, None, st, INK))
    out.append(f'<text x="{x + 18}" y="{ly + 4}">{text}</text>')
out.append(f'<text x="{W // 2}" y="{ly - 26}" text-anchor="middle">disease alleles: D, a, Xᵃ.   '
           f'Shape: ◇ either sex, □ male, ○ female</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
