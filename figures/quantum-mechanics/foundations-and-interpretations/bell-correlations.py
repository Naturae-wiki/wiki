"""Bell's 1964 inequality: singlet correlation against a local model, and the violation.

Left: E(theta) = -cos(theta) for the singlet and -1 + 2 theta/pi for the local model
A = sign(a.l), B = -sign(b.l), l uniform on the sphere. Right: both sides of the inequality
|E(a,b) - E(a,c)| <= 1 + E(b,c) for coplanar axes with b at theta and c at 2 theta from a.
Used by content/quantum-mechanics/foundations-and-interpretations/bell-theorem.md.
Run: python figures/quantum-mechanics/foundations-and-interpretations/bell-correlations.py
"""
from math import cos, radians
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
Y0, Y1 = 245, 35


def singlet(t):
    return -cos(radians(t))


def local(t):
    return -1 + 2 * t / 180


out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 300" width="660" height="300" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def axes(x0, x1, tmax, tstep, lo, hi, vals, ylab, title):
    X = lambda t: x0 + (x1 - x0) * t / tmax
    Y = lambda v: Y0 - (Y0 - Y1) * (v - lo) / (hi - lo)
    d = f"M{x0} {Y1}V{Y0}H{x1}"
    for t in range(0, tmax + 1, tstep):
        d += f"M{X(t):.1f} {Y0}v4"
        out.append(f'<text x="{X(t):.1f}" y="{Y0 + 17}" text-anchor="middle">{t}°</text>')
    for v in vals:
        d += f"M{x0} {Y(v):.1f}h-4"
        lab = f"{v:g}".replace("-", "−")
        out.append(f'<text x="{x0 - 7}" y="{Y(v) + 4:.1f}" text-anchor="end">{lab}</text>')
    out.append(f'<path d="{d}" fill="none" stroke="{INK}"/>')
    out.append(f'<text x="{(x0 + x1) / 2}" y="{Y0 + 37}" text-anchor="middle">{title}</text>')
    out.append(f'<text x="{x0 - 10}" y="20">{ylab}</text>')
    return X, Y


def curve(X, Y, f, ts, color, dash=""):
    pts = " ".join(f"{X(t):.1f},{Y(f(t)):.1f}" for t in ts)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{extra}/>')


X, Y = axes(45, 305, 180, 45, -1, 1, (-1, -0.5, 0, 0.5, 1),
            'correlation <tspan font-style="italic">E</tspan>', "angle between the two axes")
out.append(f'<path d="M45 {Y(0):.1f}H305" stroke="{INK}" stroke-width="0.6"/>')
curve(X, Y, singlet, range(0, 181, 4), BLUE)
curve(X, Y, local, (0, 180), RED, "7 4")
out.append(f'<path d="M60 50h26" stroke="{BLUE}" stroke-width="2"/><text x="92" y="54">singlet: −cos θ</text>')
out.append(f'<path d="M60 70h26" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>'
           '<text x="92" y="74">a local model</text>')

X, Y = axes(390, 640, 90, 30, 0, 1.2, (0, 0.5, 1),
            "the two sides of Bell's inequality (singlet)", "θ (b at θ, c at 2θ from a)")


def left_side(t):
    return abs(singlet(t) - singlet(2 * t))


def right_side(t):
    return 1 + singlet(t)


ts = range(0, 91, 3)
region = [(t, left_side(t)) for t in ts] + [(t, right_side(t)) for t in reversed(ts)]
out.append('<polygon points="' + " ".join(f"{X(t):.1f},{Y(v):.1f}" for t, v in region)
           + f'" fill="{BLUE}" fill-opacity="0.13"/>')
curve(X, Y, left_side, ts, BLUE)
curve(X, Y, right_side, ts, INK, "3 3")
out.append(f'<path d="M{X(60):.1f} {Y(0.5):.1f}V{Y(1):.1f}" stroke="{RED}" stroke-width="1.5"/>')
for v in (0.5, 1):
    out.append(f'<circle cx="{X(60):.1f}" cy="{Y(v):.1f}" r="4" fill="{RED}"/>')
out.append(f'<text x="402" y="52">solid: |<tspan font-style="italic">E</tspan>(a,b) − '
           '<tspan font-style="italic">E</tspan>(a,c)|</text>')
out.append(f'<text x="{X(47):.1f}" y="{Y(0.1):.1f}">dotted: 1 + <tspan font-style="italic">E</tspan>(b,c)</text>')
out.append(f'<text x="{X(62):.1f}" y="{Y(0.9):.1f}">violated</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
