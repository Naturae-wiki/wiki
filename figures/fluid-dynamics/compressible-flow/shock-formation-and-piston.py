"""How a shock wave forms, and a shock driven by a piston.

Left: a pulse of compression in air, seen by an observer who moves with the speed of sound of the
undisturbed gas: at the start, at the moment when its front becomes vertical, and later. The
later profile computed without friction has three values at one point (dotted); the shock replaces
the fold and keeps the area. Right: layers of gas and pressure along a tube in which a piston
drives a shock at Mach 2 (gamma = 1.4).
Used by content/fluid-dynamics/compressible-flow/shock-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def text(x, y, s, color=INK, anchor="middle", size=13):
    return (f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


def harrow(x0, x1, y, color, width=2, s=9):
    return (f'<path d="M{x0:.1f} {y:.1f}H{x1 - s:.1f}" stroke="{color}" stroke-width="{width}"/>'
            f'<polygon points="{x1:.1f},{y:.1f} {x1 - s:.1f},{y - .4 * s:.1f} {x1 - s:.1f},'
            f'{y + .4 * s:.1f}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" fill="none">']

# --- Left: the part of the pulse at q moves by A f(q), with A = beta V t in units of its half width ---


def f(q):
    return cos(pi * q / 2) ** 2 if abs(q) < 1 else 0.0


def tail(q):
    """Integral of f from q to 1."""
    return (1 - q) / 2 - sin(pi * q) / (2 * pi)


def shock_foot(a):
    """Point q of the profile just behind the shock, by the equal-area rule (gas ahead at rest)."""
    lo, hi = -1 + 1e-6, 0.999
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if a * f(mid) ** 2 / 2 > tail(mid) else (mid, hi)
    return lo


def px(x):
    return 90 + 62 * x


out.append(text(160, 18, "A pulse steepens"))
A3 = 1.9
for a, base, name in ((0, 106, "start"), (2 / pi, 198, "front vertical"), (A3, 290, "shock")):
    qs = [i / 20 - 1 for i in range(41)]
    line = [(px(q + a * f(q)), base - 56 * f(q)) for q in qs]
    out.append(f'<path d="M14 {base}H306" stroke="{INK}" stroke-width=".8"/>')
    if a == A3:
        q0 = shock_foot(a)
        xs = px(q0 + a * f(q0))
        assert xs > px(1)
        fold = [(px(q + a * f(q)), base - 56 * f(q)) for q in (q0 + (1 - q0) * i / 24 for i in range(25))]
        out.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in fold)
                   + f'" stroke="{INK}" stroke-width="1.5" stroke-dasharray="2 3"/>')
        line = [(px(q + a * f(q)), base - 56 * f(q)) for q in ((q0 + 1) * i / 36 - 1 for i in range(37))]
        line += [(xs, base)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in line)
    out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2.2"/>')
    out.append(text(304, base - 40, name, INK, "end"))
out.append(harrow(px(0) + 6, px(0) + 46, 44, BLUE, 1.6, 7))
out.append(text(160, 316, "position, moving at the speed of sound"))

# --- Right: piston and shock at Mach 2 ---
G, M = 1.4, 2.0
R = (G + 1) * M * M / ((G - 1) * M * M + 2)     # density ratio
P = 1 + 2 * G / (G + 1) * (M * M - 1)           # pressure ratio
X0, XE, D = 352, 648, 200                       # tube start; end; distance covered by the shock
XP, XSH = X0 + D * (1 - 1 / R), X0 + D          # piston and shock now
YT, YB = 58, 128
out.append(text(500, 18, "A piston drives a shock"))
out.append(f'<rect x="{XP:.1f}" y="{YT}" width="{XSH - XP:.1f}" height="{YB - YT}" fill="{RED}" '
           f'fill-opacity=".13"/>')
STEP = 12.5
layers = "".join(f"M{XSH - i * STEP / R:.1f} {YT}V{YB}" for i in range(1, 16))
layers += "".join(f"M{XSH + i * STEP:.1f} {YT}V{YB}" for i in range(1, 8))
out.append(f'<path d="{layers}" stroke="{INK}" stroke-width=".9"/>')
out.append(f'<path d="M{X0} {YT}H{XE}M{X0} {YB}H{XE}" stroke="{INK}" stroke-width="2"/>')
out.append(f'<rect x="{XP - 12:.1f}" y="{YT}" width="12" height="{YB - YT}" fill="{INK}"/>')
out.append(f'<path d="M{XSH} {YT - 6}V{YB + 6}" stroke="{RED}" stroke-width="3"/>')
out.append(harrow(XP - 70, XP - 14, 93, INK, 2.4) + text(XP - 46, 82, "V"))
out.append(harrow(XSH, XSH + 60, 46, RED) + text(XSH + 30, 39, "W", RED))
PB, PS = 284, 22                                # pressure plot: baseline and pixels per p1
out.append(f'<path d="M{X0} 168V{PB}H{XE}" stroke="{INK}"/>')
out.append(f'<path d="M{XP:.1f} {PB - P * PS:.1f}H{XSH}V{PB - PS}H{XE}" stroke="{RED}" stroke-width="2.4"/>')
out.append(f'<path d="M{XP:.1f} {YB + 4}V{PB}" stroke="{INK}" stroke-dasharray="3 4"/>')
out.append(text(XP + 38, PB - P * PS - 8, f"{P:.1f} p₁", RED) + text(XSH + 60, PB - PS - 8, "p₁", RED))
out.append(text(X0 + 8, 180, "pressure", INK, "start"))
out.append(text(XP + 36, 232, "shocked", INK) + text(XSH + 48, 210, "still at rest", INK))
out.append(text(500, 316, "position along the tube"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
