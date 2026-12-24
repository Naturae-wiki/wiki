"""Rayleigh-Taylor instability: overturning of an interface, and growth rate against wavelength.

Left: interface between a dense fluid (above) and a slightly lighter one, followed numerically as
a sheet of 200 vortices per wavelength whose circulation is created by the slope of the interface
(small density difference, smoothed velocity field), at three times in units of sqrt(lambda/Ag).
Right: growth rate of a small ripple for water above air, with and without surface tension.
Used by content/fluid-dynamics/instabilities-and-turbulence/rayleigh-taylor-instability.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, cosh, pi, sin, sinh, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, w=2.0, dash="", fill="none"):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f = f' fill="{fill}"' if fill != "none" else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}{f}/>'


# --- Interface: lengths in wavelengths, A g = 1; g[i] is the clockwise circulation of vortex i ---
N, SMOOTH2, DT = 200, 0.12, 0.02


def rates(state):
    sh = [(sinh(2 * pi * y), cosh(2 * pi * y), sin(2 * pi * x), cos(2 * pi * x), g) for x, y, g in state]
    res = []
    for i, (a, b, c, d, _) in enumerate(sh):
        u = v = 0.0
        for a2, b2, c2, d2, g in sh:
            q = 0.5 * g / (b * b2 - a * a2 - d * d2 - c * c2 + SMOOTH2)
            u += (a * b2 - b * a2) * q
            v -= (c * d2 - d * c2) * q
        res.append((u, v, state[i - 1][1] - state[(i + 1) % N][1]))   # -2 A g dy, central difference
    return res


def step(state):
    def moved(k, h):
        return [tuple(s + h * r for s, r in zip(a, b)) for a, b in zip(state, k)]
    k1 = rates(state)
    k2 = rates(moved(k1, DT / 2))
    k3 = rates(moved(k2, DT / 2))
    k4 = rates(moved(k3, DT))
    return [tuple(s + DT / 6 * (a + 2 * b + 2 * c + d) for s, a, b, c, d in zip(*z))
            for z in zip(state, k1, k2, k3, k4)]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']
out.append(text(168, 20, "Dense fluid above, light fluid below"))
state = [(i / N, 0.04 * cos(2 * pi * i / N), 0.0) for i in range(N)]
TIMES = [0.0, 1.0, 2.0]
LAM, YC, TOP, BOT = 96, 160, 40, 284
frame = 0
for n in range(round(TIMES[-1] / DT) + 1):
    if frame < len(TIMES) and abs(n * DT - TIMES[frame]) < 1e-9:
        x0 = 10 + frame * (LAM + 14)
        line = [(x - 1, y) for x, y, _ in state[N // 2:]] + [(x, y) for x, y, _ in state[:N // 2 + 1]]
        pts = [(x0 + LAM * (x + .5), YC - LAM * y) for x, y in line[::2]]
        body = [(x0, TOP)] + pts + [(x0 + LAM, TOP)]
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in body)
        out.append(f'<polygon points="{p}" fill="#b9c9d6"/>' + poly(pts, BLUE, 1.6))
        out.append(f'<rect x="{x0}" y="{TOP}" width="{LAM}" height="{BOT - TOP}" stroke="{INK}"/>')
        out.append(text(x0 + LAM / 2, BOT + 18, f"t = {TIMES[frame]:g}"))
        frame += 1
    state = step(state)
out.append(text(168, 322, "time in units of √(λ/Ag)"))
out.append(text(58, 70, "dense") + text(58, 262, "light"))

# --- Growth rate for water above air ---
RW, RA, G, TENSION = 998.0, 1.2, 9.81, 0.0728
XL, YB, XR, YT = 398, 268, 642, 44


def px(cm):
    return XL + cm / 10 * (XR - XL)


def py(s):
    return YB - s / 60 * (YB - YT)


def growth(cm, tension):
    k = 2 * pi / (cm / 100)
    return sqrt(max(0.0, ((RW - RA) * G * k - tension * k ** 3) / (RW + RA)))


out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" stroke="{INK}"/>')
for c in range(0, 11, 2):
    out.append(f'<path d="M{px(c):.1f} {YB}v4" stroke="{INK}"/>' + text(px(c), YB + 18, c))
for s in range(0, 61, 20):
    out.append(f'<path d="M{XL - 4} {py(s):.1f}h4" stroke="{INK}"/>' + text(XL - 7, py(s) + 5, s, anchor="end"))
out.append(poly([(px(c), py(growth(c, 0))) for c in [1.75 + 8.25 * i / 30 for i in range(31)]], BLUE, 2, "7 4"))
cut = 200 * pi * sqrt(TENSION / ((RW - RA) * G))
best = cut * sqrt(3)
out.append(poly([(px(c), py(growth(c, TENSION))) for c in [cut + (10 - cut) * (i / 40) ** 2 for i in range(41)]],
                RED, 2.5))
out.append(f'<path d="M{px(best):.1f} {py(growth(best, TENSION)):.1f}V{YB}" stroke="{RED}" stroke-dasharray="2 4"/>')
out.append(f'<circle cx="{px(best):.1f}" cy="{py(growth(best, TENSION)):.1f}" r="4" fill="{RED}"/>')
out.append(text(px(2.9), py(50), "without surface tension", BLUE, "start"))
out.append(text(px(3.2), py(19), "with surface tension", RED, "start"))
out.append(f'<text transform="translate({px(.95):.0f} {py(12):.0f}) rotate(-90)" fill="{RED}" text-anchor="middle">stable</text>')
out.append(text((XL + XR) / 2, 20, "Water above air: growth rate (1/s)"))
out.append(text((XL + XR) / 2, YB + 40, "wavelength (cm)"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
