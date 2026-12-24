"""Pendulum at large amplitude: shape of the oscillation and phase portrait.

Left: angle divided by amplitude over one exact period for amplitudes of 10 and 170 degrees, from
a Runge-Kutta solution of theta'' = -sin(theta). Right: curves of constant energy in the plane
(theta, angular velocity / omega_0): oscillations inside the separatrix, rotations outside.
Used by content/mechanics/oscillations/large-amplitude-pendulum.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/large-amplitude-pendulum-waveform-phase.py
"""
from math import asin, cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def poly(points, color=INK, width=2, dash=""):
    path("M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points), color, width, dash)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']


def period(a):
    """T/T_0 from the arithmetic-geometric mean."""
    x, y = 1.0, cos(a / 2)
    for _ in range(30):
        x, y = (x + y) / 2, sqrt(x * y)
    return 1 / x


def wave(a, n=1200):
    """theta at n + 1 equally spaced times over one period, released from rest at a."""
    h = 2 * pi * period(a) / n
    x, v, res = a, 0.0, [a]
    for _ in range(n):
        k1 = v, -sin(x)
        k2 = v + h / 2 * k1[1], -sin(x + h / 2 * k1[0])
        k3 = v + h / 2 * k2[1], -sin(x + h / 2 * k2[0])
        k4 = v + h * k3[1], -sin(x + h * k3[0])
        x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        res.append(x)
    return res


# --- Left: waveform ---
X0, X1, YC, AMP, YB = 56, 316, 139, 100, 254
path(f"M{X0} {YC - 112}V{YB}H{X1}" + "".join(f"M{X0 - 4} {YC - AMP * i / 2:.1f}h4" for i in range(-2, 3))
     + "".join(f"M{X0 + (X1 - X0) * i / 4:.1f} {YB}v4" for i in range(5)))
path(f"M{X0} {YC}H{X1}", INK, 0.6)
for deg, c, dash in ((10, BLUE, "6 4"), (170, RED, "")):
    a = radians(deg)
    w = wave(a)
    poly([(X0 + (X1 - X0) * i / 1200, YC - AMP * w[i] / a) for i in range(0, 1201, 15)], c, 2.2, dash)
text(170, YC + 40, "10°", "start", BLUE)
text(116, YC - 60, "170°", "start", RED)
for i, s in ((-2, "−1"), (-1, "−0.5"), (0, "0"), (1, "0.5"), (2, "1")):
    text(X0 - 8, YC - AMP * i / 2 + 4, s, "end")
for i, s in enumerate(("0", "¼", "½", "¾", "1")):
    text(X0 + (X1 - X0) * i / 4, YB + 18, s, "middle")
text((X0 + X1) / 2, YB + 38, f'time / own period, {it("t")} / {it("T")}', "middle")
text(0, 0, f'{it("θ")} / {it("θ")}₀', "middle", INK, f' transform="translate(14 {YC}) rotate(-90)"')

# --- Right: phase portrait ---
U0, U1, SV = 394, 640, 36                            # SV = pixels per unit of angular velocity


def ux(th):
    return U0 + (th + 1.15 * pi) / (2.3 * pi) * (U1 - U0)


path(f"M{U0} {YC - 112}V{YB}H{U1}" + "".join(f"M{U0 - 4} {YC - SV * i}h4" for i in range(-3, 4))
     + "".join(f"M{ux(pi * i / 2):.1f} {YB}v4" for i in range(-2, 3)))
path(f"M{U0} {YC}H{U1}", INK, 0.6)
for deg, c in ((75, BLUE), (110, BLUE), (145, BLUE)):
    a = radians(deg)
    # Parametrize by psi: sin(theta/2) = k sin(psi), velocity = 2 k cos(psi)
    k = sin(a / 2)
    pts = []
    for i in range(49):
        s = k * sin(2 * pi * i / 48)
        lo = 2 * asin(s)
        pts.append((ux(lo), YC - SV * 2 * k * cos(2 * pi * i / 48)))
    poly(pts, c, 1.6)
M = 1.15 * pi
for s in (1, -1):
    poly([(ux(M * i / 40), YC - s * SV * 2 * abs(cos(M * i / 80))) for i in range(-40, 41)], RED, 2, "6 4")
    poly([(ux(M * i / 24), YC - s * SV * sqrt(2 * (cos(M * i / 24) + 1) + 5)) for i in range(-24, 25)], GREEN, 1.6, "2 3")
for th in (-pi, pi):
    out.append(f'<circle cx="{ux(th):.1f}" cy="{YC}" r="4" fill="{RED}"/>')
out.append(f'<circle cx="{ux(0):.1f}" cy="{YC}" r="3.5" fill="{BLUE}"/>')
text(ux(0), YC - 87, "rotation", "middle", GREEN)
text(ux(0), YC + 94, "separatrix", "middle", RED)
text(ux(0), YC - 9, "oscillation", "middle", BLUE)
for i, s in ((-2, "−180°"), (-1, "−90°"), (0, "0"), (1, "90°"), (2, "180°")):
    text(ux(pi * i / 2), YB + 18, s, "middle")
for i in range(-3, 4):
    text(U0 - 8, YC - SV * i + 4, str(i).replace("-", "−"), "end")
text((U0 + U1) / 2, YB + 38, f'angle {it("θ")}', "middle")
text(0, 0, f'angular velocity / {it("ω")}₀', "middle", INK, f' transform="translate(362 {YC}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
