"""The rectangular cycle of the worked example: a monatomic ideal gas between 100 and 200 kPa, 10 and 20 L.

Left: the cycle and the heat exchanged on each side. Right: heat, work and change of internal energy
for each side and for the whole cycle, where the changes of U cancel and Q = W = 1000 J.
Used by content/thermodynamics/first-law/cyclic-processes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/first-law/rectangular-cycle-ledger.py
"""
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def path(d, color=INK, width=1, dash="", fill="none", extra=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dash}{extra}/>')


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
P1, P2, V1, V2 = 200, 100, 10, 20   # kPa and litres: their product is in joules
CORNERS = [(V1, P1), (V2, P1), (V2, P2), (V1, P2)]
LEGS = []
for (va, pa), (vb, pb) in zip(CORNERS, CORNERS[1:] + CORNERS[:1]):
    du = 1.5 * (pb * vb - pa * va)
    w = pa * (vb - va)              # zero on the vertical sides
    LEGS.append((du + w, w, du))
L, R, T, B = 56, 300, 40, 265


def px(v):
    return L + v / 27 * (R - L)


def py(p):
    return B - p / 250 * (B - T)


def signed(e):
    return f"{e:+.0f}".replace("-", "−")


text((L + R) / 2, 18, "The cycle", "middle", extra=BOLD)
path(f"M{px(V1):.1f} {py(P1):.1f}H{px(V2):.1f}V{py(P2):.1f}H{px(V1):.1f}z", INK, 2.2, fill="#d3dce2")
axes(L, R, B, T, [(px(v), v) for v in (0, 10, 20)], [(py(p), p) for p in (0, 100, 200)])
text((L + R) / 2, B + 36, f'volume {it("V")} (L)', "middle")
vtext(16, (T + B) / 2, f'pressure {it("p")} (kPa)')
xm, ym = px(15), py(150)
head(xm + 5, py(P1), 1, 0, INK, 10)
head(px(V2), ym + 5, 0, 1, INK, 10)
head(xm - 5, py(P2), -1, 0, INK, 10)
head(px(V1), ym - 5, 0, -1, INK, 10)
text(xm, ym - 4, "net work", "middle")
text(xm, ym + 13, f"{sum(l[1] for l in LEGS)} J", "middle", extra=BOLD)
for (v, p), name, dx, dy in zip(CORNERS, "1234", (-10, 10, 10, -10), (-5, -5, 14, 14)):
    dot(px(v), py(p))
    text(px(v) + dx, py(p) + dy, name, "middle", extra=BOLD)
text(xm, py(P1) - 12, "heat in", "middle", RED)
text(px(V1) - 10, ym - 2, "heat", "end", RED)
text(px(V1) - 10, ym + 13, "in", "end", RED)
text(xm, py(P2) + 24, "heat out", "middle", BLUE)
text(px(V2) + 10, ym - 2, "heat", "start", BLUE)
text(px(V2) + 10, ym + 13, "out", "start", BLUE)

L2, R2 = 368, 655
hatch("w", OCHRE, 45)


def ey(e):
    return 154 - e / 5000 * 92


text((L2 + R2) / 2, 18, "The ledger (J)", "middle", extra=BOLD)
path(f"M{L2 + 116} 26h12v10h-12z", OCHRE, 1, fill="url(#w)")
path(f"M{L2 + 50} 26h12v10h-12z", INK, 1, fill=RED)
path(f"M{L2 + 182} 26h12v10h-12z", INK, 1, fill="#d3dce2")
text(L2 + 67, 36, it("Q"))
text(L2 + 133, 36, it("W"))
text(L2 + 199, 36, "Δ" + it("U"))
total = tuple(sum(c) for c in zip(*LEGS))
for k, (name, leg) in enumerate(zip(("1→2", "2→3", "3→4", "4→1", "cycle"), LEGS + [total])):
    x = L2 + 6 + 57 * k
    for j, (e, fill, color) in enumerate(zip(leg, (RED, "url(#w)", "#d3dce2"), (INK, OCHRE, INK))):
        if e:
            path(f"M{x + 15 * j} 154V{ey(e):.1f}h14V154z", color, 1, fill=fill)
    text(x + 22, 266, name, "middle", extra=BOLD)
    for j, (e, s) in enumerate(zip(leg, ("Q", "W", "ΔU"))):
        text(x + 44, 282 + 14 * j, signed(e) if e else "0", "end", extra=' font-size="11"')
path(f"M{L2} 154H{R2}M{R2 - 57} 46V312", INK, 1)
for j, s in enumerate((it("Q"), it("W"), "Δ" + it("U"))):
    text(L2 - 4, 282 + 14 * j, s, "end", extra=' font-size="11"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
