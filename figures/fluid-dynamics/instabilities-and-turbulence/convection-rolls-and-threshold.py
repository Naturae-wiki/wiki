"""Rayleigh-Benard convection: the rolls, and the threshold as a function of the wavenumber.

Left: streamlines (arrows) and isotherms of the first unstable mode of a layer with stress-free
surfaces, width of a roll sqrt(2) h; the amplitude of the temperature disturbance is chosen for
clarity. Right: Rayleigh number at which a disturbance of wavenumber k neither grows nor decays:
(pi^2 + a^2)^3 / a^2 with a = kh for free surfaces, and for rigid plates the solution of the
sixth-order problem by Runge-Kutta shooting.
Used by content/fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import asin, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 310


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, w=2.0, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


def head(x, y, up, color):
    d = -1 if up else 1
    return f'<polygon points="{x:.1f},{y + 5 * d:.1f} {x - 4:.1f},{y - 5 * d:.1f} {x + 4:.1f},{y - 5 * d:.1f}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: two rolls of width sqrt(2) h ---
HH, X0, YB = 104, 14, 196
WW = 2 * sqrt(2) * HH


def sx(phase):
    """Phase kx from -pi to pi -> pixel column; warm fluid rises at 0."""
    return X0 + (phase + pi) / (2 * pi) * WW


out.append(text(X0 + WW / 2, 20, "Two convection rolls"))
for level in (.2, .4, .6, .8):
    pts = []
    for i in range(41):
        p = -pi + 2 * pi * i / 40
        lo, hi = 0.0, 1.0
        for _ in range(30):
            z = (lo + hi) / 2
            if 1 - z + .22 * cos(p) * sin(pi * z) > level:
                lo = z
            else:
                hi = z
        pts.append((sx(p), YB - HH * z))
    out.append(poly(pts, RED, 1.3, "5 3"))
for side in (-1, 1):
    for c in (.15, .5, .85):
        a = asin(c)
        n = 18
        half = [a + (pi - 2 * a) * (1 - cos(pi * i / n)) / 2 for i in range(n + 1)]
        up = [(sx(side * p), YB - HH * (1 - asin(min(1, c / sin(p))) / pi)) for p in half]
        low = [(sx(side * p), YB - HH * asin(min(1, c / sin(p))) / pi) for p in reversed(half)]
        out.append(poly(up + low, BLUE, 1.6))
        if c < .8:
            out.append(head(sx(side * a), YB - HH / 2, True, BLUE))
            out.append(head(sx(side * (pi - a)), YB - HH / 2, False, BLUE))
out.append(f'<path d="M{X0} {YB}h{WW:.0f}M{X0} {YB - HH}h{WW:.0f}" stroke="{INK}" stroke-width="3"/>')
out.append(text(X0 + WW / 2, YB - HH - 12, "cold", BLUE) + text(X0 + WW / 2, YB + 20, "hot", RED))
out.append(f'<path d="M{X0 + 20} {YB + 46}h26" stroke="{BLUE}" stroke-width="1.6"/>'
           + text(X0 + 54, YB + 51, "path of the fluid", INK, "start"))
out.append(f'<path d="M{X0 + 20} {YB + 70}h26" stroke="{RED}" stroke-width="1.3" stroke-dasharray="5 3"/>'
           + text(X0 + 54, YB + 75, "line of equal temperature", INK, "start"))

# --- Right: marginal curves ---
XL, YBOT, XR, YT = 400, 252, 644, 44


def px(a):
    return XL + a / 8 * (XR - XL)


def py(ra):
    return YBOT - ra / 4000 * (YBOT - YT)


def free(a):
    return (pi ** 2 + a * a) ** 3 / a ** 2


def mismatch(a, ra, n=80):
    """Even mode on 0 < z < 1/2 from the middle: determinant of w, w', theta at the plate."""
    def rhs(y):
        w0, w1, w2, w3, t0, t1 = y
        return (w1, w2, w3, 2 * a * a * w2 - a ** 4 * w0 + ra * a * a * t0, t1, a * a * t0 - w0)
    cols = []
    for start in ((1, 0, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 1, 0)):
        y, h = list(map(float, start)), 0.5 / n
        for _ in range(n):
            k1 = rhs(y)
            k2 = rhs([u + h / 2 * k for u, k in zip(y, k1)])
            k3 = rhs([u + h / 2 * k for u, k in zip(y, k2)])
            k4 = rhs([u + h * k for u, k in zip(y, k3)])
            y = [u + h / 6 * (p + 2 * q + 2 * r + s) for u, p, q, r, s in zip(y, k1, k2, k3, k4)]
        cols.append((y[0], y[1], y[4]))
    (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = cols
    return a1 * (b2 * c3 - b3 * c2) - b1 * (a2 * c3 - a3 * c2) + c1 * (a2 * b3 - a3 * b2)


def rigid(a):
    lo = 1000.0
    sign = mismatch(a, lo) > 0
    while (mismatch(a, lo + 200) > 0) == sign:
        lo += 200
    hi = lo + 200
    for _ in range(25):
        mid = (lo + hi) / 2
        if (mismatch(a, mid) > 0) == sign:
            lo = mid
        else:
            hi = mid
    return lo


out.append(f'<path d="M{XL} {YT}V{YBOT}H{XR}" stroke="{INK}"/>')
for a in range(0, 9, 2):
    out.append(f'<path d="M{px(a):.1f} {YBOT}v4" stroke="{INK}"/>' + text(px(a), YBOT + 18, a))
for r in range(0, 4001, 1000):
    out.append(f'<path d="M{XL - 4} {py(r):.1f}h4" stroke="{INK}"/>' + text(XL - 7, py(r) + 5, r, anchor="end"))
out.append(poly([(px(a), py(free(a))) for a in [.54 + i * .1 for i in range(63)] if free(a) < 4000], BLUE, 2, "7 4"))
curve = [(a, rigid(a)) for a in [1.42 + i * .16 for i in range(33)]]
out.append(poly([(px(a), py(r)) for a, r in curve if r < 4000], RED, 2.5))
for a, r, color in ((pi / sqrt(2), 27 * pi ** 4 / 4, BLUE), (3.117, rigid(3.117), RED)):
    out.append(f'<circle cx="{px(a):.1f}" cy="{py(r):.1f}" r="4" fill="{color}"/>')
out.append(text(px(2.5), py(330), "658", BLUE) + text(px(3.3), py(1380), "1708", RED))
out.append(text(px(3.4), py(2150), "rigid", RED) + text(px(5.25), py(950), "free", BLUE, "start"))
out.append(text(px(3.4), py(3300), "convection"))
out.append(text((XL + XR) / 2, 20, "Rayleigh number at threshold"))
out.append(text((XL + XR) / 2, YBOT + 40, "wavenumber × h"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
