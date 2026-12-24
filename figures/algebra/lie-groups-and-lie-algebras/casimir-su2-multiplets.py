"""The quadratic Casimir of SU(2) on the multiplets j = 0, 1/2, 1, 3/2, 2 (hbar = 1).

Each state |j, m> is drawn at horizontal position m and at the height of its Casimir eigenvalue
j(j+1), so each multiplet is one horizontal row. The dashed parabola is J_z^2 = m^2; the gap
above it at the edge state m = j equals j, the value of J_x^2 + J_y^2 there.
Used by content/algebra/lie-groups-and-lie-algebras/casimir-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/lie-groups-and-lie-algebras/casimir-su2-multiplets.py
"""
from fractions import Fraction as F
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
X0, SX = 250, 80             # pixel column of m = 0, pixels per unit of m
Y0, SY = 262, 36             # pixel row of value 0, pixels per unit of value
JS = [F(k, 2) for k in range(5)]
STY = [(INK, "circle"), (RED, "square"), (BLUE, "triangle"), (GREEN, "diamond"), (OCHRE, "circle")]


def px(m):
    return round(X0 + float(m) * SX)


def py(v):
    return round(Y0 - float(v) * SY)


def frac(v):
    return str(v) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def marker(kind, x, y, c):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'
    if kind == "square":
        return f'<rect x="{x - 5}" y="{y - 5}" width="10" height="10" fill="{c}"/>'
    if kind == "triangle":
        return f'<polygon points="{x},{y - 7} {x - 6},{y + 5} {x + 6},{y + 5}" fill="{c}"/>'
    return f'<polygon points="{x},{y - 7} {x - 6},{y} {x},{y + 7} {x + 6},{y}" fill="{c}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{px(-2.4)} {Y0}H{px(2.4)}M{px(-2.4)} {Y0}V{py(6.6)}"/>')
out.append('<path d="' + "".join(f"M{px(-2.4)} {py(v)}h-5" for v in range(7))
           + "".join(f"M{px(m)} {Y0}v5" for m in range(-2, 3)) + '"/>')
para = " ".join(f"{px(t / 20)},{py((t / 20) ** 2)}" for t in range(-48, 49))
out.append(f'<polyline points="{para}" stroke-dasharray="5 4"/>')
# gap at the edge state of j = 2
out.append(f'<path d="M{px(2) + 14} {py(4)}V{py(6)}M{px(2) + 10} {py(4)}h8M{px(2) + 10} {py(6)}h8" stroke="{OCHRE}" stroke-width="1.5"/>')
out.append("</g>")
for j, (c, kind) in zip(JS, STY):
    v = j * (j + 1)
    out.append(f'<path d="M{px(-j) - 10} {py(v)}H{px(j) + 10}" stroke="{c}" stroke-width="1"/>')
    m = -j
    while m <= j:
        out.append(marker(kind, px(m), py(v), c))
        m += 1
    out.append(f'<text x="{px(2.4) + 8}" y="{py(v) + 4}"><tspan font-style="italic">j</tspan> = {frac(j)}:  '
               f'<tspan font-style="italic">j</tspan>(<tspan font-style="italic">j</tspan> + 1) = {frac(v)}</text>')
out.append(f'<text x="{px(2) + 22}" y="{py(5) + 4}" fill="{OCHRE}" font-size="11">gap = <tspan font-style="italic">j</tspan></text>')
out.append('<g text-anchor="middle">')
for m in range(-2, 3):
    out.append(f'<text x="{px(m)}" y="{Y0 + 19}">{str(m).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{px(2.4) - 6}" y="{Y0 + 19}" font-style="italic">m</text>')
for v in range(7):
    out.append(f'<text x="{px(-2.4) - 9}" y="{py(v) + 4}" text-anchor="end">{v}</text>')
out.append(f'<text x="{px(-2.4) - 30}" y="16">eigenvalue (units of ħ²)</text>')
out.append(f'<path d="M{px(0.6)} 12h30" stroke="{INK}" stroke-dasharray="5 4"/>')
out.append(f'<text x="{px(0.6) + 36}" y="16">parabola: <tspan font-style="italic">J</tspan>'
           f'<tspan font-size="9" dy="3">z</tspan><tspan dy="-3">² = </tspan><tspan font-style="italic">m</tspan>²</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
