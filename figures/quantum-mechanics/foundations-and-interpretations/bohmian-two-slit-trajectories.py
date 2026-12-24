"""Bohmian trajectories behind two Gaussian slits.

The wave function is the sum of two free Gaussian packets of initial width s (standard deviation of
|psi|^2) centred at y = -4s and +4s. The guiding equation dy/dt = (hbar/m) Im(psi'/psi) is integrated
with a Runge-Kutta scheme from starting points spread evenly in probability. Time is in units of
tau = 2 m s^2 / hbar. Right: |psi|^2 at the final time with the arrival points of the same trajectories.
Used by content/quantum-mechanics/foundations-and-interpretations/bohmian-mechanics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/foundations-and-interpretations/bohmian-two-slit-trajectories.py
"""
from cmath import exp, sqrt as csqrt
from math import erf, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 660, 330
D, T_END, Y_MAX = 4.0, 5.0, 17.0     # slit half-distance, final time, plotted range (units s and tau)
X0, X1, YT, YB = 56, 440, 34, 284    # left plot area
XD = 470                             # zero line of the density plot


def wave(y, t):
    """psi and its derivative; with length unit s and time unit tau, hbar/m = 2."""
    c = 1 + 1j * t
    psi = der = 0
    for d in (-D, D):
        g = exp(-(y - d) ** 2 / (4 * c)) / csqrt(c)
        psi += g
        der += -(y - d) / (2 * c) * g
    return psi, der


def velocity(y, t):
    psi, der = wave(y, t)
    return 2 * (der / psi).imag


def trajectory(y, steps=4000):
    dt, t, path = T_END / steps, 0.0, [y]
    for _ in range(steps):
        a = velocity(y, t)
        b = velocity(y + a * dt / 2, t + dt / 2)
        c = velocity(y + b * dt / 2, t + dt / 2)
        d = velocity(y + c * dt, t + dt)
        y, t = y + (a + 2 * b + 2 * c + d) * dt / 6, t + dt
        path.append(y)
    return path


def quantile(q):
    """Point of a unit Gaussian below which the probability is q."""
    lo, hi = -6.0, 6.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 0.5 * (1 + erf(mid / sqrt(2))) < q else (lo, mid)
    return lo


def px(t):
    return X0 + t / T_END * (X1 - X0)


def py(y):
    return (YT + YB) / 2 - y / Y_MAX * (YB - YT) / 2


N = 11
upper = [trajectory(D + quantile((i + 0.5) / N)) for i in range(N)]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">',
       '<g fill="none" stroke-width="1.2">']
ends = []
for sign, colour, dash in ((1, BLUE, ""), (-1, RED, ' stroke-dasharray="6 2"')):
    lines = []
    for path in upper:
        pts = [(px(k * T_END / 4000), py(sign * path[k])) for k in range(0, 4001, 100)]
        lines.append("M" + "L".join(f"{a:.0f} {b:.1f}" for a, b in pts))
        ends.append((sign * path[-1], colour, sign))
    out.append(f'<path d="{"".join(lines)}" stroke="{colour}"{dash}/>')
out.append("</g>")

# Axes of the left plot
out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {YT}V{YB}H{X1}"/>')
out.append('<path d="' + "".join(f"M{px(t):.1f} {YB}v4" for t in range(6))
           + "".join(f"M{X0} {py(y):.1f}h-4" for y in range(-16, 17, 8)) + '"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke-dasharray="2 4"/>')
# Density at the final time, and arrival points on its base line
dens = [(y / 10, abs(wave(y / 10, T_END)[0]) ** 2) for y in range(-170, 171, 2)]
top = max(v for _, v in dens)
out.append(f'<path d="M{XD} {YT}V{YB}"/>')
out.append('<polyline stroke-width="2" points="'
           + " ".join(f"{XD + 150 * v / top:.1f},{py(y):.1f}" for y, v in dens) + '"/></g>')
for y, colour, sign in ends:
    if sign > 0:
        out.append(f'<circle cx="{XD - 7}" cy="{py(y):.1f}" r="2.6" fill="{colour}"/>')
    else:
        out.append(f'<rect x="{XD - 9.5}" y="{py(y) - 2.5:.1f}" width="5" height="5" fill="{colour}"/>')

out.append('<g text-anchor="middle">')
for t in range(6):
    out.append(f'<text x="{px(t):.1f}" y="{YB + 17}">{t}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{YB + 37}">time t / τ</text>')
out.append(f'<text transform="translate(15 {(YT + YB) / 2:.0f}) rotate(-90)">position y / σ₀</text>')
out.append(f'<text x="545" y="{YB + 17}">|ψ|² at t = 5τ</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="18">trajectories</text>')
out.append('<text x="545" y="18">arrivals and density</text></g>')
out.append('<g text-anchor="end">')
for y in range(-16, 17, 8):
    out.append(f'<text x="{X0 - 7}" y="{py(y) + 4:.1f}">{str(y).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{X0 + 6}" y="{py(9.5):.0f}" fill="{BLUE}">upper slit (solid)</text>')
out.append(f'<text x="{X0 + 6}" y="{py(-10.5):.0f}" fill="{RED}">lower slit (dashed)</text>')
out.append("</svg>")

if __name__ == "__main__":
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
