"""Kelvin-Helmholtz instability: roll-up of a vortex sheet, and growth rate against wavenumber.

Left: the interface between two streams of equal density, followed numerically as a row of 200
vortices per wavelength with a smoothed velocity field (smoothing length squared 0.25 in the
variables of Krasny's method), at three times in units of wavelength / velocity difference.
Right: growth rate of a small wave for a sharp interface and for a layer of thickness D in which
the velocity changes linearly (Rayleigh's dispersion relation).
Used by content/fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, cosh, exp, pi, sin, sinh, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def arrow(x0, x1, y, color, w=1.6, s=8):
    d = 1 if x1 > x0 else -1
    return (f'<path d="M{x0} {y}H{x1 - d * s}" stroke="{color}" stroke-width="{w}"/>'
            f'<polygon points="{x1},{y} {x1 - d * s},{y - 3.2} {x1 - d * s},{y + 3.2}" fill="{color}"/>')


def poly(pts, color, w=2.0, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


# --- Roll-up: lengths in wavelengths, velocity difference 1, upper stream to the right ---
N, SMOOTH2, DT = 200, 0.25, 0.05


def speed(state):
    sh = [(sinh(2 * pi * y), cosh(2 * pi * y), sin(2 * pi * x), cos(2 * pi * x)) for x, y in state]
    res = []
    for a, b, c, d in sh:
        u = v = 0.0
        for a2, b2, c2, d2 in sh:
            den = b * b2 - a * a2 - d * d2 - c * c2 + SMOOTH2
            u += (a * b2 - b * a2) / den
            v -= (c * d2 - d * c2) / den
        res.append((u / (2 * N), v / (2 * N)))
    return res


def step(state):
    def moved(k, h):
        return [(x + h * u, y + h * v) for (x, y), (u, v) in zip(state, k)]
    k1 = speed(state)
    k2 = speed(moved(k1, DT / 2))
    k3 = speed(moved(k2, DT / 2))
    k4 = speed(moved(k3, DT))
    return [(x + DT / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), y + DT / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]))
            for (x, y), a, b, c, d in zip(state, k1, k2, k3, k4)]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']
out.append(text(170, 20, "An interface rolls up"))
state = [(i / N, 0.03 * sin(2 * pi * i / N)) for i in range(N)]
ROWS = {0.0: 78, 1.5: 168, 3.0: 262}
LAM, X0 = 132, 66
t = 0.0
for n in range(61):
    t = n * DT
    for when, yc in ROWS.items():
        if abs(t - when) < 1e-9:
            pts = [(X0 + LAM * (x + m), yc - LAM * y) for m in (0, 1) for x, y in state[::1 if when > 2 else 3]]
            pts.append((X0 + LAM * (state[0][0] + 2), yc - LAM * state[0][1]))
            out.append(poly(pts, RED, 1.8))
            out.append(text(56, yc + 5, f"t = {when:g}", INK, "end"))
    state = step(state)
out.append(arrow(150, 210, 50, BLUE) + text(218, 54, "½ΔU", BLUE, "start"))
out.append(arrow(210, 150, 106, BLUE) + text(218, 110, "½ΔU", BLUE, "start"))
out.append(text(190, 313, "time in units of λ/ΔU"))

# --- Growth rate ---
XL, YB, XR, YT = 398, 262, 642, 44


def px(k):
    return XL + k / 1.6 * (XR - XL)


def py(s):
    return YB - s / 0.6 * (YB - YT)


def layer(k):
    return 0.5 * sqrt(max(0.0, exp(-2 * k) - (1 - k) ** 2))


out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" stroke="{INK}"/>')
for i in range(0, 9, 2):
    k = i / 5
    out.append(f'<path d="M{px(k):.1f} {YB}v4" stroke="{INK}"/>' + text(px(k), YB + 18, f"{k:.1f}"))
for i in range(0, 7, 2):
    s = i / 10
    out.append(f'<path d="M{XL - 4} {py(s):.1f}h4" stroke="{INK}"/>' + text(XL - 7, py(s) + 5, f"{s:.1f}", anchor="end"))
out.append(poly([(px(0), py(0)), (px(1.18), py(.59))], BLUE, 2, "7 4"))
out.append(poly([(px(k), py(layer(k))) for k in [1.27846 * sin(pi * i / 80) for i in range(41)]], RED, 2.5))
out.append(f'<path d="M{px(.797):.1f} {py(.2012):.1f}V{YB}" stroke="{RED}" stroke-dasharray="2 4"/>')
out.append(f'<circle cx="{px(.797):.1f}" cy="{py(.2012):.1f}" r="4" fill="{RED}"/>')
out.append(text(px(.66), py(.47), "sharp interface", BLUE, "end"))
out.append(text(px(.8), py(.235), "layer of thickness D", RED, "start"))
out.append(text(px(1.42), py(.05), "stable", RED))
out.append(text((XL + XR) / 2, 20, "Growth rate × D/ΔU"))
out.append(text((XL + XR) / 2, YB + 40, "wavenumber × D"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
