"""Landau damping of an electron plasma wave with k * lambda_D = 0.5.

Left: the Maxwellian velocity distribution, with the wave's phase velocity (2.83 thermal speeds)
and the neighbouring slower and faster electrons. Right: size of a density ripple against time on
a logarithmic scale. The linearized Vlasov-Poisson system is solved as an integral equation in time,
    n(t) = exp(-(k v_t t)^2 / 2) - wp^2 * integral of s exp(-(k v_t s)^2 / 2) n(t - s) ds,
without assuming any damping formula. Dashed: envelope exp(gamma t) with the root of the
dispersion relation, gamma = -0.1534 wp. Dotted: the same ripple with the field switched off.
Used by content/plasma-physics/kinetic-theory-of-plasmas/landau-damping.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/kinetic-theory-of-plasmas/landau-damping-resonance.py
"""
from math import exp, log10
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 340
K = 0.5                          # wavenumber times Debye length
OMEGA, GAMMA = 1.41566, -0.15336  # root of the dispersion relation, in units of wp
VPH = OMEGA / K                  # phase velocity in thermal speeds
Y0, Y1 = 280, 34
T_END, DT, LOW = 24.0, 0.02, -2.5


def ripple():
    """Density ripple n(t), in units of its initial value, at times i * DT (in 1/wp)."""
    steps = int(T_END / DT) + 1
    free = [exp(-((K * i * DT) ** 2) / 2) for i in range(steps)]
    kernel = [i * DT * free[i] for i in range(steps)]
    n = []
    for i in range(steps):
        n.append(free[i] - DT * sum(kernel[j] * n[i - j] for j in range(1, i + 1)))
    return n


def vx(v):
    return 30 + (v + 1.0) / 5.4 * 280


def vy(g):
    return Y0 - g * (Y0 - 70)


def tx(t):
    return 400 + t / T_END * 262


def ty(n):
    return Y0 - (log10(max(n, 1e-9)) - LOW) / (0.1 - LOW) * (Y0 - Y1)


def band(a, b, color):
    pts = [(vx(a), Y0)] + [(vx(a + (b - a) * i / 8), vy(exp(-((a + (b - a) * i / 8) ** 2) / 2)))
                           for i in range(9)] + [(vx(b), Y0)]
    return ('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" fill="{color}" fill-opacity="0.45" stroke="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(band(VPH - 0.6, VPH, RED) + band(VPH, VPH + 0.6, BLUE))
out.append(f'<g fill="none" stroke="{INK}"><path d="M30 {Y0}H318M400 {Y1}V{Y0}H662"/>')
ticks = "".join(f"M{vx(v):.1f} {Y0}v5" for v in range(0, 5))
ticks += "".join(f"M{tx(t):.1f} {Y0}v5" for t in (0, 5, 10, 15, 20))
ticks += "".join(f"M400 {ty(10.0**e):.1f}h-5" for e in (0, -1, -2))
out.append(f'<path d="{ticks}"/>')
pts = " ".join(f"{vx(v / 20):.1f},{vy(exp(-((v / 20) ** 2) / 2)):.1f}" for v in range(-20, 87, 2))
out.append(f'<polyline points="{pts}" stroke-width="2.2"/>')
out.append(f'<path d="M{vx(VPH):.1f} {Y0}V126" stroke-dasharray="5 4"/>')
floor = 10**LOW
n = ripple()
line = [(tx(i * DT), ty(max(abs(n[i]), floor))) for i in range(0, len(n), 6)]
out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in line)
           + f'" stroke="{RED}" stroke-width="2"/>')
peak = max(range(300, 400), key=lambda i: abs(n[i]))   # a late maximum fixes the envelope's height
amp = abs(n[peak]) / exp(GAMMA * peak * DT)
out.append(f'<path d="M{tx(0):.1f} {ty(amp):.1f}L{tx(T_END):.1f} {ty(amp * exp(GAMMA * T_END)):.1f}" '
           'stroke-dasharray="7 4"/>')
free = " ".join(f"{tx(t / 4):.1f},{ty(exp(-((K * t / 4) ** 2) / 2)):.1f}" for t in range(0, 28))
out.append(f'<polyline points="{free}" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="2 3"/>')
out.append("</g>")
out.append('<g text-anchor="middle">')
for v in range(0, 5):
    out.append(f'<text x="{vx(v):.1f}" y="{Y0 + 20}">{v}</text>')
for t in (0, 5, 10, 15, 20):
    out.append(f'<text x="{tx(t):.1f}" y="{Y0 + 20}">{t}</text>')
out.append(f'<text x="174" y="{Y0 + 44}">electron velocity / thermal speed</text>')
out.append(f'<text x="531" y="{Y0 + 44}">time × plasma frequency</text>')
out.append('<text transform="translate(352 157) rotate(-90)">size of density ripple</text>')
out.append(f'<text x="{vx(VPH):.0f}" y="118">phase velocity</text>')
out.append(f'<text x="{vx(0.62) + 8:.0f}" y="{vy(0.92):.0f}" text-anchor="start">number of electrons</text>')
out.append("</g>")
out.append(f'<text x="{vx(VPH) - 8:.0f}" y="190" fill="{RED}" text-anchor="end">slower:</text>'
           f'<text x="{vx(VPH) - 8:.0f}" y="207" fill="{RED}" text-anchor="end">gain</text>')
out.append(f'<text x="{vx(VPH) + 8:.0f}" y="190" fill="{BLUE}">faster:</text>'
           f'<text x="{vx(VPH) + 8:.0f}" y="207" fill="{BLUE}">lose</text>')
for e, lab in ((0, "1"), (-1, "0.1"), (-2, "0.01")):
    out.append(f'<text x="391" y="{ty(10.0**e) + 5:.1f}" text-anchor="end">{lab}</text>')
out.append(f'<text x="{tx(8.6):.0f}" y="66">dashed: exp(γt)</text>')
out.append(f'<text x="{tx(10.6):.0f}" y="116" fill="{RED}">with electric field</text>')
out.append(f'<text x="{tx(0.6):.0f}" y="{Y0 - 26}" fill="{GREEN}">no field</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
