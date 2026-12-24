"""Discharge of a capacitor through a coil and a resistor.

Left: charge against time for L = 10 mH, C = 1 uF and three resistances: 20 ohm (underdamped),
200 ohm (critical) and 600 ohm (overdamped), with the envelope of the first.
Top right: the circuit. Bottom right: how the initial energy is shared between the capacitor,
the coil and the heat produced, for R = 20 ohm.
Used by content/electromagnetism/circuits/rlc-circuits.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/rlc-discharge-and-energy.py
"""
from cmath import sqrt
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 366
L, C = 10e-3, 1e-6
W0 = 1 / (L * C) ** 0.5
TMAX = 1.3e-3


def solve(r, t):
    """Q/Q0 and I/(Q0 w0) at time t for resistance r, starting from Q = Q0, I = 0."""
    b = r / (2 * L)
    if abs(b - W0) < 1e-6 * W0:
        return (1 + W0 * t) * exp(-W0 * t), -W0 * t * exp(-W0 * t)
    root = sqrt(b * b - W0 * W0)
    p, m = -b + root, -b - root
    ep, em = 2.718281828459045 ** (p * t), 2.718281828459045 ** (m * t)
    return ((m * ep - p * em) / (m - p)).real, (p * m * (ep - em) / (m - p)).real / W0


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: charge against time ---
X0, X1, YT, YB = 58, 356, 16, 306


def px(t):
    return X0 + t / TMAX * (X1 - X0)


def py(q):
    return YB - (q + 0.8) / 1.85 * (YB - YT)


def line(f, color, dash="", width=2.4, n=100, x=px, y=py):
    pts = " ".join(f"{x(i * TMAX / n):.1f},{y(f(i * TMAX / n)):.1f}" for i in range(n + 1))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{style}/>')


TICKS = [0, 0.25e-3, 0.5e-3, 0.75e-3, 1.0e-3, 1.25e-3]
out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(t):.1f} {YB}v4" for t in TICKS)
           + "".join(f"M{X0} {py(q):.1f}h-4" for q in (-0.5, 0, 0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0):.1f}H{X1}" stroke="{INK}" stroke-width="0.8"/>')
line(lambda t: exp(-20 / (2 * L) * t) / (1 - (20 / (2 * L) / W0) ** 2) ** 0.5, INK, "2 4", 1.2, 40)
line(lambda t: solve(600, t)[0], GREEN, "9 4")
line(lambda t: solve(200, t)[0], BLUE, "3 3")
line(lambda t: solve(20, t)[0], RED)
out.append(text(px(0.56e-3), py(0.76), "600 Ω, overdamped", GREEN, "start"))
out.append(text(px(0.215e-3), py(0.43), "200 Ω", BLUE, "start"))
out.append(text(px(0.40e-3), py(-0.72), "20 Ω, underdamped", RED, "start"))
for t in TICKS:
    out.append(text(px(t), YB + 18, f"{t * 1e3:g}"))
for q, s in ((-0.5, "−0.5"), (0, "0"), (0.5, "0.5"), (1, "1")):
    out.append(text(X0 - 8, py(q) + 4.5, s, anchor="end"))
out.append(text((X0 + X1) / 2, YB + 42, "time (ms)"))
out.append(f'<text transform="translate(14 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'charge, Q / Q₀</text>')

# --- Top right: circuit ---
xl, xr, t0, b0 = 470, 606, 26, 112
mid = (t0 + b0) / 2
coil = "".join("a7 7 0 0 1 0 14" for _ in range(4))
out.append(f'<path d="M{xl} {mid - 5}V{t0}H510M562 {t0}H{xr}V{mid - 28}M{xr} {mid + 28}V{b0}H{xl}V{mid + 5}'
           f'M510 {t0 - 8}h52v16h-52z" fill="none" stroke="{INK}" stroke-width="1.6"/>')
out.append(f'<path d="M{xl - 16} {mid - 5}h32M{xl - 16} {mid + 5}h32" stroke="{RED}" stroke-width="2.6"/>')
out.append(f'<path d="M{xr} {mid - 28}{coil}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
out.append(text(xl + 24, mid + 5, "C", RED, "start"))
out.append(text(xl - 22, mid - 6, "+Q", RED, "end"))
out.append(text(xl - 22, mid + 16, "−Q", RED, "end"))
out.append(text(xr + 14, mid + 5, "L", BLUE, "start"))
out.append(text(536, t0 + 25, "R"))
# Arrow of the current that charges the upper plate: it runs towards the capacitor.
out.append(f'<path d="M552 {b0}h-26m7 -4l-7 4l7 4" transform="matrix(-1 0 0 1 1078 0)" fill="none" stroke="{INK}" stroke-width="1.8"/>')
out.append(text(539, b0 - 10, "I"))

# --- Bottom right: energy shares, stacked ---
X2, X3, Y2, Y3 = 420, 646, 306, 156


def ex(t):
    return X2 + t / TMAX * (X3 - X2)


def ey(w):
    return Y2 - w * (Y2 - Y3)


n = 78
ts = [i * TMAX / n for i in range(n + 1)]
cap = [solve(20, t)[0] ** 2 for t in ts]
tot = [c + solve(20, t)[1] ** 2 for c, t in zip(cap, ts)]


def band(lo, hi, color, opacity):
    pts = [f"{ex(t):.1f},{ey(v):.1f}" for t, v in zip(ts, hi)]
    pts += [f"{ex(t):.1f},{ey(v):.1f}" for t, v in zip(ts[::-1], lo[::-1])]
    out.append(f'<polygon points="{" ".join(pts)}" fill="{color}" fill-opacity="{opacity}" '
               f'stroke="{color}" stroke-width="1"/>')


band([0] * (n + 1), cap, RED, 0.75)
band(cap, tot, BLUE, 0.35)
out.append(f'<path d="M{X2} {Y3}V{Y2}H{X3}M{X2} {Y3}h-4M{X2} {ey(0.5):.1f}h-4M{X2} {Y2}h-4'
           + "".join(f"M{ex(t):.1f} {Y2}v4" for t in (0, 0.5e-3, 1e-3)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X2} {Y3}H{X3}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(text(ex(0.75e-3), ey(0.72), "heat in R"))
out.append(text(ex(0.165e-3), ey(0.36), "coil", BLUE))
out.append(text(ex(0.318e-3), ey(0.12), "cap.", "#fff"))
for w in (0, 0.5, 1):
    out.append(text(X2 - 8, ey(w) + 4.5, f"{w:g}", anchor="end"))
for t in (0, 0.5e-3, 1e-3):
    out.append(text(ex(t), Y2 + 18, f"{t * 1e3:g}"))
out.append(text((X2 + X3) / 2, Y2 + 42, "time (ms)"))
out.append(f'<text transform="translate(386 {(Y2 + Y3) / 2}) rotate(-90)" text-anchor="middle">energy share</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
