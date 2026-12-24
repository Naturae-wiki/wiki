"""Thermal bremsstrahlung: one encounter, and the spectrum of an ionized cloud.

Left: hyperbolic path of an electron deflected by an ion, computed from the Kepler-like orbit, with
the force at closest approach and the impact parameter b. Right: intensity of a hydrogen cloud with
T = 8000 K, 10^9 electrons per cubic metre and a depth of 1 pc, B_nu (1 - exp(-tau)), with the
free-free absorption coefficient of the page and the radio Gaunt factor g, joined smoothly to 1 at
high frequency as ln(exp(g) + e).
Used by content/astrophysics/radiative-processes/thermal-bremsstrahlung.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/radiative-processes/bremsstrahlung-encounter-and-spectrum.py
"""
from math import acos, cos, exp, expm1, log, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
H_P, C, K_B, M_E = 6.62607015e-34, 2.99792458e8, 1.380649e-23, 9.1093837e-31
K_E2 = 2.30707755e-28                       # e^2 / (4 pi eps0), J m
T, N_E, DEPTH = 8000.0, 1e9, 3.0857e16
W, H = 680, 340


def planck(nu):
    return 2 * H_P * nu**3 / C**2 / expm1(H_P * nu / (K_B * T))


def gaunt(nu):
    arg = (2 * K_B * T) ** 1.5 / (pi * K_E2 * sqrt(M_E) * nu)
    return log(exp(sqrt(3) / pi * (log(arg) - 2.5 * 0.5772157)) + exp(1))


def tau(nu):
    eps = 32 * pi / 3 * K_E2**3 / (M_E * C**3) * sqrt(2 * pi / (3 * K_B * M_E * T))
    eps *= N_E**2 * gaunt(nu) * exp(-H_P * nu / (K_B * T))
    return eps / (4 * pi * planck(nu)) * DEPTH


def head(x, y, ux, uy, color):
    """Arrowhead with its tip at (x, y), pointing along the unit vector (ux, uy)."""
    a, b = x - 10 * ux, y - 10 * uy
    return (f'<polygon points="{x:.1f},{y:.1f} {a - 4 * uy:.1f},{b + 4 * ux:.1f} '
            f'{a + 4 * uy:.1f},{b - 4 * ux:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: attractive hyperbola with the ion in the focus, incoming path along +x above the ion ---
ION, ECC, P = (150, 200), 1.7, 95.0
f_inf = acos(-1 / ECC)
b = P / sqrt(ECC**2 - 1)
# incoming direction must be +x: the incoming asymptote is at angle -f_inf from pericentre
turn = pi + f_inf                            # polar angle of pericentre, clockwise motion
pts = []
for i in range(81):
    f = f_inf * 0.985 * (-1 + i / 40)
    r = P / (1 + ECC * cos(f))
    ang = turn - pi - (f + f_inf) + pi - f_inf  # clockwise in the upward-y frame
    pts.append((ION[0] + r * cos(ang), ION[1] - r * sin(ang)))
pts = [p for p in pts if 12 < p[0] < 292 and 20 < p[1] < 318]
out.append(f'<path d="M12 {ION[1] - b:.1f}H285M12 {ION[1]}H{ION[0]}" stroke="{INK}" '
           'stroke-dasharray="3 4" fill="none"/>')
line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
out.append(f'<polyline points="{line}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
(xa, ya), (xb, yb) = pts[-2:]
n = sqrt((xb - xa) ** 2 + (yb - ya) ** 2)
out.append(head(xb, yb, (xb - xa) / n, (yb - ya) / n, BLUE))
out.append(f'<circle cx="{ION[0]}" cy="{ION[1]}" r="13" fill="{RED}"/>'
           f'<text x="{ION[0]}" y="{ION[1] + 5}" text-anchor="middle" fill="#fff">+</text>'
           f'<text x="{ION[0]}" y="{ION[1] + 32}" text-anchor="middle">ion, charge Ze</text>')
near = min(pts, key=lambda q: (q[0] - ION[0]) ** 2 + (q[1] - ION[1]) ** 2)
d = sqrt((near[0] - ION[0]) ** 2 + (near[1] - ION[1]) ** 2)
ux, uy = (ION[0] - near[0]) / d, (ION[1] - near[1]) / d
tip = (near[0] + 0.55 * d * ux, near[1] + 0.55 * d * uy) if d > 40 else (near[0] + 20 * ux, near[1] + 20 * uy)
out.append(f'<path d="M{near[0]:.1f} {near[1]:.1f}L{tip[0] - 6 * ux:.1f} {tip[1] - 6 * uy:.1f}" '
           f'stroke="{INK}" stroke-width="2"/>' + head(*tip, ux, uy, INK))
out.append(f'<circle cx="{near[0]:.1f}" cy="{near[1]:.1f}" r="5" fill="{BLUE}"/>')
# photon leaving
wave = [(near[0] + 8 + s * 0.8 - 5 * sin(s / 3.2) * 0.6, near[1] - 8 - s * 0.6 - 5 * sin(s / 3.2) * 0.8)
        for s in range(0, 81, 2)]
out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in wave)
           + f'" fill="none" stroke="{RED}" stroke-width="1.8"/>')
out.append(head(wave[-1][0] + 8, wave[-1][1] - 6, 0.8, -0.6, RED))
out.append(f'<text x="{wave[-1][0] + 14:.0f}" y="{wave[-1][1] - 8:.0f}" fill="{RED}">photon</text>')
out.append(f'<path d="M34 {ION[1] - b + 2:.1f}V{ION[1] - 2}" stroke="{INK}"/>'
           f'<text x="40" y="{ION[1] - b / 2 + 5:.0f}" font-style="italic">b</text>')
out.append(f'<text x="14" y="{ION[1] - b - 9:.0f}" fill="{BLUE}">electron</text>')
out.append('<text x="12" y="16">one encounter</text>')

# --- Right: spectrum ---
X0, X1, Y0, Y1 = 385, 664, 285, 30
LX, LY = (7, 15.6), (-23, -13)


def px(v):
    return X0 + (v - LX[0]) / (LX[1] - LX[0]) * (X1 - X0)


def py(v):
    return Y0 - (v - LY[0]) / (LY[1] - LY[0]) * (Y0 - Y1)


def power(k):
    return "10" + str(k).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(k):.1f} {Y0}v5" for k in range(7, 16))
           + "".join(f"M{X0} {py(k):.1f}h-5" for k in range(-23, -12, 2)) + f'" stroke="{INK}" fill="none"/>')
black, cloud = [], []
for i in range(173):
    lx = LX[0] + i * 0.05
    nu = 10**lx
    vals = planck(nu), planck(nu) * -expm1(-tau(nu))
    for lst, v in zip((black, cloud), vals):
        if v > 0 and LY[0] <= log10(v) <= LY[1] and (lst is cloud or nu < 1e12):
            lst.append(f"{px(lx):.1f},{py(log10(v)):.1f}")
out.append(f'<polyline points="{" ".join(black)}" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4"/>')
out.append(f'<polyline points="{" ".join(cloud)}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
lo, hi = 1e8, 1e10
while hi / lo > 1.0001:
    mid = sqrt(lo * hi)
    lo, hi = (mid, hi) if tau(mid) > 1 else (lo, mid)
xt = px(log10(lo))
out.append(f'<path d="M{xt:.1f} {py(-18.2):.1f}V{Y0}" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<text x="{xt + 6:.0f}" y="{Y0 - 40}">τ = 1</text>')
out.append(f'<text x="{px(10.6):.0f}" y="{py(-15.2):.0f}" fill="{RED}">blackbody</text>')
out.append(f'<text x="{px(10.7):.0f}" y="{py(-19.7):.0f}" fill="{BLUE}">thin: almost flat</text>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{px(k):.1f}" y="{Y0 + 21}">{power(k)}</text>' for k in range(7, 16, 2)]
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 45}">frequency (Hz)</text>')
out.append(f'<text transform="translate(326 {(Y0 + Y1) / 2:.0f}) rotate(-90)">intensity (W per m² per sr per Hz)</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="{X0 - 8}" y="{py(k) + 5:.1f}">{power(k)}</text>' for k in range(-23, -12, 2)]
out.append(f'</g><text x="{X0}" y="16">a whole cloud at 8000 K</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
