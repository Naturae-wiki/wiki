"""Numerical solution of the four stellar equilibrium equations for chemically uniform stars.

Model: X = 0.70, Z = 0.02; ideal gas plus radiation pressure; electron scattering plus Kramers'
bound-free opacity, 4.34e21 Z (1 + X) rho T^-3.5 / t in SI units, whose correction factor t (between 1
and 100) is tuned so that a star of one solar mass shines with one solar luminosity; textbook pp and
CNO burning rates; the smaller of the radiative and adiabatic gradients. The equations
are integrated from the centre and from the surface and matched at 30 % of the mass.
Left: mass, luminosity and temperature inside the star of one solar mass. Right: the gradient
d ln T / d ln P that radiation alone would need, for 1 and 5 solar masses; above 0.4 it convects.
Used by content/astrophysics/stars/stellar-equilibrium-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script. Needs numpy and scipy.
Run: python figures/astrophysics/stars/four-equations-solved.py
"""
from pathlib import Path

import numpy as np
from scipy.constants import G, c, k, m_u, pi, sigma
from scipy.integrate import solve_ivp
from scipy.optimize import root

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
MSUN, RSUN, LSUN = 1.989e30, 6.957e8, 3.828e26
ARAD = 4 * sigma / c
X, Z = 0.70, 0.02
MU = 1 / (2 * X + 0.75 * (1 - X - Z) + 0.5 * Z)
KRAMERS = 4.34e21 / 10.22   # SI units; 10.22 is the tuned correction factor t
MATCH = 0.3             # fraction of the mass where the two integrations meet


def density(p, t):
    return max(p - ARAD * t**4 / 3, 1e-3 * p) * MU * m_u / (k * t)


def opacity(d, t):
    return 0.02 * (1 + X) + KRAMERS * Z * (1 + X) * d * t**-3.5


def burning(d, t):
    """Energy released in W/kg: pp chain plus CNO cycle, for density d in kg/m^3."""
    t9 = t / 1e9
    pp = 2.4 * X * X * np.exp(-3.38 / t9 ** (1 / 3))
    cno = 4.4e21 * X * Z * np.exp(-15.2 / t9 ** (1 / 3))
    return d / 1000 * t9 ** (-2 / 3) * (pp + cno)


def grad_rad(m, p, t, lum):
    return 3 * opacity(density(p, t), t) * lum * p / (16 * pi * ARAD * c * G * m * t**4)


def equations(m, y):
    """Derivatives of radius, ln P, ln T and luminosity with respect to the enclosed mass m."""
    r, p, t, lum = y[0], np.exp(y[1]), np.exp(y[2]), y[3]
    d = density(p, t)
    dlnp = -G * m / (4 * pi * r**4 * p)
    return [1 / (4 * pi * r * r * d), dlnp, dlnp * min(grad_rad(m, p, t, lum), 0.4), burning(d, t)]


def integrate(guess, mass):
    """The outward and inward solutions for guessed logarithms of P_c, T_c, R/Rsun and L/Lsun."""
    pc, tc, rad, lum = np.exp(guess) * [1, 1, RSUN, LSUN]
    d, m0 = density(pc, tc), 1e-5 * mass
    r0, e = (3 * m0 / (4 * pi * d)) ** (1 / 3), burning(d, tc)
    dlnp = np.log(1 - 2 * pi / 3 * G * d * d * r0 * r0 / pc)
    start = [r0, np.log(pc) + dlnp, np.log(tc) + min(grad_rad(m0, pc, tc, e * m0), 0.4) * dlnp, e * m0]
    ts, ps = (lum / (4 * pi * rad**2 * sigma)) ** 0.25, 1e3
    for _ in range(100):     # photosphere: P = (2/3) g / opacity
        ps = np.sqrt(ps * 2 / 3 * G * mass / rad**2 / opacity(ps * MU * m_u / (k * ts), ts))
    opts = dict(method="LSODA", rtol=1e-8, atol=[1e2, 1e-9, 1e-9, 1e18], dense_output=True)
    return (solve_ivp(equations, (m0, MATCH * mass), start, **opts),
            solve_ivp(equations, (mass * (1 - 1e-13), MATCH * mass), [rad, np.log(ps), np.log(ts), lum],
                      **opts))


def star(msun, guess):
    def mismatch(x):
        a, b = (s.y[:, -1] for s in integrate(x, msun * MSUN))
        return [np.log(a[0] / b[0]), a[1] - b[1], a[2] - b[2], (a[3] - b[3]) / (LSUN * np.exp(x[3]))]
    sol = root(mismatch, guess, options={"eps": 1e-5, "factor": 1})
    assert max(abs(sol.fun)) < 1e-5
    print(f"{msun} Msun: Pc {np.exp(sol.x[0]):.3g} Pa, Tc {np.exp(sol.x[1]):.3g} K, "
          f"R {np.exp(sol.x[2]):.3f}, L {np.exp(sol.x[3]):.4g}")
    inner, outer = integrate(sol.x, msun * MSUN)
    return lambda q: (inner if q < MATCH else outer).sol(q * msun * MSUN), np.exp(sol.x)


sun, csun = star(1, np.log([1.76e16, 1.46e7, 0.86, 1.0]))
big, cbig = star(5, np.log([6.7e15, 2.69e7, 2.11, 799]))

W, H, Y0, Y1 = 700, 340, 280, 34


def path(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="2.3"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def lx(x):
    return 56 + 260 * x


def ly(v):
    return Y0 - v * (Y0 - Y1 - 14)


def rx(q):
    return 420 + 260 * q


def ry(g):
    return Y0 - g / 1.2 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       f'<rect x="420" y="{Y1}" width="260" height="{ry(0.4) - Y1:.1f}" fill="{RED}" fill-opacity="0.08"/>',
       f'<path d="M56 {Y1}V{Y0}H316M420 {Y1}V{Y0}H680'
       + "".join(f"M{lx(v / 4):.0f} {Y0}v5M56 {ly(v / 4):.1f}h-5M{rx(v / 4):.0f} {Y0}v5" for v in range(5))
       + "".join(f"M420 {ry(v / 5):.1f}h-5" for v in range(0, 7, 2))
       + f'" fill="none" stroke="{INK}"/>',
       f'<path d="M420 {ry(0.4):.1f}H680" stroke="{INK}" stroke-dasharray="3 3"/>']
qs = [1e-4 * 1.35**i for i in range(29)] + [0.5 + 0.02 * i for i in range(24)] + [0.98, 0.995, 0.9995, 0.99999]
rows = [(q, sun(q)) for q in qs]
R1, L1 = csun[2] * RSUN, csun[3] * LSUN
out.append(path([(lx(y[0] / R1), ly(q)) for q, y in rows], INK))
out.append(path([(lx(y[0] / R1), ly(y[3] / L1)) for q, y in rows], RED, "8 4"))
out.append(path([(lx(y[0] / R1), ly(np.exp(y[2]) / csun[1])) for q, y in rows], BLUE, "2 3"))
for s, col, dash in ((sun, INK, ""), (big, RED, "8 4")):
    pts = [(q, grad_rad(q * (1 if s is sun else 5) * MSUN, np.exp(s(q)[1]), np.exp(s(q)[2]), s(q)[3]))
           for q in [0.004 + 0.012 * i for i in range(81)]]
    out.append(path([(rx(q), ry(g)) for q, g in pts if g < 1.2], col, dash))
    print("convective core up to m/M =", max([q for q, g in pts if g > 0.4], default=0))
for v in range(5):
    out += [text(lx(v / 4), Y0 + 20, f"{v / 4:g}", INK, "middle"),
            text(rx(v / 4), Y0 + 20, f"{v / 4:g}", INK, "middle"),
            text(47, ly(v / 4) + 5, f"{v / 4:g}", INK, "end")]
for v in range(0, 7, 2):
    out.append(text(411, ry(v / 5) + 5, f"{v / 5:g}", INK, "end"))
out += [text(186, Y0 + 42, "radius / R", INK, "middle"), text(550, Y0 + 42, "enclosed mass / M", INK, "middle"),
        text(186, 20, "1 solar mass", INK, "middle"),
        '<text transform="translate(16 157) rotate(-90)" text-anchor="middle">fraction of maximum</text>',
        '<text transform="translate(378 157) rotate(-90)" text-anchor="middle">radiative gradient</text>',
        text(lx(0.5), ly(0.83), "mass"), text(lx(0.36), ly(1) - 9, "luminosity", RED),
        text(lx(0.52), ly(0.28), "temperature", BLUE), text(rx(0.98), ry(0.4) - 8, "convection above", INK, "end"),
        text(rx(0.98), ry(0.4) + 18, "radiation below", INK, "end"),
        text(rx(0.16), ry(0.82), "5 solar masses", RED), text(rx(0.03), ry(0.2), "1 solar mass"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")

if __name__ == "__main__":     # numbers quoted in the page
    for q in (0.1, 0.5):
        r, p, t, lum = sun(q)[0], np.exp(sun(q)[1]), np.exp(sun(q)[2]), sun(q)[3]
        d = density(p, t)
        print(f"m/M {q}: r/R {r / R1:.3f} r {r:.4g} P {p:.4g} T {t:.4g} rho {d:.4g} L {lum / LSUN:.4g} "
              f"kappa {opacity(d, t):.4g} grad {grad_rad(q * MSUN, p, t, lum):.3f} mfp {1 / opacity(d, t) / d:.3g}")
