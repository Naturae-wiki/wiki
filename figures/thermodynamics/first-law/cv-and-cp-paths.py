"""Why C_p exceeds C_V by R.

Left: one mole of ideal gas warmed from 300 to 400 K at constant volume and at constant pressure.
Both paths end on the same isotherm; the area under the second is the extra heat R dT = 831 J.
Right: molar heat capacities near room temperature in units of R (CO2: C_p = 37.1 J/(mol K)).
Used by content/thermodynamics/first-law/specific-heats-of-gases.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/cv-and-cp-paths.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", fill="none", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


def curve(points, *style, **kw):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style, **kw)


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def head(x, y, dx, dy, color=INK, size=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    a = atan2(dy, dx)
    pts = " ".join(f"{x - size * cos(a + s):.1f},{y - size * sin(a + s):.1f}" for s in (-0.42, 0.42))
    out.append(f'<polygon points="{x:.1f},{y:.1f} {pts}" fill="{color}"/>')


def dot(x, y, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>')


def hatch(name, color, angle):
    """Define a hatching pattern, used as fill="url(#name)"."""
    out.append(f'<pattern id="{name}" width="6" height="6" patternUnits="userSpaceOnUse" '
               f'patternTransform="rotate({angle})"><rect width="6" height="6" fill="#fff"/>'
               f'<path d="M0 0V6" stroke="{color}" stroke-width="2"/></pattern>')


def axes(x0, x1, y0, y1, xticks, yticks):
    """Axes with the corner at (x0, y0); ticks are (pixel, label) pairs."""
    path(f"M{x0} {y1}V{y0}H{x1}" + "".join(f"M{x:.1f} {y0}v4" for x, _ in xticks)
         + "".join(f"M{x0} {y:.1f}h-4" for y in (t[0] for t in yticks)))
    for x, s in xticks:
        text(x, y0 + 17, s, "middle")
    for y, s in yticks:
        text(x0 - 8, y + 4, s, "end")


BOLD = ' font-weight="bold"'
RG = 8.314
T1, T2 = 300, 400
V1 = RG * T1 / 100                  # litres at 100 kPa
V2 = RG * T2 / 100
L, R, T, B = 60, 318, 44, 255


def px(v):
    return L + v / 48 * (R - L)


def py(p):
    return B - p / 165 * (B - T)


hatch("w", OCHRE, 45)
text((L + R) / 2, 18, "One mole warmed by 100 K", "middle", extra=BOLD)
path(f"M{px(V1):.1f} {py(100):.1f}H{px(V2):.1f}V{B}H{px(V1):.1f}z", "none", 0, fill="url(#w)")
axes(L, R, B, T, [(px(v), v) for v in (0, 20, 40)], [(py(p), p) for p in (0, 50, 100, 150)])
text((L + R) / 2, B + 36, f'volume {it("V")} (L)', "middle")
vtext(18, (T + B) / 2, f'pressure {it("p")} (kPa)')
for t, dash in ((T1, "2 3"), (T2, "7 3")):
    v0 = RG * t / 158
    pts = [v0 + (46 - v0) * i / 24 for i in range(25)]
    curve([(px(v), py(RG * t / v)) for v in pts], INK, 1, dash)
path(f"M{px(V1):.1f} {py(100):.1f}V{py(RG * T2 / V1):.1f}", BLUE, 2.5)
path(f"M{px(V1):.1f} {py(100):.1f}H{px(V2):.1f}", RED, 2.5)
head(px(V1), py(RG * T2 / V1), 0, -1, BLUE, 10)
head(px(V2), py(100), 1, 0, RED, 10)
dot(px(V1), py(100))
text(px(27.5), py(RG * T2 / 27.5) - 11, f'constant {it("V")}: {1.5 * RG * 100:.0f} J', color=BLUE)
text(px(35), py(100) - 7, f'constant {it("p")}: {2.5 * RG * 100:.0f} J', color=RED, anchor="start")
text(px(19.3), py(RG * T1 / 19.3) + 14, "300 K", "end")
text(px(41), py(RG * T2 / 41) + 26, "400 K", "start")
xw = px((V1 + V2) / 2)
out.append(f'<rect x="{xw - 20:.1f}" y="{py(48) - 14:.1f}" width="40" height="34" fill="#fff"/>')
text(xw, py(48), "work", "middle")
text(xw, py(48) + 15, f"{RG * 100:.0f} J", "middle")

L2, R2 = 424, 650


def cy(c):
    return B - c / 5 * (B - T)


text((L2 + R2) / 2 - 6, 18, "Molar heat capacities", "middle", extra=BOLD)
axes(L2, R2, B, T, [], [(cy(c), c) for c in range(6)])
vtext(394, (T + B) / 2, f'in units of {it("R")}')
for k, (name, cv, gamma) in enumerate((("He", 1.5, "1.67"), ("N₂", 2.5, "1.40"), ("CO₂", 37.13 / RG - 1, "1.29"))):
    x = L2 + 12 + 72 * k
    path(f"M{x} {cy(cv):.1f}h58V{B}h-58z", BLUE, 1, fill="#d3dce2")
    path(f"M{x} {cy(cv + 1):.1f}h58V{cy(cv):.1f}h-58z", OCHRE, 1, fill="url(#w)")
    out.append(f'<rect x="{x + 19}" y="{cy(cv + 0.5) - 9:.1f}" width="20" height="17" fill="#fff"/>')
    text(x + 29, cy(cv + 0.5) + 4, it("R"), "middle")
    text(x + 29, cy(cv / 2) + 4, f"{cv:.1f} " + it("R"), "middle", BLUE)
    text(x + 29, cy(cv + 1) - 6, f'{it("γ")} = {gamma}', "middle")
    text(x + 29, B + 17, name, "middle")
text((L2 + R2) / 2 - 6, B + 36, f'plain: at constant {it("V")}; hatched: extra {it("R")}', "middle", extra=' font-size="11"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
