"""Steady incompressible flow through a pipe that narrows to half its diameter.

Top: cross-sections of the fluid that passed the inlet at equal time intervals, found by
integrating dx/dt = v1 A1 / A(x). The slugs between them all have the same volume, so they get
longer where the pipe is narrow. Bottom: the mean speed v(x) / v1 = A1 / A(x), which rises to 4.
Used by content/fluid-dynamics/ideal-fluids/continuity-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/fluid-dynamics/ideal-fluids/converging-pipe-continuity.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 372
X0, X1 = 64, 610            # pixel columns of the inlet and the outlet
LENGTH = 10.0               # pipe length (arbitrary unit; the contraction is between the next two)
NARROW_FROM, NARROW_TO = 3.2, 5.6
YC, R1 = 98, 52             # pixel row of the axis, inlet radius in pixels
YB, YT = 322, 194           # bottom and top of the speed plot
DT = 0.8                    # time between marked cross-sections, at inlet speed 1


def radius(x):
    """Pipe radius relative to the inlet: 1, then a smooth contraction to 1/2."""
    if x <= NARROW_FROM:
        return 1.0
    if x >= NARROW_TO:
        return 0.5
    s = (x - NARROW_FROM) / (NARROW_TO - NARROW_FROM)
    return 0.75 + 0.25 * cos(pi * s)


def speed(x):
    return 1 / radius(x) ** 2


def px(x):
    return X0 + x / LENGTH * (X1 - X0)


def py(v):
    return YB - v / 4.4 * (YB - YT)


# Cross-sections that crossed the inlet DT apart (midpoint rule, small steps).
sections, x, n = [0.0], 0.0, 800
while True:
    for _ in range(n):
        h = DT / n
        x += h * speed(x + 0.5 * h * speed(x))
    if x > LENGTH:
        break
    sections.append(x)

xs = [i * LENGTH / 100 for i in range(101)]


def slug(a, b):
    """Outline of the fluid between positions a and b."""
    pts = [a] + [u for u in xs if a < u < b] + [b]
    top = [f"{px(u):.1f},{YC - R1 * radius(u):.1f}" for u in pts]
    low = [f"{px(u):.1f},{YC + R1 * radius(u):.1f}" for u in reversed(pts)]
    return " ".join(top + low)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
for i, (a, b) in enumerate(zip(sections, sections[1:])):
    out.append(f'<polygon points="{slug(a, b)}" fill="{BLUE}" fill-opacity="{0.42 if i % 2 else 0.16}" '
               f'stroke="{BLUE}"/>')
for sign in (-1, 1):
    wall = " ".join(f"{px(u):.1f},{YC + sign * R1 * radius(u):.1f}" for u in xs)
    out.append(f'<polyline points="{wall}" fill="none" stroke="{INK}" stroke-width="2.5"/>')


def arrow(x, length):
    return (f'<path d="M{x} {YC}h{length - 8}" stroke="{RED}" stroke-width="3"/>'
            f'<path d="M{x + length} {YC}l-11 -5.5v11z" fill="{RED}"/>')


out.append(arrow(90, 24))
out.append(arrow(px(6.6), 96))
out.append(f'<text x="{(X0 + X1) / 2}" y="24" font-size="15" text-anchor="middle">'
           f'Equal volumes pass in equal times</text>')

# --- Speed plot ---
out.append(f'<path d="M{X0} {YT - 6}V{YB}H{X1}" fill="none" stroke="{INK}"/>')
ticks = "".join(f"M{X0} {py(v):.1f}h-5" for v in range(5))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(4):.1f}H{X1}M{X0} {py(1):.1f}H{X1}" stroke="{INK}" stroke-width="0.8" '
           f'stroke-dasharray="3 4"/>')
curve = " ".join(f"{px(u):.1f},{py(speed(u)):.1f}" for u in xs)
out.append(f'<polyline points="{curve}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
for v in range(5):
    out.append(f'<text x="{X0 - 10}" y="{py(v) + 5:.1f}" text-anchor="end">{v}</text>')
out.append(f'<text x="{px(1.6):.1f}" y="{py(1) - 9:.1f}" text-anchor="middle">wide: speed v₁</text>')
out.append(f'<text x="{px(7.8):.1f}" y="{py(4) + 22:.1f}" text-anchor="middle">half the diameter: 4 v₁</text>')
out.append(f'<text transform="translate(24 {(YB + YT) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'mean speed / v₁</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{YB + 28}" text-anchor="middle">position along the pipe</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
