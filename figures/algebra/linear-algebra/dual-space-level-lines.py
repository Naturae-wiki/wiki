"""A covector drawn as a stack of level lines.

The functional phi(x, y) = 3x + y is shown by its level lines phi = k for whole numbers k.
The value phi(v) counts the lines a vector v crosses: the basis vector e1 = (1, 1) crosses 4,
so phi(e1) = 4, and e2 = (1, -1) crosses 2, so phi(e2) = 2, giving phi = 4 eps1 + 2 eps2.
Used by content/algebra/linear-algebra/dual-spaces.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/algebra/linear-algebra/dual-space-level-lines.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 520, 400
X_MIN, X_MAX, Y_MIN, Y_MAX = -1.0, 2.0, -1.6, 1.6
LEFT, RIGHT, TOP, BOTTOM = 40, 420, 30, 370
PHI = (3, 1)  # phi(x, y) = 3x + y
E1, E2 = (1, 1), (1, -1)


def phi(p):
    return PHI[0] * p[0] + PHI[1] * p[1]


def sx(x):
    return round(LEFT + (x - X_MIN) / (X_MAX - X_MIN) * (RIGHT - LEFT))


def sy(y):
    return round(BOTTOM - (y - Y_MIN) / (Y_MAX - Y_MIN) * (BOTTOM - TOP))


def arrow(p, color, dash, label, dx, dy):
    x1, y1 = sx(p[0]), sy(p[1])
    x0, y0 = sx(0), sy(0)
    L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    hx, hy = x1 - 12 * ux, y1 - 12 * uy
    a = (round(hx - 5 * uy), round(hy + 5 * ux))
    b = (round(hx + 5 * uy), round(hy - 5 * ux))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0} {y0}L{round(hx)} {round(hy)}" stroke="{color}" stroke-width="3"{d}/>'
            f'<path d="M{x1} {y1}L{a[0]} {a[1]}L{b[0]} {b[1]}Z" fill="{color}"/>'
            f'<text x="{x1 + dx}" y="{y1 + dy}" fill="{color}" font-size="14">{label}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<clipPath id="c"><rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}"/>'
       f'</clipPath>',
       f'<rect x="{LEFT}" y="{TOP}" width="{RIGHT - LEFT}" height="{BOTTOM - TOP}" fill="none" '
       f'stroke="{INK}" stroke-opacity="0.4"/>']
# axes
out.append(f'<path d="M{LEFT} {sy(0)}H{RIGHT}M{sx(0)} {TOP}V{BOTTOM}" stroke="{INK}" '
           f'stroke-opacity="0.5"/>')
out.append(f'<text x="{RIGHT - 12}" y="{sy(0) - 6}" font-style="italic">x</text>')
out.append(f'<text x="{sx(0) + 6}" y="{TOP + 14}" font-style="italic">y</text>')
# level lines 3x + y = k, i.e. y = k - 3x
g = ['<g clip-path="url(#c)">']
for k in range(-6, 9):
    xa, xb = X_MIN, X_MAX
    ya, yb = k - PHI[0] * xa, k - PHI[0] * xb
    width = "2" if k == 0 else "1"
    g.append(f'<path d="M{sx(xa)} {sy(ya)}L{sx(xb)} {sy(yb)}" stroke="{GREEN}" stroke-width="{width}"/>')
g.append('</g>')
out += g
# labels of level lines along the top edge: 3x + y = k at y = Y_MAX
for k in range(0, 8):
    x = (k - Y_MAX) / PHI[0]
    if X_MIN < x < X_MAX - 0.05:
        out.append(f'<text x="{sx(x)}" y="{TOP - 6}" text-anchor="middle" fill="{GREEN}">{k}</text>')
out.append(f'<text x="{RIGHT + 8}" y="{TOP + 4}" fill="{GREEN}">φ = k</text>')
out.append(arrow(E1, RED, "", f"e₁: φ = {phi(E1)}", 6, -4))
out.append(arrow(E2, BLUE, "8 4", f"e₂: φ = {phi(E2)}", 6, 16))
out.append(f'<text x="{LEFT}" y="{BOTTOM + 22}">level lines of φ(x, y) = 3x + y</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
