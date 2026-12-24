"""A monatomic ideal gas taken from A (100 kPa, 10 L) to B (200 kPa, 20 L) along three routes.

Left: the routes. Right: the heat absorbed on each, split into the change of internal energy, which
is 4500 J every time, and the work done by the gas, which is the area under the route.
Used by content/thermodynamics/first-law/first-law-of-thermodynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/first-law-three-routes.py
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
P1, P2, V1, V2 = 100, 200, 10, 20   # kPa and litres: their product is in joules
DU = 1.5 * (P2 * V2 - P1 * V1)
WORK = {"1": P2 * (V2 - V1), "2": (P1 + P2) / 2 * (V2 - V1), "3": P1 * (V2 - V1)}
COLOR = {"1": RED, "2": BLUE, "3": GREEN}
L, R, T, B = 60, 300, 44, 255


def px(v):
    return L + v / 25 * (R - L)


def py(p):
    return B - p / 240 * (B - T)


text((L + R) / 2, 18, "Three routes from A to B", "middle", extra=BOLD)
axes(L, R, B, T, [(px(v), v) for v in (0, 10, 20)], [(py(p), p) for p in (0, 100, 200)])
text((L + R) / 2, B + 36, f'volume {it("V")} (L)', "middle")
vtext(18, (T + B) / 2, f'pressure {it("p")} (kPa)')
A, BB = (px(V1), py(P1)), (px(V2), py(P2))
curve([A, (px(V1), py(P2)), BB], RED, 2, "8 4")
curve([A, BB], BLUE, 2)
curve([A, (px(V2), py(P1)), BB], GREEN, 2, "2 4")
head(px(15.6), py(P2), 1, 0, RED)
head(px(15.6), py(156), BB[0] - A[0], BB[1] - A[1], BLUE)
head(px(15.6), py(P1), 1, 0, GREEN)
dot(*A)
dot(*BB)
text(A[0] - 9, A[1] + 5, "A", "end", extra=BOLD)
text(BB[0] + 9, BB[1] - 4, "B", extra=BOLD)
text(px(15), py(P2) - 9, "1", "middle", RED, BOLD)
text(px(13.4), py(134) - 9, "2", "middle", BLUE, BOLD)
text(px(15), py(P1) + 20, "3", "middle", GREEN, BOLD)

L2, R2 = 400, 650
hatch("w", OCHRE, 45)


def ey(e):
    return B - e / 7400 * (B - T)


text((L2 + R2) / 2, 18, f'Heat absorbed: {it("Q")} = Δ{it("U")} + {it("W")}', "middle", extra=BOLD)
axes(L2, R2, B, T, [], [(ey(e), e) for e in (0, 2000, 4000, 6000)])
vtext(350, (T + B) / 2, "energy (J)")
for k, (name, w) in enumerate(WORK.items()):
    x = L2 + 14 + 80 * k
    path(f"M{x} {ey(DU):.1f}h62V{B}h-62z", INK, 1, fill="#d3dce2")
    path(f"M{x} {ey(DU + w):.1f}h62V{ey(DU):.1f}h-62z", OCHRE, 1, fill="url(#w)")
    text(x + 31, ey(DU / 2), f'Δ{it("U")}', "middle")
    text(x + 31, ey(DU / 2) + 16, f"{DU:.0f}", "middle")
    yw = ey(DU + w / 2)
    out.append(f'<rect x="{x + 1}" y="{yw - 9:.1f}" width="60" height="17" fill="#fff"/>')
    text(x + 31, yw + 4, f'{it("W")} {w:.0f}', "middle")
    text(x + 31, ey(DU + w) - 6, f'{it("Q")} {DU + w:.0f}', "middle")
    text(x + 31, B + 17, f"route {name}", "middle", COLOR[name], BOLD)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
