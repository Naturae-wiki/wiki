"""Body fluid compartments to scale, and their response to four changes of water and salt.

Two well-mixed compartments separated by a membrane that lets only water through: the effective
solute of the cells is fixed, that of the extracellular fluid changes with what is gained or lost,
and water moves until both have the same osmolarity.
Used by content/physiology/renal-physiology/body-fluid-compartments.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 540
ICF, ECF, C0 = 28.0, 14.0, 290.0
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     '<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
     f'<path d="M0 0 L8 4 L0 8 Z" fill="{INK}"/></marker></defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
B = ' font-weight="bold"'


def t(x, y, s, a="start", c=INK, w=""):
    o.append(f'<text x="{round(x)}" y="{round(y)}" text-anchor="{a}" fill="{c}"{w}>{s}</text>')


def box(x, y, w, h, f, c=INK, sw=1.4, e=""):
    o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{f}" stroke="{c}" stroke-width="{sw}"{e}/>')


# ---- top: 42 L to scale
t(20, 20, "42 L of water in a model adult (widths to scale)", w=B)
k = 640 / 42
x0, y0, h = 20, 32, 150
box(x0, y0, 28 * k, h, "#dbe6ec", BLUE)
box(x0 + 28 * k, y0, 10.5 * k, h, "#f3ead9", OCHRE)
box(x0 + 38.5 * k, y0, 3.5 * k, h, "#f1dcd7", RED)
c1, c2, c3 = x0 + 14 * k, x0 + 33.25 * k, x0 + 40.25 * k
t(c1, 54, "Inside cells: 28 L", "middle", BLUE, B)
t(c2, 54, "Interstitial: 10.5 L", "middle", OCHRE, B)
t(c3, 54, "Plasma", "middle", RED, B)
t(c3, 70, "3.5 L", "middle", RED, B)
for x, rows in ((c1, ("K⁺ about 140 mmol/L", "Na⁺ about 12 mmol/L", "phosphates, proteins")),
                (c2, ("Na⁺ about 145", "K⁺ about 4", "Cl⁻, HCO₃⁻")), (c3, ("ions as", "at left,", "protein"))):
    for i, s in enumerate(rows):
        t(x, 98 + 18 * i, s, "middle")
t(c1, 170, "290 mOsm/L", "middle")
t(c2, 170, "290 mOsm/L", "middle")
t(x0 + 28 * k + 6, 199, "cell membrane: water crosses, ions hardly ↑", "end")
t(x0 + 38.5 * k + 6, 199, "wall: all but proteins ↑", "end")

# ---- bottom: gains and losses of 3 L
t(20, 230, "Gain or lose 3 L (dashed: before)", w=B)
t(20, 247, "Width of a box = volume, height = osmolarity (scale starts at 200 mOsm/L)")
cases = [("Gain of pure water", 3, 0), ("Gain of isotonic salt water", 3, 3 * C0),
         ("Loss of pure water", -3, 0), ("Loss of isotonic salt water", -3, -3 * C0)]
kk = 5.6
hy = lambda c: 0.72 * (c - 200)
for i, (name, dw, ds) in enumerate(cases):
    xl, yb = 20 + 340 * (i % 2), (370, 500)[i // 2]
    n_i, n_e = ICF * C0, ECF * C0 + ds
    c = (n_i + n_e) / (ICF + ECF + dw)
    vi, ve = n_i / c, n_e / c
    m = xl + 172                                  # position of the cell membrane
    box(m - kk * vi, yb - hy(c), kk * vi, hy(c), "#dbe6ec", BLUE)
    box(m, yb - hy(c), kk * ve, hy(c), "#f3ead9", OCHRE)
    box(m - kk * ICF, yb - hy(C0), kk * (ICF + ECF), hy(C0), "none", INK, 1.2, ' stroke-dasharray="4 3"')
    t(xl, yb - 92, name, w=B)
    t(m - kk * ICF / 2, yb - 38, f"cells {vi:.0f} L", "middle", BLUE)
    t(m + 6, yb - 38, f"out {ve:.0f} L", "start", OCHRE)
    t(xl + 86, yb - 12, f"{c:.0f} mOsm/L", "middle")
    if ds == 0:
        a, b = (m + 14, m - 18) if dw > 0 else (m - 14, m + 18)
        o.append(f'<path d="M{a:.0f} {yb-22}H{b:.0f}" stroke="{INK}" stroke-width="2" marker-end="url(#a)"/>')
    print(name, round(c, 1), round(vi, 2), round(ve, 2), "plasma", round(ve / 4, 2))
t(20, 528, "Arrow: water crosses the cell membrane. With isotonic changes none crosses.")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
