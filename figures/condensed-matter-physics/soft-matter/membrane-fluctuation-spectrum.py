"""A fluid membrane and its thermal undulations.

Left: sketch of a lipid bilayer, two layers of molecules with water-loving heads (circles)
facing the water and two oily tails each facing the inside, following a gently undulating
mid-surface h(x).
Right: the mean-square amplitude of an undulation mode, <|h_q|^2> A = k_B T / (kappa q^4 + sigma q^2),
against wavenumber q on logarithmic axes, for the page's values: bending rigidity
kappa = 1.05e-19 J, temperature 296 K, and tension sigma = 0 (slope -4 throughout) or
sigma = 1e-6 N/m (slope -2 below the crossover q_c = sqrt(sigma / kappa)).
Used by content/condensed-matter-physics/soft-matter/membranes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/soft-matter/membrane-fluctuation-spectrum.py
"""
from math import cos, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 310
KT = 1.380649e-23 * 296.15     # J
KAPPA = 1.05e-19               # J
SIGMA = 1e-6                   # N/m
QC = sqrt(SIGMA / KAPPA)       # 1/m


def sup(n):
    """Integer as Unicode superscript, for powers of ten."""
    return str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def spectrum(q, sigma):
    """<|h_q|^2> times the membrane area A, in m^4."""
    return KT / (KAPPA * q ** 4 + sigma * q ** 2)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# ---- left: bilayer sketch ----
X_A, X_B, YM = 30, 290, 150


def mid(x):
    return YM + 8 * sin(2 * pi * (x - X_A) / 260)


def slope(x):
    return 8 * 2 * pi / 260 * cos(2 * pi * (x - X_A) / 260)


tails, heads = [], []
x = X_A + 4
while x < X_B:
    y, s = mid(x), slope(x)
    nx, ny = -s / sqrt(1 + s * s), 1 / sqrt(1 + s * s)   # unit normal (pointing down)
    for side in (-1, 1):
        hx, hy = x + side * 30 * nx, y + side * 30 * ny
        for off in (-2, 2):
            tails.append(f"M{hx - side * 6 * nx + off:.0f} {hy - side * 6 * ny:.0f}"
                         f"L{x + side * 3 * nx + off:.0f} {y + side * 3 * ny:.0f}")
        heads.append(f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="5"/>')
    x += 13
out.append(f'<path d="{"".join(tails)}" stroke="{OCHRE}" stroke-width="1.6" fill="none"/>')
out.append(f'<g fill="{BLUE}">' + "".join(heads) + "</g>")
mpts = " ".join(f"{xx},{mid(xx):.0f}" for xx in range(X_A, X_B + 1, 5))
out.append(f'<polyline points="{mpts}" fill="none" stroke="{RED}" stroke-dasharray="5 3"/>')
out.append(f'<text x="160" y="84" text-anchor="middle">water</text>')
out.append(f'<text x="160" y="226" text-anchor="middle">water</text>')
out.append(f'<text x="160" y="250" fill="{RED}" text-anchor="middle">'
           f'dashed: mid-surface h(x)</text>')
out.append(f'<circle cx="46" cy="270" r="5" fill="{BLUE}"/>'
           f'<text x="58" y="274">water-loving head</text>')
out.append(f'<path d="M40 291h12" stroke="{OCHRE}" stroke-width="1.6"/>'
           f'<text x="58" y="295">oily tails, about 3–4 nm of core</text>')
out.append(f'<text x="160" y="24" text-anchor="middle">lipid bilayer</text>')

# ---- right: spectrum ----
X0, X1, Y0, Y1 = 420, 650, 250, 40
QLO, QHI = 5.0, 8.0            # log10 q range, q in 1/m
SLO, SHI = -32.0, -16.0        # log10 of A <|h_q|^2> in m^4


def px(lq):
    return X0 + (lq - QLO) / (QHI - QLO) * (X1 - X0)


def py(ls):
    return Y0 - (ls - SLO) / (SHI - SLO) * (Y0 - Y1)


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{px(e):.0f} {Y0}v4" for e in range(5, 9))
ticks += "".join(f"M{X0} {py(e):.0f}h-4" for e in range(-32, -15, 4))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
for e in range(5, 9):
    out.append(f'<text x="{px(e):.0f}" y="{Y0 + 17}" text-anchor="middle">10{sup(e)}</text>')
for e in range(-32, -15, 4):
    out.append(f'<text x="{X0 - 6}" y="{py(e) + 4:.0f}" text-anchor="end">10{sup(e)}</text>')
for sigma, color, dash in ((0.0, BLUE, ""), (SIGMA, RED, ' stroke-dasharray="7 4"')):
    pts = []
    for i in range(61):
        lq = QLO + i * (QHI - QLO) / 60
        pts.append(f"{px(lq):.0f},{py(log10(spectrum(10 ** lq, sigma))):.0f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" '
               f'stroke-width="2.2"{dash}/>')
out.append(f'<path d="M{px(log10(QC)):.0f} {Y0}V{Y1 + 104}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<text x="{px(log10(QC)) + 4:.0f}" y="{Y1 + 116}">q</text>'
           f'<text x="{px(log10(QC)) + 11:.0f}" y="{Y1 + 120}" font-size="9">c</text>')
out.append(f'<path d="M{px(6.25):.0f} {py(-17.6):.0f}h24" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<text x="{px(6.25) + 30:.0f}" y="{py(-17.6) + 4:.0f}" fill="{BLUE}">σ = 0</text>')
out.append(f'<text x="{px(6.25) + 30:.0f}" y="{py(-17.6) + 18:.0f}" fill="{BLUE}">slope −4</text>')
out.append(f'<path d="M{px(6.25):.0f} {py(-21.4):.0f}h24" stroke="{RED}" stroke-width="2.2" '
           f'stroke-dasharray="7 4"/>')
out.append(f'<text x="{px(6.25) + 30:.0f}" y="{py(-21.4) + 4:.0f}" fill="{RED}">σ = 10⁻⁶ N/m</text>')
out.append(f'<text x="{px(6.25) + 30:.0f}" y="{py(-21.4) + 18:.0f}" fill="{RED}">slope −2, then −4</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}" text-anchor="middle">wavenumber q (1/m)</text>')
out.append(f'<text transform="translate({X0 - 48} {(Y0 + Y1) // 2}) rotate(-90)" '
           f'text-anchor="middle">A ⟨|h|²⟩ per mode (m⁴)</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="24" text-anchor="middle">undulation spectrum</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"q_c = {QC:.3g} 1/m, 2 pi / q_c = {2 * pi / QC * 1e6:.2f} um")
