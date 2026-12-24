"""Radiation of a circular binary according to the quadrupole formula.

Left: polar diagram of the power per unit solid angle, ((1 + cos^2 i)/2)^2 + cos^2 i, against the
angle i from the orbital axis. Right: strain h(t) seen along the axis for the source-frame masses,
redshift and distance of GW150914, from f(t) = f0 (1 - t/tm)^(-3/8).
Used by content/relativity/gravitational-waves/quadrupole-formula.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/gravitational-waves/binary-pattern-and-chirp.py
"""
from math import cos, pi, radians, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
G, C, MSUN, MPC = 6.6743e-11, 2.99792458e8, 1.98841e30, 3.0857e22
M1, M2 = 36 * 1.09 * MSUN, 29 * 1.09 * MSUN       # masses as observed (redshifted)
M, MC = M1 + M2, (M1 * M2) ** 0.6 / (M1 + M2) ** 0.2
D = 410 * MPC


def freq(tau):
    """Wave frequency (Hz) at the time tau (s) before the end of the inspiral."""
    return (5 / (256 * tau)) ** 0.375 * (G * MC / C**3) ** -0.625 / pi


def strain(tau):
    phase = -2 * (5 * G * MC / C**3) ** -0.625 * tau**0.625
    amp = 4 * (G * MC) ** (5 / 3) * (pi * freq(tau)) ** (2 / 3) / (C**4 * D)
    return amp * cos(phase)


def pattern(i):
    return ((1 + cos(i) ** 2) / 2) ** 2 + cos(i) ** 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: pattern, axis vertical, 55 px per unit
X0, Y0, S = 112, 150, 55
pts = " ".join(f"{X0 + S * pattern(radians(a)) * sin(radians(a)):.1f},"
               f"{Y0 - S * pattern(radians(a)) * cos(radians(a)):.1f}" for a in range(0, 360, 4))
out.append(f'<path d="M{X0} 24V276" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<polygon points="{pts}" fill="{BLUE}" fill-opacity="0.12" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<ellipse cx="{X0}" cy="{Y0}" rx="22" ry="5" fill="none" stroke="{INK}"/>')
out.append(f'<circle cx="{X0 - 22}" cy="{Y0}" r="5"/><circle cx="{X0 + 22}" cy="{Y0}" r="5"/>')
out.append(f'<text x="{X0}" y="16" text-anchor="middle">axis of the orbit</text>')
out.append(f'<text x="{X0 + 34}" y="{Y0 + 5}">plane: 1</text>')
out.append(f'<text x="{X0 + 48}" y="50">axis: 8</text>')
# --- Right: chirp
XL, XR, YM, SY = 296, 646, 150, 30               # SY: pixels per 1e-21
T = 0.2
R_END = 2 * G * M / C**2                          # separation = sum of Schwarzschild radii
f_end = (G * M / R_END**3) ** 0.5 / pi
tau_end = 5 / 256 * (G * MC / C**3) ** (-5 / 3) * (pi * f_end) ** (-8 / 3)


def px(tau):
    return XL + (T - tau) / T * (XR - XL)


taus, tau = [], T
while tau > tau_end:                              # about 26 points per wave period
    taus.append(tau)
    tau -= 1 / (26 * freq(tau))
curve = " ".join(f"{px(t):.1f},{YM - SY * strain(t) / 1e-21:.1f}" for t in taus)
out.append(f'<path d="M{XL} 34V262H{XR}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{XL} {YM}H{XR}" stroke="{INK}" stroke-dasharray="1 4"/>')
out.append(f'<polyline points="{curve}" fill="none" stroke="{RED}" stroke-width="1.8"/>')
ticks = "".join(f"M{px(t):.1f} 262v4" for t in (0.2, 0.15, 0.1, 0.05, 0))
ticks += "".join(f"M{XL} {YM - SY * v}h-4" for v in range(-3, 4))
out.append(f'<path d="{ticks}" stroke="{INK}"/><g text-anchor="middle">')
for t in (0.2, 0.15, 0.1, 0.05, 0):
    out.append(f'<text x="{px(t):.1f}" y="281">{"−" + format(t, "g") if t else "0"}</text>')
out.append('<text x="471" y="297">time, counted from the end (s)</text></g><g text-anchor="end">')
for v in range(-3, 4):
    out.append(f'<text x="{XL - 8}" y="{YM - SY * v + 5}">{str(v).replace("-", "−")}</text>')
out.append(f'</g><text x="{XL - 26}" y="22">strain, in units of 10⁻²¹</text>')
tau35 = 5 / 256 * (G * MC / C**3) ** (-5 / 3) * (pi * 35) ** (-8 / 3)
tau75 = 5 / 256 * (G * MC / C**3) ** (-5 / 3) * (pi * 75) ** (-8 / 3)
for t, name in ((tau35, "35 Hz"), (tau75, "75 Hz")):
    out.append(f'<path d="M{px(t):.1f} 72v18" stroke="{INK}"/>')
    out.append(f'<text x="{px(t):.1f}" y="66" text-anchor="middle">{name}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
