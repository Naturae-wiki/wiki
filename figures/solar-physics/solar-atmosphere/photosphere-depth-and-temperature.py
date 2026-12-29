"""Model of the solar photosphere. T(tau) comes from the observed limb darkening at 550 nm; hydrostatic
equilibrium with H-minus opacity then turns optical depth into height. Left: how far a vertical and a slanted
line of sight reach (optical path 1). Right: temperature against height, with optical depths marked.
Used by content/solar-physics/solar-atmosphere/solar-photosphere.md"""
import sys
from math import atan2, cos, exp, log, pi, sin, sqrt
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREY, PALE

K, HP, ME, EV, C, U, G = 1.380649e-23, 6.62607e-34, 9.10938e-31, 1.602177e-19, 2.99792458e8, 1.66054e-27, 274.0
X = HP * C / 550e-9 / K                                   # K
I1 = 1 / (exp(X / 5772) - 1) / 0.805                      # intensity at disc centre
SIG = 4.2e-21 * 8 * (0.754 * 1.5003) ** 1.5 / 2.2543**3   # H-minus cross-section at 550 nm, m^2


def temp(t):
    return X / log(1 + 1 / (I1 * (0.30 + 0.93 * t - 0.115 * t * t)))


def gas(T, P):
    """Density and extinction coefficient per metre for given temperature and pressure."""
    lam = (2 * pi * ME * K * T / HP**2) ** 1.5
    S, nH = lam * exp(-13.598 * EV / K / T), P / K / T / 1.1
    for _ in range(8):
        a = 1e-4 * nH                                     # electrons from metals
        b = a + S
        p = (-b + sqrt(b * b + 4 * S * nH)) / 2           # protons
        nH = (P / K / T - a - p) / 1.1
    minus = (nH - p) * (a + p) / lam / 4 * exp(0.754 * EV / K / T)
    return 1.4 * nH * U, minus * SIG * (1 - exp(-X / T))


def model(n=1500, t0=1e-4, t1=2.9):
    dl, z, rows = log(t1 / t0) / n, 0.0, []
    rho, al = gas(temp(t0), 500.0)
    P = sqrt(2 * G * t0 * 500 * rho / al)
    for i in range(n + 1):
        t = t0 * exp(i * dl)
        rho, al = gas(temp(t), P)
        rows.append((t, z, temp(t), P))
        tm = t * exp(dl / 2)
        rm, am = gas(temp(tm), P + t * G * rho / al * dl / 2)
        P += tm * G * rm / am * dl
        z -= tm / am * dl
    z1 = next(r[1] for r in rows if r[0] >= 1)
    return [(t, (z - z1) / 1e3, T, P) for t, z, T, P in rows]


M = model()


def height(t):
    return next(r[1] for r in M if r[0] >= t)


d = Diagram(740, 400)
TOP, BOT = 50, 340


def y(z):
    return BOT - (z + 50) / 500 * (BOT - TOP)


# left: lines of sight
L, R = 75, 330
for za, zb, c in ((-50, 0, "#f0c98a"), (0, height(0.1), "#f5dcb0"), (height(0.1), height(0.01), "#f9ebd2")):
    d.box(L, y(zb), R - L, y(za) - y(zb), fill=c, stroke="none")
d.line([(L, TOP), (L, BOT)])
for z in (0, 100, 200, 300, 400):
    d.line([(L - 5, y(z)), (L, y(z))])
    d.text(L - 9, y(z), z, size=13, anchor="end")
d.text(4, 24, "height (km)", size=13, anchor="start")
for x0, x1, zz, col, s in ((160, 160, 0, BLUE, "centre of disc"), (215, 318, height(0.2), RED, "near the limb")):
    d.shapes.append(f'<path d="M{x0} {y(zz):.1f} L{x1} {TOP + 14}" stroke="{col}" stroke-width="2.5"/>')
    a = atan2(TOP + 14 - y(zz), x1 - x0)
    d._head(x1 + 6 * cos(a), TOP + 14 + 6 * sin(a), a, col, size=11)
    d.node(x0, y(zz), "", r=5, fill=col, stroke=col)
    d.text(x1, 24, s, size=13, color=col, bold=True)
d.text(173, y(0) + 14, "vertical path = 1", size=13, anchor="start")
d.text(227, y(height(0.2)) + 13, "slant path = 1", size=13, anchor="start")

# right: temperature
A, B, T0, T1 = 420, 700, 4500, 7500


def x(T):
    return A + (T - T0) / (T1 - T0) * (B - A)


d.line([(A, TOP), (A, BOT), (B, BOT)])
for T in (4500, 5500, 6500, 7500):
    d.line([(x(T), BOT), (x(T), BOT + 5)])
    d.text(x(T), BOT + 17, T, size=13)
for z in (0, 100, 200, 300, 400):
    d.line([(A - 5, y(z)), (A, y(z))])
    d.text(A - 9, y(z), z, size=13, anchor="end")
d.text((A + B) / 2, BOT + 40, "temperature (K)", size=13)
pts = [(x(T), y(z)) for t, z, T, P in M[::12] + [M[-1]] if z < 445]
d.shapes.append('<path d="M' + " L".join("%.1f %.1f" % p for p in pts) + f'" fill="none" stroke="{INK}" stroke-width="2.5"/>')
for t, s in ((0.01, "optical depth 0.01"), (0.1, "0.1"), (0.2, "0.2 (seen near the limb)"), (1, "1 (seen at the centre)"), (2.9, "2.9")):
    r = next(q for q in M if q[0] >= t)
    col = {0.2: RED, 1: BLUE}.get(t, INK)
    d.node(x(r[2]), y(r[1]), "", r=5, fill=col, stroke=col)
    if t == 2.9:
        d.text(x(r[2]) + 9, y(r[1]) - 6, s, size=13, anchor="start")
    else:
        d.text(x(r[2]) + 11, y(r[1]) - 8, s, size=13, anchor="start", color=col)
d.save(__file__)
if __name__ == "__main__":
    for t in (0.001, 0.01, 0.1, 0.2, 1, 2.9):
        print(t, ["%.4g" % v for v in next(q for q in M if q[0] >= t)[1:]], "%.3g %.3g" % gas(*next(q for q in M if q[0] >= t)[2:]))
