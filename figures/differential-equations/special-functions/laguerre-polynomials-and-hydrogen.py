"""Left: Laguerre functions exp(-x/2) L_n(x), n = 0 to 3; dots mark the n zeros of L_n.
Right: radial probability density of the hydrogen states 1s, 2s, 3s; the dots on the axis are the
nodes, the zeros of the associated Laguerre polynomials.
Used by content/differential-equations/special-functions/laguerre-polynomials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/special-functions/laguerre-polynomials-and-hydrogen.py
"""
from math import exp, hypot, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290


def text(x, y, s, color=INK, anchor="start", size=12):
    """A label; *x* in the string is set in italics."""
    parts = s.replace("-", "−").split("*")
    s = "".join(f'<tspan font-style="italic">{p}</tspan>' if i % 2 else p
                for i, p in enumerate(parts))
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.0, dash=""):
    """A polyline through pixel points."""
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def dot(x, y, color=INK, hollow=False):
    fill = "white" if hollow else color
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{fill}" stroke="{color}" stroke-width="1.5"/>'


def arrow(x0, y0, x1, y1, color=INK, width=1.5):
    """A straight arrow from (x0, y0) to (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * ux, y1 - 8 * uy
    tip = f"{x1:.1f},{y1:.1f} {bx - 3.5 * uy:.1f},{by + 3.5 * ux:.1f} {bx + 3.5 * uy:.1f},{by - 3.5 * ux:.1f}"
    return line([(x0, y0), (bx, by)], color, width) + f'<polygon points="{tip}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']

STYLES = [(INK, ""), (RED, "7 4"), (BLUE, "2 3"), (GREEN, "9 3 2 3")]


def laguerre(n, x, alpha=0):
    """Generalized Laguerre polynomial from the three-term recurrence."""
    prev, cur = 0.0, 1.0
    for k in range(n):
        prev, cur = cur, ((2 * k + 1 + alpha - x) * cur - (k + alpha) * prev) / (k + 1)
    return cur


def zeros(f, hi, n=2000):
    """Sign changes of f on (0, hi), refined by bisection."""
    found = []
    for i in range(n):
        lo, up = hi * i / n + 1e-9, hi * (i + 1) / n + 1e-9
        if f(lo) * f(up) < 0:
            for _ in range(50):
                mid = (lo + up) / 2
                lo, up = (mid, up) if f(lo) * f(mid) > 0 else (lo, mid)
            found.append(lo)
    return found


# --- Left ---
px, py = lambda x: 46 + 19 * x, lambda v: 156 - 100 * v
out.append(text(175, 16, "Weighted polynomials, *L*ₙ(*x*) exp(-*x*/2)", anchor="middle", size=13))
out.append(line([(px(0), 44), (px(0), 246)]) + line([(px(0), py(0)), (px(14), py(0))]))
for v in (-0.5, 0, 0.5, 1):
    out.append(line([(px(0) - 4, py(v)), (px(0), py(v))]) + text(px(0) - 7, py(v) + 4, f"{v:g}", anchor="end"))
out.append(line([(px(0), 246), (px(14), 246)]))
for x in range(0, 15, 2):
    out.append(line([(px(x), 246), (px(x), 250)]) + text(px(x), 263, f"{x}", anchor="middle"))
out.append(text(px(7), 283, "*x*", anchor="middle"))
grid = [i / 5 for i in range(0, 20)] + [4 + i / 2.5 for i in range(26)]
for n, (color, dash) in enumerate(STYLES):
    out.append(line([(px(x), py(exp(-x / 2) * laguerre(n, x))) for x in grid], color, 1.9, dash))
    out.append("".join(f'<circle cx="{px(z):.1f}" cy="{py(0):.1f}" r="3" fill="{color}"/>'
                       for z in zeros(lambda x: laguerre(n, x), 14)))
    y = 52 + 17 * n
    out.append(line([(218, y), (250, y)], color, 1.9, dash) + text(256, y + 4, f"*n* = {n}"))

# --- Right: r in Bohr radii; density r^2 R^2 with R ~ exp(-rho/2) L_{n-1}^{(1)}(rho), rho = 2r/n ---
px, py = lambda r: 380 + 10.6 * r, lambda v: 246 - 350 * v
out.append(text(512, 16, "Hydrogen, states with *ℓ* = 0", anchor="middle", size=13))
out.append(line([(px(0), 44), (px(0), 246), (px(25), 246)]))
for v in (0, 0.2, 0.4):
    out.append(line([(px(0) - 4, py(v)), (px(0), py(v))]) + text(px(0) - 7, py(v) + 4, f"{v:g}", anchor="end"))
for r in range(0, 26, 5):
    out.append(line([(px(r), 246), (px(r), 250)]) + text(px(r), 263, f"{r}", anchor="middle"))
out.append(text(px(12.5), 283, "distance *r* / *a*₀", anchor="middle"))
out.append('<text transform="translate(340 145) rotate(-90)" text-anchor="middle">probability per *a*₀</text>'
           .replace("*a*", '<tspan font-style="italic">a</tspan>'))
rs = [i / 5 for i in range(0, 50)] + [10 + i / 2 for i in range(31)]
for n, (color, dash) in zip((1, 2, 3), STYLES[:3]):
    # Norm: integral of rho^2 e^-rho L^2 d rho = 2 n^2, for l = 0, and r = n rho / 2.
    def density(r):
        rho = 2 * r / n
        return rho ** 2 * exp(-rho) * laguerre(n - 1, rho, 1) ** 2 / (2 * n * n) * 2 / n
    out.append(line([(px(r), py(density(r))) for r in rs if r < 10 * n], color, 1.9, dash))
    for z in zeros(lambda r: laguerre(n - 1, 2 * r / n, 1), 25):
        out.append(f'<circle cx="{px(z):.1f}" cy="246" r="3.5" fill="{color}"/>')
    y = 52 + 17 * (n - 1)
    out.append(line([(500, y), (532, y)], color, 1.9, dash) + text(538, y + 4, f"{n}s, nodes: {n - 1}"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
