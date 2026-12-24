"""Ideal polymer chain as a random walk.

Left: one freely jointed chain of N = 300 segments of length b, drawn in two dimensions (each step
in a random direction, seeded so the picture is reproducible), with its end-to-end vector R and a
circle of radius sqrt(N) b for scale. Right: distribution of the end-to-end distance R for 4000
three-dimensional freely jointed chains of N = 100 segments (histogram, computed here), compared
with the Gaussian prediction 4 pi R^2 (3 / (2 pi N b^2))^(3/2) exp(-3 R^2 / (2 N b^2)).
Used by content/condensed-matter-physics/soft-matter/polymers.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/soft-matter/ideal-chain-random-walk.py
"""
import random
from math import cos, exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 730, 320
rng = random.Random(7)

# --- left: a 2D walk ---
N2 = 300
x = y = 0.0
pts = [(0.0, 0.0)]
for _ in range(N2):
    a = rng.uniform(0, 2 * pi)
    x, y = x + cos(a), y + sin(a)
    pts.append((x, y))
xs = [p[0] for p in pts]
ys = [p[1] for p in pts]
cx0, cy0 = 0.0, 0.0  # the start of the chain sits at the centre of the panel
reach = max(max(abs(v) for v in xs), max(abs(v) for v in ys), sqrt(N2))
S = 118 / reach  # pixels per segment length
CX, CY = 170, 155


def L(px_, py_):
    return round(CX + (px_ - cx0) * S), round(CY - (py_ - cy0) * S)


# --- right: 3D chains, histogram of R / (sqrt(N) b) ---
N3, CHAINS, BINS, RMAX = 100, 4000, 20, 2.5
counts = [0] * BINS
for _ in range(CHAINS):
    X = Y = Z = 0.0
    for _ in range(N3):
        u = rng.uniform(-1, 1)
        phi = rng.uniform(0, 2 * pi)
        r = sqrt(1 - u * u)
        X, Y, Z = X + r * cos(phi), Y + r * sin(phi), Z + u
    rho = sqrt(X * X + Y * Y + Z * Z) / sqrt(N3)
    if rho < RMAX:
        counts[int(rho / RMAX * BINS)] += 1
dr = RMAX / BINS
dens = [c / (CHAINS * dr) for c in counts]


def gauss(rho):
    """Gaussian density of rho = R / (sqrt(N) b)."""
    return 4 * pi * rho ** 2 * (3 / (2 * pi)) ** 1.5 * exp(-1.5 * rho ** 2)


Y0, Y1, PMAX = 260, 30, 1.1


def rx(rho):
    return round(400 + rho / RMAX * 250)


def ry(p):
    return round(Y0 - p / PMAX * (Y0 - Y1))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">',
       '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
       f'markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{RED}"/></marker></defs>',
       f'<g fill="none" stroke="{INK}">']
sx, sy = L(0, 0)
ex, ey = L(*pts[-1])
out.append(f'<circle cx="{sx}" cy="{sy}" r="{round(sqrt(N2) * S)}" stroke="{OCHRE}" '
           f'stroke-dasharray="4 4"/>')
out.append('<polyline points="' + " ".join(f"{a},{b}" for a, b in (L(*p) for p in pts))
           + f'" stroke="{BLUE}" stroke-width="1.2"/>')
out.append(f'<path d="M{sx} {sy}L{ex} {ey}" stroke="{RED}" stroke-width="2.5" '
           f'marker-end="url(#ah)"/>')
# right axes
out.append(f'<path d="M{rx(0)} {Y1}V{Y0}H{rx(RMAX)}"/>')
out.append('<path d="' + "".join(f"M{rx(r / 2)} {Y0}v4" for r in range(6))
           + "".join(f"M{rx(0)} {ry(p / 5)}h-4" for p in range(6)) + '"/>')
bars = "".join(f"M{rx(i * dr)} {Y0}V{ry(d)}H{rx((i + 1) * dr)}V{Y0}" for i, d in enumerate(dens))
out.append(f'<path d="{bars}" stroke="{BLUE}" fill="#dfe7ee"/>')
curve = " ".join(f"{rx(i / 40)},{ry(gauss(i / 40))}" for i in range(101))
out.append(f'<polyline points="{curve}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 3"/>')
out.append("</g>")
out.append(f'<circle cx="{sx}" cy="{sy}" r="4" fill="{GREEN}"/>')
out.append(f'<rect x="{ex - 4}" y="{ey - 4}" width="8" height="8" fill="{GREEN}"/>')
# text
out.append(f'<text x="20" y="20">one ideal chain, {N2} segments (2D)</text>')
out.append(f'<text x="{(sx + ex) // 2 + 8}" y="{(sy + ey) // 2 - 6}" fill="{RED}" '
           f'font-weight="bold">{it("R")}</text>')
out.append(f'<text x="20" y="312" fill="{OCHRE}">dashed circle: radius √{it("N")} {it("b")}</text>')
out.append(f'<text x="20" y="294" fill="{GREEN}">● start   ■ end</text>')
out.append('<g text-anchor="middle">')
for r in range(6):
    out.append(f'<text x="{rx(r / 2)}" y="{Y0 + 17}">{r / 2:g}</text>')
out.append(f'<text x="{rx(1.25)}" y="{Y0 + 40}">end-to-end distance R / (√N b)</text>')
out.append(f'<text transform="translate(358 {(Y0 + Y1) // 2}) rotate(-90)">probability density</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for p in range(6):
    out.append(f'<text x="{rx(0) - 7}" y="{ry(p / 5) + 4}">{p / 5:.1f}</text>')
out.append("</g>")
out.append(f'<text x="{rx(1.62)}" y="{ry(0.86)}" fill="{BLUE}">{CHAINS} chains, {it("N")} = {N3}</text>')
out.append(f'<text x="{rx(1.62)}" y="{ry(0.76)}" fill="{RED}">Gaussian prediction</text>')
out.append(f'<path d="M{rx(1.42)} {ry(0.775)}h18" stroke="{RED}" stroke-width="2" stroke-dasharray="7 3"/>')
out.append(f'<rect x="{rx(1.42)}" y="{ry(0.89)}" width="18" height="9" stroke="{BLUE}" fill="#dfe7ee"/>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
