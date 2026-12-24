"""Action variable of a pendulum (units m = g = length = 1, energy measured from the bottom).

Left: three closed orbits in phase space; the area inside each is 2 pi J. Right: energy against action,
J(E) = (8/pi) [E(k) - (1 - k^2) K(k)] with k^2 = E/2; the slope is the frequency omega = pi / (2 K(k)).
K and E(k) are computed with the arithmetic-geometric mean.
Used by content/mechanics/hamiltonian-mechanics/action-angle-variables.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, hypot, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')



def elliptic(k2):
    """Complete elliptic integrals K and E for the parameter k^2 < 1."""
    a, b, c, f = 1.0, sqrt(1 - k2), sqrt(k2), 0.5
    total = f * c * c
    while abs(c) > 1e-14:
        a, b, c, f = (a + b) / 2, sqrt(a * b), (a - b) / 2, 2 * f
        total += f * c * c
    big_k = pi / (2 * a)
    return big_k, big_k * (1 - total)


def action(e):
    big_k, big_e = elliptic(e / 2)
    return 8 / pi * (big_e - (1 - e / 2) * big_k)


def omega(e):
    return pi / (2 * elliptic(e / 2)[0])


J_SEP = 8 / pi
ORBITS = ((0.25, GREEN, "2 3", "A"), (1.0, BLUE, "7 4", "B"), (1.8, RED, "", "C"))

# --- Left: phase portrait ---
CX, CY, U = 170, 165, 45


def pix(q, p):
    return CX + U * q, CY - U * p


def orbit(e, n=60):
    """Closed curve p^2/2 + 1 - cos q = e, sampled evenly in an angle around it."""
    lo, hi = 0.0, pi
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 1 - cos(mid) < e else (lo, mid)
    qs = [lo * cos(pi * i / n) for i in range(n + 1)]
    ps = [sqrt(max(0, 2 * (e - 1 + cos(q)))) for q in qs]
    return [pix(q, p) for q, p in zip(qs, ps)] + [pix(q, -p) for q, p in zip(qs[::-1], ps[::-1])]


sep = [pi * (i / 30 - 1) for i in range(61)]
line([pix(q, 2 * cos(q / 2)) for q in sep], INK, 1.2, "1 3")
line([pix(q, -2 * cos(q / 2)) for q in sep], INK, 1.2, "1 3")
line(orbit(1.0), BLUE, 0, "", BLUE, True, 0.16)
arrow(CX - 150, CY, CX + 156, CY, width=1)
arrow(CX, 288, CX, 38, width=1)
for e, color, dash, name in ORBITS:
    line(orbit(e), color, 2, dash, "none", True)
    text(CX + 6, CY - U * sqrt(2 * e) - 5, name, color, extra=' font-weight="bold"')
text(CX, 16, "orbits in phase space", anchor="middle", extra=' font-weight="bold"')
text(CX + 156, CY + 16, it("q"), anchor="end")
text(CX - 8, 46, it("p"), anchor="end")
text(CX, CY + 51, f'area = 2\u03c0{it("J")}', BLUE, "middle")
text(CX, 308, "dotted: separatrix", anchor="middle")

# --- Right: H(J) ---
X0, Y0, UX, UY = 402, 270, 84, 98


def pr(j, e):
    return X0 + UX * j, Y0 - UY * e


arrow(X0, Y0, X0 + 246, Y0, width=1)
arrow(X0, Y0, X0, 38, width=1)
text(X0 + 118, 16, "energy against action", anchor="middle", extra=' font-weight="bold"')
text(X0 + 118, 308, f'action {it("J")}', anchor="middle")
out.append(f'<text transform="translate({X0 - 30} 160) rotate(-90)" text-anchor="middle">'
           f'energy {it("H")}</text>')
for j in (0, 1, 2):
    line([pr(j, 0), (X0 + UX * j, Y0 + 4)], INK, 1)
    text(X0 + UX * j, Y0 + 17, str(j), anchor="middle")
    line([pr(0, j), (X0 - 4, Y0 - UY * j)], INK, 1)
    text(X0 - 8, Y0 - UY * j + 4, str(j), anchor="end")
line([pr(0, 0), pr(2.12, 2.12)], INK, 1.2, "3 3")
text(*pr(1.32, 2.05), f'{it("H")} = {it("J")}', anchor="middle")
line([pr(J_SEP, 0), pr(J_SEP, 2)], INK, 1, "1 3")
curve = [2 * (1 - (1 - i / 40) ** 2.5) for i in range(40)]
line([pr(action(e) if e else 0, e) for e in curve] + [pr(J_SEP, 2)], INK, 2)
for e, color, dash, name in ORBITS:
    j, w = action(e), omega(e)
    d = 0.42 / hypot(1, w)
    line([pr(j - d, e - d * w), pr(j + d, e + d * w)], color, 3)
    dot(*pr(j, e), color, 4.5)
    x, y = pr(j, e) if name != "C" else pr(1.55, 1.52)
    text(x + 12, y + 20, f'{name}: \u03c9 = {w:.2f}', color)
    print(name, "E", e, "J", round(j, 4), "omega", round(w, 4))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
