"""Dual-phase lock-in amplifier: block diagram, and what multiplication and filtering do.

Bottom left: product of a signal A cos(wt + theta) with 2 cos(wt), for theta = 0 and 90 degrees; the
mean of the product is A cos(theta). Bottom right: simulated output X of a two-pole filter with time
constant 1 s, for a 100 nV signal switched on at t = 5 s, in noise of 10 nV per root hertz (simulated
after the multiplication, where the noise has density 2 S), with the calculated mean and r.m.s. band.
Used by content/experimental-methods/instrumentation/lock-in-amplifier.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/instrumentation/lock-in-principle.py
"""
import random
from math import cos, exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 440
out = []


def line(points, color=INK, width=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def arrow(points, color=INK):
    """Polyline ending in an arrowhead (last segment horizontal or vertical)."""
    line(points, color)
    (x0, y0), (x, y) = points[-2:]
    if y == y0:
        s = 1 if x > x0 else -1
        p = f"l{-9 * s} -4v8z"
    else:
        s = 1 if y > y0 else -1
        p = f"l-4 {-9 * s}h8z"
    out.append(f'<path d="M{x} {y}{p}" fill="{color}"/>')


def box(x, y, w, h, *lines):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" '
               f'stroke-width="1.5"/>')
    for i, s in enumerate(lines):
        text(x + w / 2, y + h / 2 + 5 + 16 * (i - (len(lines) - 1) / 2), s)


def mixer(x, y):
    out.append(f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    out.append(f'<path d="M{x - 6} {y - 6}l12 12m0 -12l-12 12" stroke="{INK}" stroke-width="1.5"/>')


# --- Block diagram ---
YA, YB, XM = 45, 155, 330
text(14, YA - 13, "signal + noise", anchor="start")
arrow([(14, YA), (XM - 13, YA)])
line([(210, YA), (210, YB)])
out.append(f'<circle cx="210" cy="{YA}" r="3" fill="{INK}"/>')
arrow([(210, YB), (XM - 13, YB)])
for y, name in ((YA, "X"), (YB, "Y")):
    mixer(XM, y)
    arrow([(XM + 13, y), (430, y)])
    box(430, y - 20, 90, 40, "low-pass", 'filter τ')
    arrow([(520, y), (570, y)])
    text(590, y + 5, name)
text(14, 87, "reference", BLUE, "start")
arrow([(14, 100), (XM, 100), (XM, YA + 13)], BLUE)
arrow([(XM, 100), (XM, YB - 13)], BLUE)
out.append(f'<circle cx="{XM}" cy="100" r="3" fill="{BLUE}"/>')
text(XM + 10, 82, '2 cos ωt', BLUE, "start")
out.append(f'<rect x="{XM - 20}" y="110" width="40" height="22" fill="#fbf8f2" stroke="{BLUE}"/>')
text(XM, 126, "90°", BLUE)
text(XM + 28, 126, '−2 sin ωt', BLUE, "start")

# --- Products ---
X0, X1, Y0 = 50, 300, 320


def px(c):
    return X0 + c / 2 * (X1 - X0)


def py(v):
    return Y0 - 38 * v


line([(X0, py(2.2)), (X0, py(-1.4))], width=1)
line([(X0, Y0), (X1, Y0)], width=1)
for v in (-1, 0, 1, 2):
    line([(X0 - 4, py(v)), (X0, py(v))], width=1)
    text(X0 - 8, py(v) + 4, str(v).replace("-", "−"), anchor="end")
for theta, color, dash in ((0, INK, ""), (pi / 2, RED, "6 3")):
    line([(px(c / 50), py(2 * cos(2 * pi * c / 50) * cos(2 * pi * c / 50 + theta)))
          for c in range(101)], color, 1.8, dash)
line([(X0, py(1)), (X1, py(1))], INK, 1, "2 3")
text(X1 + 4, py(1) + 4, "mean", anchor="start")
text(X1 + 4, py(0) + 4, "mean", RED, "start")
text(175, 218, 'signal × reference, in units of A')
text(175, 398, 'solid: in phase (θ = 0)')
text(175, 416, 'dashed: θ = 90°', RED)

# --- Filtered output ---
A, S, TAU, DT, T_ON, T_END = 100.0, 100.0, 1.0, 0.02, 5.0, 40.0
U0, U1 = 410, 645


def qx(t):
    return U0 + t / T_END * (U1 - U0)


def qy(v):
    return 370 - (v + 20) / 160 * 142


random.seed(4)
y1 = y2 = 0.0
k = 1 - exp(-DT / TAU)
trace = []
for i in range(-1000, int(T_END / DT) + 1):
    t = i * DT
    v = (A if t > T_ON else 0.0) + random.gauss(0, sqrt(2 * S / (2 * DT)))
    y1 += k * (v - y1)
    y2 += k * (y1 - y2)
    if i >= 0 and i % 10 == 0:
        trace.append((qx(t), qy(y2)))
sigma = sqrt(2 * S / (8 * TAU))
out.append(f'<rect x="{qx(T_ON + 6.6):.1f}" y="{qy(A + sigma):.1f}" width="{U1 - qx(T_ON + 6.6):.1f}" '
           f'height="{qy(A - sigma) - qy(A + sigma):.1f}" fill="{GREEN}" fill-opacity="0.3"/>')
line([(U0, 228), (U0, 370), (U1, 370)], width=1)
for v in (0, 50, 100):
    line([(U0 - 4, qy(v)), (U0, qy(v))], width=1)
    text(U0 - 8, qy(v) + 4, v, anchor="end")
for t in (0, 10, 20, 30, 40):
    line([(qx(t), 370), (qx(t), 374)], width=1)
    text(qx(t), 388, t)
line(trace, INK, 1.6)
text(528, 218, 'output X (nV)')
text(528, 416, "time (s)")
text(qx(20), qy(60), "signal on at 5 s", anchor="start", extra=' font-size="13"')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" stroke-linejoin="round">\n')
Path(__file__).with_suffix(".svg").write_text(svg + "\n".join(out) + "\n</svg>\n", encoding="utf-8")
