"""Superposition of gravitational fields: vector sum at a point, and the Earth-Moon line.
Used by content/mechanics/gravitation-and-central-forces/gravitational-field.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/field-vector-addition.py
"""
from math import hypot, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    tip = [(x1, y1), (bx - 4 * uy, by + 4 * ux), (bx + 4 * uy, by - 4 * ux)]
    return line([(x0, y0), (bx, by)], color, width, dash) + line(tip, color, 1, "", color, True)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

# --- Left: masses 2 and 1 (solar masses) at (0, 0) and (8, 0) AU, field at P = (8, 6) AU ---
S = 27                      # pixels per AU
OX, OY = 40, 262


def q(x, y):
    return OX + S * x, OY - S * y


BODIES = [(2, 0, 0), (1, 8, 0)]
PX, PY = 8, 6
fields = []
for m, x, y in BODIES:
    d = hypot(x - PX, y - PY)
    fields.append((m / d**2 * (x - PX) / d, m / d**2 * (y - PY) / d))
K = 95 / hypot(*fields[1])  # pixels per unit of field
p0 = q(PX, PY)
tips = [(p0[0] + K * gx, p0[1] - K * gy) for gx, gy in fields]
total = (p0[0] + K * sum(f[0] for f in fields), p0[1] - K * sum(f[1] for f in fields))
out.append(line([q(0, 0), q(8, 0), q(8, 6), q(0, 0)], width=0.8, dash="2 4"))
out.append(line([tips[0], total, tips[1]], width=1, dash="4 3"))
out.append(arrow(*p0, *tips[0], BLUE, 2.2))
out.append(arrow(*p0, *tips[1], GREEN, 2.2))
out.append(arrow(*p0, *total, RED, 3.2))
for (m, x, y), r in zip(BODIES, (15, 11)):
    c = q(x, y)
    out.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="{INK}"/>')
    out.append(text(c[0], c[1] + 30, f"{m} {it('M')}☉", anchor="middle"))
out.append(f'<circle cx="{p0[0]}" cy="{p0[1]}" r="4" fill="{INK}"/>')
out.append(text(p0[0] + 9, p0[1] - 5, it("P")))
out.append(text(tips[0][0] - 8, tips[0][1] - 6, f"{it('g')}₁", BLUE, "end"))
out.append(text(tips[1][0] + 9, tips[1][1] + 2, f"{it('g')}₂", GREEN))
out.append(text(total[0] - 8, total[1] + 12, f"{it('g')} = {it('g')}₁ + {it('g')}₂", RED, "end"))
out.append(text((OX + p0[0]) / 2, OY + 16, "8 AU", anchor="middle"))
out.append(text(p0[0] + 9, OY - 34, "6 AU"))
out.append(text(OX + 58, OY - 62, "10 AU", anchor="end"))

# --- Right: strengths of the two fields along the Earth-Moon line ---
GM_E, GM_M, D = 3.986e14, 6.674e-11 * 7.342e22, 3.844e8


def rx(f):
    return 376 + f * 268


def ry(g):
    """10^-4 to 10^0 m/s^2, logarithmic."""
    return 272 - (log10(g) + 4) / 4 * 244


out.append(line([(rx(0), 28), (rx(0), 272), (rx(1), 272)], width=1))
for f in (0, 0.2, 0.4, 0.6, 0.8, 1):
    out.append(line([(rx(f), 272), (rx(f), 277)], width=1))
    out.append(text(rx(f), 291, f"{f:g}", anchor="middle"))
for k in range(-4, 1):
    out.append(line([(rx(0), ry(10**k)), (rx(0) - 5, ry(10**k))], width=1))
    sup = str(k).translate(str.maketrans("-01234", "⁻⁰¹²³⁴"))
    out.append(text(rx(0) - 8, ry(10**k) + 4, "1" if k == 0 else f"10{sup}", anchor="end"))
earth = [(rx(f), ry(GM_E / (f * D) ** 2)) for f in [0.053 + i * 0.947 / 40 for i in range(41)]]
moon = [(rx(1 - f), ry(GM_M / (f * D) ** 2)) for f in [0.0058 * (1 / 0.0058) ** (i / 40) for i in range(41)] if GM_M / (f * D) ** 2 >= 1e-4]
out.append(line(earth, BLUE, 2.2))
out.append(line(moon, GREEN, 2.2, "7 4"))
ratio = (GM_E / GM_M) ** 0.5
null = ratio / (1 + ratio)
g0 = GM_E / (null * D) ** 2
out.append(line([(rx(null), ry(g0)), (rx(null), 272)], RED, 1.2, "3 3"))
out.append(f'<circle cx="{rx(null):.1f}" cy="{ry(g0):.1f}" r="5" fill="{RED}"/>')
out.append(text(rx(0.72), ry(0.0008), f"equal and opposite at {null:.2f}", RED, "end"))
out.append(text(rx(0.24), ry(0.07), "Earth's field", BLUE))
out.append(text(rx(0.945), ry(0.03), "Moon's field", GREEN, "end"))
out.append(text(rx(0.5), 316, "fraction of the way from Earth to Moon", anchor="middle"))
out.append(text(rx(0) - 40, 14, "field strength (N/kg)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
