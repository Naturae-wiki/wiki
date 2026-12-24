"""Left: worldline of constant proper acceleration in flat spacetime crossing the equally spaced crests
of a right-moving light wave, with marks at equal proper times. Right: particles created per mode when
the frequency of a field mode doubles in a time D: exact formula and numerical integration.
Used by content/relativity/advanced-topics/qft-in-curved-spacetime.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/advanced-topics/accelerated-observer-and-particle-creation.py
"""
from math import cosh, log10, pi, sinh, sqrt, tanh
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def exact(d, w1=1.0, w2=2.0):
    """Number of quanta for a tanh change of omega^2 with duration d."""
    return sinh(pi * d * (w2 - w1) / 2) ** 2 / (sinh(pi * d * w1) * sinh(pi * d * w2))


def numeric(d):
    """Same number from q'' = -omega^2 q, fourth-order Runge-Kutta."""
    end = 12 * d + 0.5
    n = 6000
    h = 2 * end / n
    q, p, t = 1 / sqrt(2) + 0j, -1j / sqrt(2), -end

    def acc(t, q):
        return -(1 + 1.5 * (1 + tanh(t / d))) * q
    for _ in range(n):
        a1 = acc(t, q)
        a2 = acc(t + h / 2, q + h / 2 * p)
        a3 = acc(t + h / 2, q + h / 2 * p + h * h / 4 * a1)
        a4 = acc(t + h, q + h * p + h * h / 2 * a2)
        q, p = q + h * p + h * h / 6 * (a1 + a2 + a3), p + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        t += h
    return abs(2 * q - 1j * p) ** 2 / 4


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: spacetime diagram, unit c^2/alpha ---
K, OX, OY = 62.0, 45, 160               # scale and pixel of the origin
XM, TM = 3.7, 2.0


def sx(x):
    return OX + K * x


def sy(t):
    return OY - K * t


crests = []
u = -3.6
while u < 1.9:
    if abs(u) > 1e-9:                   # crest ct - x = u, clipped to the box
        t0, t1 = max(-TM, u), min(TM, XM + u)
        if t1 > t0:
            crests.append(f"M{sx(t0 - u):.1f} {sy(t0):.1f}L{sx(t1 - u):.1f} {sy(t1):.1f}")
    u = round(u + 0.4, 6)
out.append(f'<path d="{"".join(crests)}" stroke="{BLUE}" stroke-width="1" fill="none"/>')
out.append(f'<path d="M{sx(0)} {sy(0)}L{sx(TM):.0f} {sy(TM):.0f}" stroke="{RED}" stroke-width="2.2" '
           f'stroke-dasharray="7 4"/>')
path = " ".join(f"{sx(cosh(s / 20)):.1f},{sy(sinh(s / 20)):.1f}" for s in range(-28, 29))
out.append(f'<polyline points="{path}" fill="none" stroke="{INK}" stroke-width="3"/>')
for i in range(-3, 4):
    s = i * 0.45
    out.append(f'<circle cx="{sx(cosh(s)):.1f}" cy="{sy(sinh(s)):.1f}" r="4.5" fill="#fff" stroke="{INK}" stroke-width="2"/>')
out.append(f'<path d="M{OX} {sy(-TM):.0f}V{sy(TM) - 6:.0f}M{OX} {OY}H{sx(XM):.0f}" stroke="{INK}" fill="none"/>')
out.append(f'<text x="{OX - 10}" y="{sy(TM) + 4:.0f}" text-anchor="end">ct</text>'
           f'<text x="{sx(XM) + 5:.0f}" y="{OY + 4}">x</text>')
out.append(f'<text x="{OX}" y="{sy(-TM) + 24:.0f}">dashed: horizon</text>')
out.append(f'<text x="{OX}" y="{sy(-TM) + 42:.0f}">thin lines: crests of a light wave</text>')

# --- Right: number of quanta ---
X0, X1, Y0, Y1 = 420, 640, 270, 36
D_MAX, LO, HI = 1.6, -5.0, 0.0


def px(d):
    return X0 + d / D_MAX * (X1 - X0)


def py(n):
    return Y0 - (log10(n) - LO) / (HI - LO) * (Y0 - Y1)


ds = [0.001] + [i * 0.04 for i in range(1, 41)]
out.append(f'<path d="M{X0} {py(0.125):.1f}H{X1}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<polyline points="{" ".join(f"{px(d):.1f},{py(exact(d)):.1f}" for d in ds)}" '
           f'fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
for d in (0.05, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5):
    out.append(f'<circle cx="{px(d):.1f}" cy="{py(numeric(d)):.1f}" r="4.5" fill="none" stroke="{RED}" stroke-width="1.8"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{X0} {py(10.0 ** e):.1f}h-4" for e in range(-5, 1))
           + "".join(f"M{px(d):.1f} {Y0}v4" for d in (0, .5, 1, 1.5)) + f'" fill="none" stroke="{INK}"/>')
for e, s in ((0, "1"), (-1, "0.1"), (-2, "0.01"), (-3, "0.001"), (-4, "0.0001"), (-5, "0.00001")):
    out.append(f'<text x="{X0 - 8}" y="{py(10.0 ** e) + 4:.1f}" text-anchor="end">{s}</text>')
for d in ("0", "0.5", "1", "1.5"):
    out.append(f'<text x="{px(float(d)):.1f}" y="{Y0 + 18}" text-anchor="middle">{d}</text>')
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 40}" text-anchor="middle">duration Δ, in units of 1/ω₁</text>')
out.append(f'<text x="{X1}" y="20" text-anchor="end">particles created per mode</text>')
out.append(f'<text x="{X1}" y="{py(0.125) - 8:.0f}" text-anchor="end">sudden: 1/8</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
