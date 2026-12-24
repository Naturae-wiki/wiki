"""Two pictures of a non-zero commutator.

Left: the projectors P0 (onto the horizontal axis) and P+ (onto the 45 degree axis) applied in the
two orders to a unit vector at 20 degrees; the results differ in direction and in length.
Right: diagonal of [x, p]/(i hbar) for x and p cut to 6 x 6 matrices in the oscillator basis,
computed from the matrices: five entries 1 and a last entry -5, so that the trace is zero.
Used by content/quantum-mechanics/postulates-and-formalism/commutators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/order-of-operators.py
"""
from math import cos, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 320


def path(d, colour=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{extra}/>'


def curve(pts, colour, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), colour, width, dash)


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

OX, OY, S = 40, 270, 265


def pt(v):
    return OX + S * v[0], OY - S * v[1]


def arrow(v, colour, width=2.2, dash=""):
    x, y = pt(v)
    n = sqrt((x - OX) ** 2 + (y - OY) ** 2)
    ux, uy = (x - OX) / n, (y - OY) / n
    head = (f"{x:.1f},{y:.1f} {x - 9 * ux + 4 * uy:.1f},{y - 9 * uy - 4 * ux:.1f} "
            f"{x - 9 * ux - 4 * uy:.1f},{y - 9 * uy + 4 * ux:.1f}")
    return (path(f"M{OX} {OY}L{x - 8 * ux:.1f} {y - 8 * uy:.1f}", colour, width, dash)
            + f'<polygon points="{head}" fill="{colour}"/>')


def p0(v):
    return v[0], 0.0


def pplus(v):
    m = (v[0] + v[1]) / 2
    return m, m


def drop(a, b):
    (xa, ya), (xb, yb) = pt(a), pt(b)
    return path(f"M{xa:.1f} {ya:.1f}L{xb:.1f} {yb:.1f}", INK, 1, "2 3")


psi = cos(radians(20)), sin(radians(20))
a, b = pplus(p0(psi)), p0(pplus(psi))
out.append(path(f"M{OX} {OY}H{OX + 285}M{OX} {OY}L{OX + 205} {OY - 205}", INK, 0.8))
out.append(drop(psi, p0(psi)) + drop(p0(psi), a) + drop(psi, pplus(psi)) + drop(pplus(psi), b))
out.append(arrow(psi, INK) + arrow(a, BLUE, 2.8) + arrow(b, RED, 2.8, "7 4"))
x, y = pt(psi)
out.append(text(x + 8, y - 4, "ψ", anchor="start", size=14))
x, y = pt(a)
out.append(text(x - 10, y - 8, "P₊P₀ψ", BLUE, "end"))
x, y = pt(b)
out.append(text(x - 20, y + 20, "P₀P₊ψ", RED))
out.append(text(OX + 285, OY + 20, "axis of P₀", anchor="end"))
out.append(text(OX + 200, OY - 212, "axis of P₊"))

# --- right: truncated matrices ---
N = 6
xm = [[0.0] * N for _ in range(N)]
pm = [[0.0] * N for _ in range(N)]               # p / (-i), a real matrix
for n in range(1, N):
    xm[n - 1][n] = xm[n][n - 1] = sqrt(n / 2)
    pm[n - 1][n], pm[n][n - 1] = sqrt(n / 2), -sqrt(n / 2)
# p = -i pm, hence [x, p]/i = -(x pm - pm x)
diag = [-sum(xm[i][k] * pm[k][i] - pm[i][k] * xm[k][i] for k in range(N)) for i in range(N)]
X0, X1, U = 420, 680, 32
YZ = 90


def py(v):
    return YZ - v * U


out.append(path(f"M{X0} {py(1.4):.1f}V{py(-5.4):.1f}M{X0} {YZ}H{X1}"))
out.append(path(f"M{X0} {py(1):.1f}H{X1}", INK, 1, "3 4"))
for v in range(-5, 2):
    out.append(path(f"M{X0} {py(v):.1f}h-4") + text(X0 - 8, py(v) + 4, str(v).replace("-", "−"), anchor="end"))
for i, d in enumerate(diag):
    xc, colour = X0 + 28 + 41 * i, BLUE if d > 0 else RED
    out.append(f'<rect x="{xc - 12}" y="{min(YZ, py(d)):.1f}" width="24" height="{abs(d) * U:.1f}" '
               f'fill="{colour}"/>')
    out.append(text(xc, YZ + 16 if d > 0 else YZ - 6, i))
out.append(text(X0 + 95, py(-3), "sum of the bars = 0"))
out.append(text((X0 + X1) / 2, 24, "diagonal entries of [x, p] / iħ, 6 × 6 matrices"))
out.append(text((X0 + X1) / 2, 300, "entry number n written beside each bar"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
