"""Penrose diagrams of flat spacetime, of the extended Schwarzschild solution and of a collapsing star.
Radii in units of r_s.

Top left: flat spacetime, tan(U) = ct - r, tan(V) = ct + r; lines of constant r and of constant t.
Top right: Schwarzschild, tan(U) and tan(V) equal to the Kruskal coordinates; hyperbolas r = 1.3, 2, 4
outside and r = 0.6 inside; a body released from rest at r = 2 r_s and ct = -4 r_s (integrated
numerically) and the last light ray from r = 2 r_s that still reaches it.
Bottom: collapse of a star; the surface of the star is only sketched.
Used by content/relativity/solutions/penrose-diagrams.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/solutions/penrose-diagrams-flat-and-schwarzschild.py
"""
from math import atan, cos, exp, log, pi, sin, sqrt, tan
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 600
MID = ' text-anchor="middle"'


def text(x, y, s, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}"{extra}>{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def path(pts, color=INK, width=1.0, dash="", fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}" fill="{fill}" '
            f'stroke="{color}" stroke-width="{width}"{d}/>')


def zigzag(x0, x1, y, n):
    return [(x0 + (x1 - x0) * i / n, y + (0 if i in (0, n) else 3 * (-1) ** i)) for i in range(n + 1)]


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- flat spacetime: X = V - U from 0 to pi, T = U + V from -pi to pi ---
F = 38


def flat(u, v):
    return 50 + F * (v - u), 165 - F * (u + v)


for r in (0.5, 1.2, 3):
    ts = [tan(-1.55 + 3.1 * i / 40) for i in range(41)]
    o.append(path([flat(atan(t - r), atan(t + r)) for t in ts]))
for t in (-2, -0.7, 0, 0.7, 2):
    o.append(path([flat(atan(t - r), atan(t + r)) for r in (tan(1.5707 * i / 16) for i in range(17))], BLUE, 1, "5 3"))
o.append(path([flat(-pi / 2, -pi / 2), flat(-pi / 2, pi / 2), flat(pi / 2, pi / 2), flat(-pi / 2, -pi / 2)], INK, 2))
tx, ty = flat(pi / 2, pi / 2)
bx, by = flat(-pi / 2, -pi / 2)
sx, sy = flat(-pi / 2, pi / 2)
o.append(text(tx, ty - 7, "i⁺", MID) + text(bx, by + 17, "i⁻", MID) + text(sx + 5, sy + 5, "i⁰"))
o.append(text(sx - 48, ty + 52, "𝓘⁺".replace("𝓘", it("I"))) + text(sx - 48, by - 42, "𝓘⁻".replace("𝓘", it("I"))))
o.append(f'<text transform="translate({tx - 9:.0f} 165) rotate(-90)"{MID}>r = 0</text>')
o.append(text(112, 18, "flat spacetime", MID))

# --- Schwarzschild ---
S = 62


def krus(u, v):
    """Kruskal coordinates -> pixel."""
    return 455 + S * (atan(v) - atan(u)), 165 - S * (atan(v) + atan(u))


P = pi / 2
corner = lambda u, v: (455 + S * (v - u), 165 - S * (u + v))
for r in (1.3, 2, 4):
    k = exp((r + log(r - 1)) / 2)
    ts = [-14 + 28 * i / 40 for i in range(41)]
    for s in (1, -1):
        o.append(path([krus(-s * k * exp(-s * t / 2), s * k * exp(s * t / 2)) for t in ts]))
k = sqrt((1 - 0.6) * exp(0.6))
for s in (1, -1):
    o.append(path([krus(s * k * exp(-t / 2), s * k * exp(t / 2)) for t in (-9 + 18 * i / 40 for i in range(41))]))
o.append(path([corner(-P / 2 * 2, 0), corner(P, 0)], INK, 1.6, "8 4") + path([corner(0, -P), corner(0, P)], INK, 1.6, "8 4"))
o.append(path([corner(0, P), corner(-P, P), corner(-P, 0)], INK, 2) + path([corner(P, 0), corner(P, -P), corner(0, -P)], INK, 2))
l, r_ = corner(P, 0), corner(0, P)
o.append(path(zigzag(l[0], r_[0], l[1], 36), RED, 2))
l, r_ = corner(0, -P), corner(-P, 0)
o.append(path(zigzag(l[0], r_[0], r_[1], 36), RED, 2))
# fall from rest at r = 2: with r = 2 sin^2 x, dv/dx = -8 sin^3 x / (sin x + cos x); v = c t0 + 2 at x = pi/2
T0 = -4                      # c t at release; any other value gives the same fall
pts, v, x, n = [], 2.0 + T0, pi / 2, 600
for i in range(n + 1):
    if i % 12 == 0:
        rr, kv = 2 * sin(x) ** 2, exp(v / 2)
        pts.append(krus((1 - rr) * exp(rr) / kv, kv))
    h = pi / 2 / n
    xm = x - h / 2
    v += 8 * sin(xm) ** 3 / (sin(xm) + cos(xm)) * h
    x -= h
o.append(path(pts, GREEN, 3))
kv = exp(pi + T0 / 2)        # v = c t0 + 2 pi r_s, reached at r = 0
o.append(path([krus(-exp(2) / kv, kv), krus(1 / kv, kv)], BLUE, 2.4, "2 3"))
for p in (pts[0], krus(-exp(2) / kv, kv)):
    o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4"/>')
for (cx, cy), lab in (((455 + S * 1.55, 170), "I"), ((455, 165 - 40), "II"), ((455, 165 + 46), "III"), ((455 - S * 1.2, 170), "IV")):
    o.append(text(cx, cy, lab, MID + ' font-weight="bold" font-size="15"'))
o.append(text(455, 58, 'r = 0', MID + f' fill="{RED}"') + text(455, 283, 'r = 0', MID + f' fill="{RED}"'))
xr, yt = corner(0, P)
o.append(text(xr, yt - 7, "i⁺", MID) + text(xr, corner(-P, 0)[1] + 18, "i⁻", MID))
x0 = corner(-P, P)[0]
o.append(text(x0 + 4, 170, "i⁰") + text(x0 - 42, 108, f'{it("I")}⁺') + text(x0 - 42, 232, f'{it("I")}⁻'))
o.append(text(455, 18, "Schwarzschild, fully extended", MID))

# --- collapse ---
X0, YS, wd, d = 245, 365, 100, 55     # axis, row of the singularity, its width, i+ to i0
YB = YS + d + (wd + d)                # row of i-
yh = YS + wd                          # the horizon starts here on the axis
i0 = (X0 + wd + d, YS + d)
surf = [(X0 + 38 * (1 - (1 - t) ** 2) * (1 + 0.25 * t) , YB - (YB - YS) * t) for t in (i / 24 for i in range(25))]
o.append(path(surf + [(X0, YS), (X0, YB)], GREEN, 0, "", "#dfe6d3") + path(surf, GREEN, 2.4))
o.append(path([(X0, YB), (X0, YS)], INK, 2) + path([(X0 + wd, YS), i0, (X0, YB)], INK, 2))
o.append(path([(X0, yh), (X0 + wd, YS)], INK, 1.6, "8 4") + path(zigzag(X0, X0 + wd, YS, 20), RED, 2))
o.append(text(X0 + wd + 4, YS - 7, "i⁺", MID) + text(X0, YB + 17, "i⁻", MID) + text(i0[0] + 5, i0[1] + 5, "i⁰"))
o.append(text(X0 + wd + 38, YS + 24, f'{it("I")}⁺') + text(X0 + 92, YB - 72, f'{it("I")}⁻'))
o.append(text(X0 + 60, YS - 9, 'r = 0', MID + f' fill="{RED}"'))
o.append(f'<text transform="translate({X0 - 9} {YS + 150}) rotate(-90)"{MID}>r = 0</text>')
o.append(f'<path d="M{X0 + 16} {YS + 90}L{X0 - 60} {YS + 100}" stroke="{INK}"/>')
o.append(text(X0 + 52, yh - 30, "horizon") + text(X0 - 64, YS + 105, "star", ' text-anchor="end"'))
o.append(text(X0 + 90, 338, "collapse of a star", MID))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(x for x in o if x) + "\n", encoding="utf-8")
