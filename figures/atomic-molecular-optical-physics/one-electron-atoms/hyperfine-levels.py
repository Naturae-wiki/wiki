"""Magnetic-dipole hyperfine splitting of two ground states with one s electron (J = 1/2).

Left: hydrogen 1s, nuclear spin I = 1/2, giving F = 1 and F = 0 (the 21 cm line).
Right: caesium-133 6s, nuclear spin I = 7/2, giving F = 4 and F = 3 (the clock transition).
Each level F lies at (A/2)[F(F+1) - I(I+1) - J(J+1)] from the unsplit level; the dots count
its 2F + 1 states, and the weighted mean of the levels (dashed line) is the unsplit energy.
Each column has its own vertical scale, set so that the splitting has the same height.
Used by content/atomic-molecular-optical-physics/one-electron-atoms/hyperfine-structure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/one-electron-atoms/hyperfine-levels.py
"""
from fractions import Fraction as Fr
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
YC = 160          # pixel row of the unsplit level
SPAN = 170        # pixel height of the splitting in each column
J = Fr(1, 2)

# name, nuclear spin, measured splitting label, x of the unsplit level, x of the F levels
SYSTEMS = [("hydrogen 1s", Fr(1, 2), "1420.406 MHz (21.1 cm)", 40, 170),
           ("caesium-133 6s", Fr(7, 2), "9192.632 MHz (3.26 cm)", 360, 490)]


def shift(f, i):
    """Energy of level F in units of the hyperfine constant A."""
    return Fr(1, 2) * (f * (f + 1) - i * (i + 1) - J * (J + 1))


def frac(q):
    """A fraction as text, with a real minus sign."""
    s = str(q.numerator) if q.denominator == 1 else f"{abs(q.numerator)}/{q.denominator}"
    if q.denominator != 1 and q < 0:
        s = "−" + s
    return s.replace("-", "−") if q.denominator == 1 else s


def coef(q):
    """Coefficient written in front of A: nothing for 1."""
    return "" if q == 1 else frac(q) + " "


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

for name, i, label, x0, x1 in SYSTEMS:
    fs = [i + J, i - J]                      # upper and lower F
    es = [shift(f, i) for f in fs]
    scale = SPAN / float(es[0] - es[1])      # pixels per unit of A
    ys = [round(YC - float(e) * scale) for e in es]
    weights = sum((2 * f + 1) * e for f, e in zip(fs, es))
    assert weights == 0                       # centre of gravity is unshifted

    out.append(f'<text x="{x0 + 50}" y="22" font-weight="bold">{name}, {it("I")} = {frac(i)}'
               f'</text>')
    # unsplit level and the fan to the F levels
    out.append(f'<path d="M{x0} {YC}h90" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<text x="{x0 + 20}" y="{YC + 18}">{it("J")} = 1/2</text>')
    for y in ys:
        out.append(f'<path d="M{x0 + 90} {YC}L{x1} {y}" stroke="{INK}" stroke-dasharray="3 3" '
                   f'fill="none"/>')
    out.append(f'<path d="M{x0 + 90} {YC}H{x1 + 100}" stroke="{OCHRE}" stroke-dasharray="7 4"/>')
    out.append(f'<text x="{x1 + 104}" y="{YC + 4}" fill="{OCHRE}" font-size="11">mean</text>')
    for f, e, y, col in zip(fs, es, ys, (RED, BLUE)):
        out.append(f'<path d="M{x1} {y}h90" stroke="{col}" stroke-width="3"/>')
        out.append(f'<text x="{x1 + 25}" y="{y - 8}" fill="{col}">'
                   f'{it("F")} = {frac(f)}</text>')
        out.append(f'<text x="{x1 - 50}" y="{y + 4}" font-size="11">'
                   f'{coef(e)}{it("A")}</text>')
        n = int(2 * f + 1)                    # one dot per state m_F
        for k in range(n):
            cx = x1 + 45 + (k - (n - 1) / 2) * 9
            if col == RED:
                out.append(f'<circle cx="{cx:.0f}" cy="{y + 9}" r="3" fill="{col}"/>')
            else:
                out.append(f'<rect x="{cx - 3:.0f}" y="{y + 6}" width="6" height="6" fill="{col}"/>')
    # transition arrow between the two F levels
    xa = x1 + 120
    out.append(f'<path d="M{xa} {ys[0] + 2}V{ys[1] - 2}M{xa - 4} {ys[1] - 10}L{xa} {ys[1] - 2}'
               f'L{xa + 4} {ys[1] - 10}M{xa - 4} {ys[0] + 10}L{xa} {ys[0] + 2}L{xa + 4} {ys[0] + 10}" '
               f'stroke="{GREEN}" stroke-width="1.5" fill="none"/>')
    out.append(f'<text x="{x0 + 40}" y="{H - 12}" fill="{GREEN}">'
               f'{coef(es[0] - es[1])}{it("A")} = {label}</text>')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
