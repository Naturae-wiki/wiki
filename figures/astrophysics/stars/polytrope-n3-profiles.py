"""Inside a model star: the n = 3 polytrope (Eddington's standard model).

Solves the Lane-Emden equation  (1/xi^2) d/dxi (xi^2 dtheta/dxi) = -theta^n  for n = 3
with a fourth-order Runge-Kutta step, and plots, against r/R:
  density  rho/rho_c = theta^3,
  pressure P/P_c     = theta^4,
  temperature T/T_c  = theta   (ideal gas of fixed composition),
  enclosed mass m/M  = xi^2 |theta'| / (xi_1^2 |theta'(xi_1)|).
It also prints rho_c / rho_mean and P_c R^4 / (G M^2) for the model, used on the page.
Used by content/astrophysics/stars/stellar-structure.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/stars/polytrope-n3-profiles.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
N = 3.0


def deriv(xi, y):
    theta, phi = y                      # phi = dtheta/dxi
    return (phi, -max(theta, 0.0) ** N - 2.0 * phi / xi)


def solve(h=1e-3):
    xi = 1e-6
    y = (1.0 - xi * xi / 6.0, -xi / 3.0)  # series start near the centre
    pts = [(0.0, 1.0, 0.0)]
    while y[0] > 0:
        k1 = deriv(xi, y)
        k2 = deriv(xi + h / 2, tuple(a + h / 2 * b for a, b in zip(y, k1)))
        k3 = deriv(xi + h / 2, tuple(a + h / 2 * b for a, b in zip(y, k2)))
        k4 = deriv(xi + h, tuple(a + h * b for a, b in zip(y, k3)))
        ynew = tuple(a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4))
        if ynew[0] <= 0:                 # linear interpolation to the surface
            f = y[0] / (y[0] - ynew[0])
            xi1, dth1 = xi + f * h, y[1] + f * (ynew[1] - y[1])
            pts.append((xi1, 0.0, dth1))
            return pts, xi1, dth1
        xi, y = xi + h, ynew
        pts.append((xi, y[0], y[1]))


pts, xi1, dth1 = solve()
rho_ratio = xi1 / (3 * abs(dth1))                       # rho_c / rho_mean
w_n = 1.0 / (4 * math.pi * (N + 1) * dth1 ** 2)          # P_c R^4 / (G M^2)
print(f"xi_1 = {xi1:.4f}, theta'(xi_1) = {dth1:.5f}, rho_c/rho_mean = {rho_ratio:.2f}, "
      f"P_c R^4/(G M^2) = {w_n:.2f}")

# plot frame
W, H = 620, 380
L, R, T, B = 70, 450, 30, 320
sx = lambda x: L + (R - L) * x
sy = lambda y: B - (B - T) * y
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=13, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


out.append(f'<path d="M {L} {T} L {L} {B} L {R} {B}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for i in range(6):
    v = i / 5
    out.append(f'<line x1="{sx(v):.1f}" y1="{B}" x2="{sx(v):.1f}" y2="{B + 5}" stroke="{INK}"/>')
    text(sx(v), B + 20, f"{v:.1f}", size=12)
    out.append(f'<line x1="{L - 5}" y1="{sy(v):.1f}" x2="{L}" y2="{sy(v):.1f}" stroke="{INK}"/>')
    text(L - 9, sy(v) + 4, f"{v:.1f}", size=12, anchor="end")
text((L + R) / 2, B + 45, "radius r / R", size=13)
text(22, (T + B) / 2, "fraction of central value", size=13,
     extra=f' transform="rotate(-90 22 {(T + B) / 2})"')

m_norm = xi1 ** 2 * abs(dth1)
curves = [
    ("density", lambda th, xi, d: th ** 3, BLUE, None),
    ("pressure", lambda th, xi, d: th ** 4, RED, "7 4"),
    ("temperature", lambda th, xi, d: th, OCHRE, "2 3"),
    ("mass inside r (/ M)", lambda th, xi, d: xi * xi * abs(d) / m_norm, GREEN, "10 3 2 3"),
]
for label, fn, colour, dash in curves:
    sel = pts[::100] + [pts[-1]]
    d = " ".join(f"{'M' if k == 0 else 'L'} {sx(xi / xi1):.1f} {sy(fn(th, xi, dth)):.1f}"
                 for k, (xi, th, dth) in enumerate(sel))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2.2"{da}/>')

# legend
for k, (label, fn, colour, dash) in enumerate(curves):
    y = 60 + 26 * k
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<line x1="{R + 15}" y1="{y}" x2="{R + 50}" y2="{y}" stroke="{colour}" stroke-width="2.2"{da}/>')
    text(R + 56, y + 4, label.split(" (")[0] if k < 3 else "mass inside r / M", colour, 12, "start")
text(R + 15, 190, f"\u03c1c / \u03c1mean = {rho_ratio:.1f}", INK, 12, "start")
text(R + 15, 210, "n = 3 polytrope", INK, 12, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
