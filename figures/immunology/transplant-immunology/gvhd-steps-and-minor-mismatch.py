"""Steps of acute GVHD, and how often donor and recipient differ at the minor antigen HA-1.

Used by content/immunology/transplant-immunology/graft-versus-host-disease.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/transplant-immunology/gvhd-steps-and-minor-mismatch.py
"""
from pathlib import Path

W, H = 690, 500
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


text(20, 20, "How acute disease builds up", bold=True)
steps = [("1. Damage", ["Treatment before the", "transplant injures the gut.", "Bacterial products and", "alarm signals leak out."], "#f3ead9", OCHRE),
         ("2. Activation", ["Donor T cells meet host", "MHC and peptides on", "alerted presenting cells", "and multiply."], "#dbe5ec", BLUE),
         ("3. Attack", ["T cells enter skin, gut", "and liver. They kill cells", "and release interferon", "gamma and TNF."], "#ecdcd8", RED)]
for i, (t, lines, f, c) in enumerate(steps):
    x = 20 + 230 * i
    box(x, 32, 190, 108, f, c, 6, 2)
    text(x + 95, 54, t, "middle", bold=True)
    for k, s in enumerate(lines):
        text(x + 95, 75 + 17 * k, s, "middle")
arrow(214, 86, 238, 86)
arrow(444, 86, 468, 86)
raw(f'<path d="M575 142V166H115V152" stroke="{RED}" stroke-width="2" fill="none" stroke-dasharray="6 4"/>')
raw(f'<path d="M115 144l-5 9h10z" fill="{RED}"/>')
text(345, 183, "new damage to the gut feeds the first step", "middle")

# HA-1: genotype shares H/H, H/R, R/R
G = [("H/H", 0.13), ("H/R", 0.458), ("R/R", 0.412)]
p = 0.13 + 0.458 / 2
q = 1 - p
print("p, q", p, q, "HWE", round(p * p, 3), round(2 * p * q, 3), round(q * q, 3))
unrel = 0.412 * (0.13 + 0.458)
sib = q * q - (q * (1 + q) / 2) ** 2
print("unrelated", round(unrel, 3), "sibling", round(sib, 3), "x 0.48:", round(unrel * .48, 3), round(sib * .48, 3), "implied", .116 / unrel, .064 / sib)
text(20, 222, "A minor antigen, HA-1: who can attack whom?", bold=True)
X0, Y0, S = 110, 262, 190
text(X0 + S // 2, 240, "recipient", "middle")
text(20, Y0 + 60, "donor")
y = Y0
for i, (dn, dv) in enumerate(reversed(G)):
    h = round(S * dv)
    x = X0
    for j, (rn, rv) in enumerate(G):
        w = round(S * rv)
        hit = dn == "R/R" and rn != "R/R"
        box(x, y, w, h, "#ecdcd8" if hit else "#faf6ee", INK)
        if i == 0:
            text(x + w // 2, Y0 - 6, rn, "middle")
        if hit:
            raw(f'<path d="M{x + w // 2 - 6} {y + h // 2 - 6}l12 12m0 -12l-12 12" stroke="{RED}" stroke-width="3"/>')
        x += w
    text(X0 - 8, y + h // 2 + 4, dn, "end")
    y += h
text(20, 472, "Areas are shares of unrelated pairs. Cross:")
text(20, 489, "the donor lacks H, the recipient has it.")

BX, BW = 440, 200
text(BX - 90, 262, "Pairs with this mismatch", bold=True)
for k, (n, v, c) in enumerate((("unrelated", unrel, RED), ("siblings", sib, BLUE))):
    y = 276 + 34 * k
    text(BX - 8, y + 16, n, "end")
    box(BX, y, round(BW * v / 0.3), 24, c, INK)
    text(BX + round(BW * v / 0.3) + 8, y + 16, f"{100 * v:.1f} %")
text(BX - 90, 376, "and with HLA-A*02:01 to show it (48 %)", bold=True)
for k, (n, v, c) in enumerate((("unrelated", unrel * .48, RED), ("siblings", sib * .48, BLUE))):
    y = 390 + 34 * k
    text(BX - 8, y + 16, n, "end")
    box(BX, y, round(BW * v / 0.3), 24, c, INK)
    text(BX + round(BW * v / 0.3) + 8, y + 16, f"{100 * v:.1f} %")

raw("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
