"""The logistic map: bifurcation diagram and cobweb of a 2-cycle.

Left: long-run values of x for each r; the stable cycles of period 1 to 8 are drawn as lines and
the values beyond the accumulation point as a thinned set of orbit points.
Right: cobweb construction at r = 3.2 from x0 = 0.15.
Used by content/mechanics/nonlinear-dynamics-and-chaos/logistic-map.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/logistic-map-orbits.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=None, extra=""):
    fill = f' fill="{color}"' if color else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}{extra}>{s}</text>')


def line(pts, color=INK, w=1.6, dash="", extra=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def head(x, y, dx, dy, color=INK, s=5):
    """Arrowhead at pixel (x, y) pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<path d="M{x + a:.1f} {y + b:.1f}L{x - a - b * .8:.1f} {y - b + a * .8:.1f}'
               f'L{x - a + b * .8:.1f} {y - b - a * .8:.1f}z" fill="{color}"/>')


def dot(x, y, color=INK, filled=True, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else "#fff"}" '
               f'stroke="{color}" stroke-width="1.6"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


X0, X1, Y0, Y1 = 36, 420, 300, 30
RMIN = 2.8


def px(r):
    return X0 + (r - RMIN) / (4 - RMIN) * (X1 - X0)


def py(x):
    return Y0 - x * (Y0 - Y1)


def settle(r, n, x=.5):
    """Value of x after n steps."""
    for _ in range(n):
        x = r * x * (1 - x)
    return x


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for r in (2.8, 3, 3.2, 3.4, 3.6, 3.8, 4):
    out.append(f'<path d="M{px(r):.1f} {Y0}v4" stroke="{INK}"/>')
    text(px(r), Y0 + 17, f"{r:g}", "middle")
for x in (0, .5, 1):
    out.append(f'<path d="M{X0} {py(x):.1f}h-4" stroke="{INK}"/>')
    text(X0 - 7, py(x) + 4, f"{x:g}", "end")
text((X0 + X1) / 2, Y0 + 36, f"parameter {it('r')}", "middle")
text(X0 + 6, Y1 + 4, f"long-run values of {it('x')}")

# Unstable fixed point, then the stable cycles between successive doublings.
line([(px(r), py(1 - 1 / r)) for r in (3 + k / 8 for k in range(9))], RED, 1.4, "6 4")
S6 = 1 + sqrt(6)
for a, b, p, n in ((2.8, 3, 1, 3), (3, S6, 2, 18), (S6, 3.5440904, 4, 7), (3.5440904, 3.5644073, 8, 4),
                   (3.8286, 3.8414, 3, 3)):
    rows = []
    for j in range(n + 1):
        r = a + (b - a) * (j / n) ** 2          # finer where the branches open
        r = min(max(r, a + 1e-6), b - 1e-6)
        x = settle(r, 60000)
        orbit = [x]
        for _ in range(p - 1):
            orbit.append(r * orbit[-1] * (1 - orbit[-1]))
        rows.append((r, sorted(orbit)))
    for i in range(p):
        line([(px(r), py(o[i])) for r, o in rows], BLUE, 1.8)

# Chaotic region: distinct pixel rows visited, one column at a time.
d, cx, cy = [], 0, 0
col = ceil(px(3.5663))
while col <= X1:
    r = RMIN + (col - X0) / (X1 - X0) * (4 - RMIN)
    if 1 + sqrt(8) < r < 3.8415:            # drawn above as a 3-cycle
        col += 2
        continue
    x, seen = settle(min(r, 4), 5000, .3), set()
    for _ in range(600):
        x = r * x * (1 - x)
        seen.add(round(py(x)))
        if len(seen) >= 13:
            break
    for y in sorted(seen):
        d.append(f"m{col - cx} {y - cy}h1")
        cx, cy = col + 1, y
    col += 2
out.append(f'<path d="{"".join(d).replace(" -", "-")}" stroke="{BLUE}" stroke-width="1.7" fill="none"/>')
for r, s, yy in ((3, "3", 292), (1 + sqrt(6), "3.449", 292), (3.5699457, "3.570", 292), (1 + sqrt(8), "3.828", 292)):
    line([(px(r), Y1 + 4), (px(r), yy - 12)], INK, .8, "2 3")
    text(px(r), yy, s, "middle")
text(px(2.9), py(.72), "period 1", "middle")
text(px(3.22), py(.9), "period 2", "middle")
text(px(1 + sqrt(8)), Y1 - 2, "period 3", "middle")

# --- Right: cobweb ---
S, CX, CY = 180, 468, 300 - 45
r = 3.2


def to(x, y):
    return CX + S * x, CY - S * y


out.append(f'<path d="M{CX} {CY - S}V{CY}H{CX + S}" fill="none" stroke="{INK}"/>')
line([to(0, 0), to(1, 1)], INK, 1)
line([to(k / 20, r * k / 20 * (1 - k / 20)) for k in range(21)], INK, 2)
x, pts = .15, [to(.15, 0)]
for _ in range(16):
    y = r * x * (1 - x)
    pts += [to(x, y), to(y, y)]
    x = y
line(pts, RED, 1.2)
q = sqrt((r + 1) * (r - 3))
a, b = (r + 1 - q) / (2 * r), (r + 1 + q) / (2 * r)
line([to(a, a), to(a, b), to(b, b), to(b, a), to(a, a)], BLUE, 2.4)
dot(*to(1 - 1 / r, 1 - 1 / r), INK, False, 3.5)
text(CX + S / 2, 46, f"cobweb at {it('r')} = 3.2", "middle")
for v, s in ((0, "0"), (.15, f"{it('x')}₀"), (a, "0.513"), (b, "0.799"), (1, "1")):
    out.append(f'<path d="M{to(v, 0)[0]:.1f} {CY}v4" stroke="{INK}"/>')
    text(to(v, 0)[0], CY + 17, s, "middle", extra=' font-size="11"')
text(CX + S / 2, CY + 36, f"{it('x')} now", "middle")
out.append(f'<text transform="translate({CX - 8} {CY - S / 2}) rotate(-90)" text-anchor="middle">{it("x")} next</text>')
save(660, 346)
