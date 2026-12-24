"""An equation of mixed type: x u_xx + u_yy = 0.

The discriminant B^2 - AC = -x makes the equation hyperbolic for x < 0, parabolic on the line x = 0
and elliptic for x > 0. In the hyperbolic half-plane the characteristic curves solve
x dy^2 + dx^2 = 0, i.e. dy/dx = +-1/sqrt(-x), giving the two families y = c - 2 sqrt(-x) (solid) and
y = c + 2 sqrt(-x) (dashed). The two families meet the line x = 0 vertically, where they merge,
and they do not exist in the elliptic half-plane.
Used by content/differential-equations/partial-differential-equations/classification-of-pdes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/partial-differential-equations/mixed-type-characteristics.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
XMIN, XMAX, YMIN, YMAX = -3.0, 3.0, -2.5, 2.5
L, R, T, B = 60, 600, 20, 260


def P(x, y):
    return round(L + (R - L) * (x - XMIN) / (XMAX - XMIN)), round(B - (B - T) * (y - YMIN) / (YMAX - YMIN))


def char(c, sign):
    """Points of y = c + sign * 2 sqrt(-x) for x in [XMIN, 0], kept inside the box."""
    pts = []
    for i in range(41):
        x = XMIN * (1 - i / 40) ** 2          # denser sampling near x = 0
        y = c + sign * 2 * sqrt(-x)
        if YMIN <= y <= YMAX:
            pts.append(P(x, y))
    return pts


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
x0, _ = P(0, 0)
out.append(f'<rect x="{x0}" y="{T}" width="{R - x0}" height="{B - T}" fill="{OCHRE}" fill-opacity="0.12"/>')
out.append(f'<rect x="{L}" y="{T}" width="{R - L}" height="{B - T}" fill="none" stroke="{INK}"/>')
for c in [i * 0.75 for i in range(-6, 7)]:
    for sign, col, dash in ((-1, RED, ""), (1, BLUE, "6 4")):
        pts = char(c, sign)
        if len(pts) > 1:
            st = f' stroke-dasharray="{dash}"' if dash else ""
            s = " ".join(f"{a},{b}" for a, b in pts)
            out.append(f'<polyline points="{s}" fill="none" stroke="{col}" stroke-width="1.5"{st}/>')
out.append(f'<path d="M{x0} {T}V{B}" stroke="{INK}" stroke-width="3"/>')
ticks = "".join(f"M{P(x, 0)[0]} {B}v4" for x in range(-3, 4)) + "".join(f"M{L} {P(0, y)[1]}h-4" for y in (-2, -1, 0, 1, 2))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for x in range(-3, 4):
    out.append(f'<text x="{P(x, 0)[0]}" y="{B + 17}" text-anchor="middle">{str(x).replace("-", "−")}</text>')
for y in (-2, -1, 0, 1, 2):
    out.append(f'<text x="{L - 8}" y="{P(0, y)[1] + 4}" text-anchor="end">{str(y).replace("-", "−")}</text>')
out.append(f'<text x="{(L + R) // 2}" y="{B + 36}" text-anchor="middle">x</text>')
out.append(f'<text x="{L - 34}" y="{(T + B) // 2 + 4}">y</text>')
ex, _ = P(1.5, 0)
out.append(f'<g text-anchor="middle"><text x="{ex}" y="120" font-weight="bold">elliptic</text>'
           f'<text x="{ex}" y="138">B² − AC = −x &lt; 0</text>'
           f'<text x="{ex}" y="156">no real characteristics</text></g>')
out.append(f'<text x="{x0 + 6}" y="{T + 14}" font-size="11">parabolic: x = 0</text>')
out.append(f'<rect x="{L + 2}" y="{T + 2}" width="136" height="17" fill="white"/>')
out.append(f'<text x="{L + 6}" y="{T + 14}" font-size="11">hyperbolic: two families</text>')
lx, _ = P(0.35, 0)
out.append(f'<path d="M{lx} 205h30" stroke="{RED}" stroke-width="2"/>'
           f'<text x="{lx + 38}" y="209">characteristics y = c − 2√(−x)</text>'
           f'<path d="M{lx} 228h30" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>'
           f'<text x="{lx + 38}" y="232">characteristics y = c + 2√(−x)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
