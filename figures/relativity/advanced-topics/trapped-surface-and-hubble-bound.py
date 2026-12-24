"""Left: wavefronts of a flash sent from a sphere outside and from one inside the Schwarzschild horizon,
a short time later (time ct* = v - r, integrated numerically). Right: scale factor against time before
now for flat models with the same expansion rate, compared with the straight line that gives 1/H.
Used by content/relativity/advanced-topics/singularity-theorems.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/relativity/advanced-topics/trapped-surface-and-hubble-bound.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330


def outgoing(r, dt, n=2000):
    """Radius of the outer wavefront after dt, in units of the Schwarzschild radius."""
    for _ in range(n):
        r += dt / n * (r - 1) / (r + 1)      # dr/d(ct*) = (1 - 1/r)/(1 + 1/r)
    return r


def model(matter, radiation, lam):
    """Points (H t, a) going back from today, a = 1; stops at a = 0."""
    a, t, pts = 1.0, 0.0, [(0.0, 1.0)]
    while a > 0:
        mid = max(a - 0.0025, 0.0005)
        t -= 0.005 / sqrt(matter / mid + radiation / mid ** 2 + lam * mid ** 2)
        a -= 0.005
        pts.append((t, max(a, 0.0)))
    return pts[::8] + [pts[-1]]


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: two spheres, each at its own scale ---
for cx, r0, dt, k, title, label in ((82, 2.0, 0.9, 27, "outside", "r = 2 rₛ"),
                                    (232, 0.75, 0.3, 80, "inside: trapped", "r = 0.75 rₛ")):
    cy = 140
    ro, ri = outgoing(r0, dt), r0 - dt
    out.append(f'<g fill="none"><circle cx="{cx}" cy="{cy}" r="{r0 * k:.1f}" stroke="{INK}" stroke-width="2.5"/>'
               f'<circle cx="{cx}" cy="{cy}" r="{ro * k:.1f}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>'
               f'<circle cx="{cx}" cy="{cy}" r="{ri * k:.1f}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="2 3"/></g>')
    out.append(f'<g text-anchor="middle"><text x="{cx}" y="40">{title}</text>'
               f'<text x="{cx}" y="{cy + 92}">{label}</text></g>')
out.append(f'<path d="M20 266h30" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>'
           f'<text x="58" y="270">flash sent outwards</text>')
out.append(f'<path d="M20 290h30" stroke="{BLUE}" stroke-width="2" stroke-dasharray="2 3"/>'
           f'<text x="58" y="294">flash sent inwards</text>')

# --- Right: scale factor ---
X0, X1, Y0, Y1 = 385, 635, 262, 50


def px(t):
    return X1 + t / 1.1 * (X1 - X0)


def py(a):
    return Y0 - a * (Y0 - Y1)


out.append(f'<path d="M{px(-1):.1f} {Y0}L{X1} {py(1)}" stroke="{INK}" stroke-width="1.2"/>')
for args, color, dash in (((1, 0, 0), BLUE, ""), ((0, 1, 0), RED, "7 4"), ((0.3, 0, 0.7), GREEN, "2 4")):
    pts = " ".join(f"{px(t):.1f},{py(a):.1f}" for t, a in model(*args))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
out.append(f'<path d="M{X0} {Y0}H{X1}V{Y1 - 8}'
           + "".join(f"M{px(t):.1f} {Y0}v5" for t in (-1, -2 / 3, -0.5, 0)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<g text-anchor="middle"><text x="{px(-1):.0f}" y="{Y0 + 20}">1/H</text>'
           f'<text x="{px(-2 / 3) - 4:.0f}" y="{Y0 + 20}">2/3H</text>'
           f'<text x="{px(-0.5) + 6:.0f}" y="{Y0 + 20}">1/2H</text>'
           f'<text x="{X1 - 4}" y="{Y0 + 20}">now</text>'
           f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 44}">time before now</text></g>')
LX = 372
for y, color, dash, text, w in ((50, INK, "", "constant speed", 1.2), (70, BLUE, "", "dust", 2.4),
                                (90, RED, "7 4", "radiation", 2.4), (110, GREEN, "2 4", "30% dust, 70% Λ", 2.4)):
    out.append(f'<path d="M{LX} {y - 4}h28" stroke="{color}" stroke-width="{w}"'
               + (f' stroke-dasharray="{dash}"' if dash else "") + f'/><text x="{LX + 35}" y="{y}">{text}</text>')
out.append(f'<text x="{X1}" y="24" text-anchor="end">size of the universe (now = 1)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
