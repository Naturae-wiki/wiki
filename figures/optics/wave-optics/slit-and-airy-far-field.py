"""Far-field diffraction: why a slit has dark directions, and the slit and Airy patterns.

Left: the slit in its first dark direction (a sin(theta) = lambda), with the wavelets of the two halves
paired; the angle is exaggerated. Right: (sin b / b)^2 and (2 J1(u) / u)^2 on a logarithmic scale against
a sin(theta) / lambda, where a is the slit width or the diameter of the hole.
Used by content/optics/wave-optics/fraunhofer-diffraction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/slit-and-airy-far-field.py
"""
from math import cos, log10, pi, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
FLOOR = -4                              # lowest power of ten on the right plot


def slit(q):
    """Slit intensity at q = a sin(theta) / lambda."""
    return 1.0 if q == 0 else (sin(pi * q) / (pi * q)) ** 2


def bessel_j1(u, n=200):
    """J1(u) from its integral representation, midpoint rule (exact to rounding here)."""
    return sum(cos(t - u * sin(t)) for t in ((i + .5) * pi / n for i in range(n))) / n


def airy(q):
    return 1.0 if q == 0 else (2 * bessel_j1(pi * q) / (pi * q)) ** 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']

# --- Left: pairing of the two halves ---
XS, TOP, BOT = 90, 95, 255              # slit column and edges
TH = radians(24)                        # drawn angle
a = BOT - TOP
ux, uy = cos(TH), -sin(TH)
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{XS} 35V{TOP}M{XS} {BOT}V300" stroke-width="4"/>')
out.append(f'<path d="M{XS - 5} {TOP}h10M{XS - 5} {(TOP + BOT) / 2}h10M{XS - 5} {BOT}h10"/>')
out.append(f'<path d="M60 {TOP}V{BOT}m-4 0h8M56 {TOP}h8"/>')
LEN = 185
for i in range(4):                      # four pairs, partners a/2 apart
    for off, c, dash in ((0, BLUE, ""), (a / 2, RED, ' stroke-dasharray="7 3"')):
        y = TOP + (i + .5) * a / 8 + off
        out.append(f'<path d="M{XS} {y:.1f}l{ux * LEN:.1f} {uy * LEN:.1f}" stroke="{c}" '
                   f'stroke-width="1.6"{dash}/>')
# wavefront through the top edge, perpendicular to the rays, and the total path difference
q = a * sin(TH)
fx, fy = XS + q * ux, BOT + q * uy
out.append(f'<path d="M{XS} {TOP}L{fx:.1f} {fy:.1f}" stroke-width="1.5"/>')
out.append(f'<path d="M{XS} {BOT}L{fx:.1f} {fy:.1f}" stroke="{GREEN}" stroke-width="4"/>')
out.append('</g>')
out.append(f'<text x="50" y="{(TOP + BOT) / 2 + 5}" text-anchor="end">a</text>')
out.append(f'<text x="{(XS + fx) / 2 + 8:.0f}" y="{BOT + 6}" fill="{GREEN}">a sin θ = λ</text>')
out.append('<text x="110" y="24">partners differ by λ/2</text>')
out.append(f'<text x="110" y="285" fill="{BLUE}">solid: upper half</text>')
out.append(f'<text x="110" y="304" fill="{RED}">dashed: lower half</text>')

# --- Right: patterns on a logarithmic scale ---
X0, X1, Y0, Y1, QM = 372, 645, 262, 62, 4.0


def px(q):
    return X0 + q / QM * (X1 - X0)


def py(i):
    return Y0 - (max(log10(max(i, 1e-12)), FLOOR) - FLOOR) / -FLOOR * (Y0 - Y1)


out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {Y1 - 6}V{Y0}H{X1}'
           + "".join(f"M{px(n):.1f} {Y0}v4" for n in range(5))
           + "".join(f"M{X0} {py(10 ** n):.1f}h-4" for n in range(FLOOR, 1)) + '"/>')
for f, c, dash in ((slit, BLUE, ""), (airy, RED, ' stroke-dasharray="7 3"')):
    pts = " ".join(f"{px(i / 80):.1f},{py(f(i / 80)):.1f}" for i in range(321))
    out.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="2"{dash}/>')
out.append(f'<path d="M372 16h28" stroke="{BLUE}" stroke-width="2"/>'
           f'<path d="M372 36h28" stroke="{RED}" stroke-width="2" stroke-dasharray="7 3"/></g>')
out.append('<text x="407" y="20">slit of width a</text>')
out.append('<text x="407" y="40">circular hole of diameter a</text>')
out.append('<g text-anchor="middle">')
for n in range(5):
    out.append(f'<text x="{px(n):.1f}" y="{Y0 + 19}">{n}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 42}">a sin θ / λ</text>')
out.append(f'<text transform="translate(322 {(Y0 + Y1) / 2}) rotate(-90)">intensity / central value'
           '</text></g>')
for n, s in ((0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "10⁻³"), (-4, "10⁻⁴")):
    out.append(f'<text x="{X0 - 7}" y="{py(10 ** n) + 5:.1f}" text-anchor="end">{s}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
