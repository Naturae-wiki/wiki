"""Left: two hard spheres of diameter d; the centre of one cannot enter a sphere of radius d around the
other. Right: pressure of carbon dioxide at 320 K against molar volume: ideal gas, with the
excluded volume b only, and with both corrections (a = 0.364 Pa m6/mol2, b = 4.27e-5 m3/mol).
Used by content/thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/thermodynamic-phase-transitions/van-der-waals-two-corrections.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def curve(points, color=INK, width=2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """Straight arrow with a filled head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 3.5 * v:.1f} {by + 3.5 * u:.1f}'
               f'L{bx + 3.5 * v:.1f} {by - 3.5 * u:.1f}Z" fill="{color}"/>')


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def vtext(x, y, s):
    """Text turned a quarter turn, for vertical axes."""
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


# --- Left: excluded volume of a pair ---
cx, cy, r = 128, 158, 44
out.append(f'<circle cx="{cx}" cy="{cy}" r="{2 * r}" fill="{RED}" fill-opacity="0.1" stroke="{RED}" '
           f'stroke-width="1.5" stroke-dasharray="6 4"/>')
x2, y2 = cx + 2 * r * 0.8, cy - 2 * r * 0.6
for x, y in ((cx, cy), (x2, y2)):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLUE}" fill-opacity="0.3" stroke="{BLUE}" '
               f'stroke-width="1.5"/>')
    dot(x, y, 3)
path(f"M{cx} {cy}L{x2:.1f} {y2:.1f}", INK, 1.5)
text(cx + 15, cy - 20, it("d"), "middle")
text(cx, 270, "forbidden to the second centre:", "middle", RED)
text(cx, 287, f'a sphere of radius {it("d")}', "middle", RED)

# --- Right: the two corrections ---
R, T, A, B = 8.314462618, 320.0, 0.364, 4.27e-5
X0, X1, Y0, Y1 = 322, 640, 262, 24


def px(v):
    """Molar volume in m3/mol."""
    return X0 + (v * 1e4 - 0.5) / 5.5 * (X1 - X0)


def py(p):
    """Pressure in bar."""
    return Y0 - p / 300 * (Y0 - Y1)


def ideal(v):
    return R * T / v / 1e5


def hard(v):
    return R * T / (v - B) / 1e5


def full(v):
    return hard(v) - A / v**2 / 1e5


path(f"M{X0} {Y1}V{Y0}H{X1}" + "".join(f"M{px(v / 1e4):.1f} {Y0}v4" for v in range(1, 7))
     + "".join(f"M{X0} {py(p):.1f}h-4" for p in (0, 100, 200, 300)))
for fn, color, dash in ((ideal, INK, "2 3"), (hard, RED, "8 4"), (full, BLUE, "")):
    vs = [6e-5 * 10 ** (i / 60) for i in range(61)]
    vs = [v for v in vs if fn(v) <= 300]
    curve([(px(v), py(fn(v))) for v in vs], color, 2.2, dash)
v = 2e-4
arrow(px(v), py(hard(v)), px(v), py(full(v)), GREEN, 2)
for fn, color in ((hard, RED), (ideal, INK), (full, BLUE)):
    dot(px(v), py(fn(v)), 4, color)
text(px(v), py(48), f'attraction: −{it("a")}/{it("v")}²', "middle", GREEN)
for y, color, dash, s in ((40, RED, "8 4", f'{it("RT")}/({it("v")} − {it("b")}), size only'),
                          (58, INK, "2 3", f'{it("RT")}/{it("v")}, ideal gas'),
                          (76, BLUE, "", "van der Waals, both")):
    path(f"M462 {y - 4}h28", color, 2.2, dash)
    text(497, y, s, "start", color)
for k in range(1, 7):
    text(px(k / 1e4), Y0 + 17, k, "middle")
for p in (0, 100, 200, 300):
    text(X0 - 8, py(p) + 4, p, "end")
text((X0 + X1) / 2, Y0 + 38, f'molar volume {it("v")} (10⁻⁴ m³/mol)', "middle")
vtext(284, 143, f'pressure {it("p")} (bar)')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
