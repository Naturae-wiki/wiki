"""Mass-radius relation of cold white dwarfs (zero temperature, two nucleons per electron).

Solid curve: hydrostatic equilibrium integrated with the exact pressure of a degenerate electron
gas, from slow to ultra-relativistic electrons (Chandrasekhar's model). Dashed curve: the same
with slow electrons only, R proportional to M^(-1/3). Vertical line: the Chandrasekhar limit,
where the exact curve reaches zero radius. The square is the measured mass and radius of Sirius B.
Used by content/astrophysics/compact-objects/white-dwarfs.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/compact-objects/white-dwarf-mass-radius.py
"""
from math import pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"

# CODATA 2018 constants (SI) and IAU 2015 nominal solar values.
HBAR, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11
M_E, M_U = 9.1093837015e-31, 1.66053906660e-27
M_SUN = 1.3271244e20 / G            # nominal GM of the Sun divided by G, in kg
MU_E = 2.0                          # nucleons per electron (helium, carbon, oxygen)
R_EARTH = 6.371e6                   # mean radius of the Earth, m
SIRIUS_B = (1.018, 5.634e6)         # measured mass (solar masses) and radius (m)

# Degenerate electrons with Fermi momentum p_F = x m_e c:
#   density  rho = B x^3,   pressure  P = A [x (2x^2 - 3) sqrt(1 + x^2) + 3 asinh x].
A = M_E**4 * C**5 / (24 * pi**2 * HBAR**3)
B = MU_E * M_U * (M_E * C / HBAR) ** 3 / (3 * pi**2)
OMEGA = 2.018236                    # -xi^2 theta' at the surface of the n = 3 polytrope
M_CH = OMEGA * sqrt(3 * pi) / 2 * (HBAR * C / G) ** 1.5 / (MU_E * M_U) ** 2 / M_SUN


def model(x_c, steps=1500):
    """Mass (solar masses) and radius (m) of the star whose central Fermi momentum is x_c m_e c.

    With y = sqrt(1 + x^2), dP = 8 A x^4 / y dx, so hydrostatic equilibrium dP/dr = -G m rho/r^2
    becomes dy/dr = -(G B / 8 A) m / r^2, to be solved with dm/dr = 4 pi r^2 B (y^2 - 1)^(3/2).
    """
    k = G * B / (8 * A)
    y_c = sqrt(1 + x_c * x_c)
    h = sqrt(1 / (4 * pi * B * k)) / y_c * 8 / steps   # the radius is below 7 of these lengths

    def f(r, y, m):
        rho = B * max(y * y - 1, 0.0) ** 1.5
        return (-k * m / (r * r) if r > 0 else 0.0), 4 * pi * r * r * rho

    r, y, m = 0.0, y_c, 0.0
    while True:
        a1, b1 = f(r, y, m)
        a2, b2 = f(r + h / 2, y + h / 2 * a1, m + h / 2 * b1)
        a3, b3 = f(r + h / 2, y + h / 2 * a2, m + h / 2 * b2)
        a4, b4 = f(r + h, y + h * a3, m + h * b3)
        y_new = y + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        if y_new <= 1:                                   # surface: x = 0
            return m / M_SUN, r + h * (y - 1) / (y - y_new)
        r, y, m = r + h, y_new, m + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)


def slow_radius(mass):
    """Radius (m) for slow electrons only: R M^(1/3) is fixed by one model with small x_c."""
    m0, r0 = model(0.02)
    return r0 * (m0 / mass) ** (1 / 3)


if __name__ == "__main__":
    W, H = 660, 340
    X0, X1, Y0, Y1 = 62, 630, 290, 22
    M_MAX, R_MAX = 1.6, 20.0        # axes: solar masses, thousands of km

    def px(m):
        return X0 + m / M_MAX * (X1 - X0)

    def py(r_km3):
        return Y0 - r_km3 / R_MAX * (Y0 - Y1)

    def it(s):
        return f'<tspan font-style="italic">{s}</tspan>'

    exact = [model(10 ** (-1.2 + 3.4 * i / 70)) for i in range(71)]
    exact = [(m, r / 1e6) for m, r in exact if r / 1e6 <= R_MAX] + [(M_CH, 0.0)]
    slow = [(m, slow_radius(m) / 1e6) for m in (0.14 + 0.02 * i for i in range(74))]
    slow = [(m, r) for m, r in slow if r <= R_MAX]

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
           f'height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
           f'fill="{INK}" stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
    ticks = "".join(f"M{px(m / 5):.0f} {Y0}v4" for m in range(9))
    ticks += "".join(f"M{X0} {py(r):.0f}h-4" for r in range(0, 21, 5))
    out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}"/>')
    out.append(f'<path d="M{X0} {py(R_EARTH / 1e6):.0f}H{X1}" stroke="{OCHRE}" '
               f'stroke-dasharray="1 4"/>')
    out.append(f'<path d="M{px(M_CH):.0f} {Y0}V{Y1}" stroke="{RED}" stroke-dasharray="8 3 2 3"/>')
    pts = " ".join(f"{px(m):.0f},{py(r):.0f}" for m, r in slow)
    out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2" '
               f'stroke-dasharray="6 4"/>')
    pts = " ".join(f"{px(m):.0f},{py(r):.0f}" for m, r in exact)
    out.append(f'<polyline points="{pts}" stroke-width="2"/>')
    out.append(f'<path d="M330 40h28" stroke-width="2"/>')
    out.append(f'<path d="M330 60h28" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 4"/>')
    out.append("</g>")
    sx, sy = px(SIRIUS_B[0]), py(SIRIUS_B[1] / 1e6)
    out.append(f'<rect x="{sx - 5:.0f}" y="{sy - 5:.0f}" width="10" height="10" fill="{GREEN}"/>')
    out.append(f'<rect x="339" y="75" width="10" height="10" fill="{GREEN}"/>')

    out.append('<g text-anchor="middle">')
    for m in range(9):
        out.append(f'<text x="{px(m / 5):.0f}" y="{Y0 + 17}">{m / 5:.1f}</text>')
    out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">mass (solar masses)</text>')
    out.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)">'
               f'radius (thousands of km)</text>')
    out.append("</g>")
    out.append('<g text-anchor="end">')
    for r in range(0, 21, 5):
        out.append(f'<text x="{X0 - 7}" y="{py(r) + 4:.0f}">{r}</text>')
    out.append(f'<text x="{px(M_CH) - 6:.0f}" y="{Y1 + 110}" fill="{RED}">Chandrasekhar</text>')
    out.append(f'<text x="{px(M_CH) - 6:.0f}" y="{Y1 + 126}" fill="{RED}">limit, '
               f'{M_CH:.2f} solar masses</text>')
    out.append("</g>")
    out.append(f'<text x="366" y="44">exact degenerate electron gas</text>')
    out.append(f'<text x="366" y="64" fill="{BLUE}">slow electrons only, '
               f'{it("R")} ∝ {it("M")}<tspan dy="-5" font-size="9">−1/3</tspan></text>')
    out.append(f'<text x="366" y="84" fill="{GREEN}">Sirius B (measured)</text>')
    out.append(f'<text x="{X0 + 8}" y="{py(R_EARTH / 1e6) + 15:.0f}" fill="{OCHRE}">'
               f'radius of the Earth</text>')
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
