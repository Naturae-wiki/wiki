"""Slow-roll inflation in the quadratic potential V = m^2 phi^2 / 2 (natural units).

phi is in units of the reduced Planck mass M and time in units of 1/m, so m drops out.
(a) The potential, with the position of the field marked every ten e-folds before the end of
inflation. (b) The field against time, from the full equations (fourth-order Runge-Kutta) and in
the slow-roll approximation, where it falls at constant speed.
Used by content/cosmology/inflation/slow-roll-inflation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/inflation/slow-roll-quadratic-potential.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 340
Y0, Y1 = 278, 44
N0 = 60
START = sqrt(4 * N0 + 2)    # slow-roll start for 60 e-folds
END = sqrt(2)               # slow-roll end, epsilon_V = 1


def rhs(s):
    f, v, _ = s
    hub = sqrt((v * v / 2 + f * f / 2) / 3)
    return v, -3 * hub * v - f, hub


def step(s, h):
    k1 = rhs(s)
    k2 = rhs([a + h / 2 * b for a, b in zip(s, k1)])
    k3 = rhs([a + h / 2 * b for a, b in zip(s, k2)])
    k4 = rhs([a + h * b for a, b in zip(s, k3)])
    return [a + h / 6 * (p + 2 * q + 2 * r + w) for a, p, q, r, w in zip(s, k1, k2, k3, k4)]


DT, state = 0.01, [START, -sqrt(2 / 3), 0.0]
path, stop = [(0.0, *state)], None
for i in range(1, 4001):
    state = step(state, DT)
    path.append((i * DT, *state))
    if stop is None and state[1] ** 2 >= state[0] ** 2 / 2:     # epsilon = 1
        stop = path[-1]
print("inflation ends at t = %.2f / m, phi = %.3f M, after %.2f e-folds" % (stop[0], stop[1], stop[3]))


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def line(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.4"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       text(8, 20, "(a) Rolling down the potential", "start"),
       text(376, 20, "(b) The field against time", "start")]

# --- (a) ---
L, R, XA, XB, VM = 52, 330, -4, 17, 145
def px(f): return L + (f - XA) / (XB - XA) * (R - L)
def py(v): return Y0 - v / VM * (Y0 - Y1)


out.append(f'<rect x="{px(-END):.1f}" y="{Y1}" width="{px(END) - px(-END):.1f}" height="{Y0 - Y1}" fill="{RED}" fill-opacity="0.12"/>')
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for f in (0, 5, 10, 15):
    out.append(f'<path d="M{px(f):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(f), Y0 + 20, f))
for v in (0, 50, 100):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, v, "end"))
out.append(line([(px(f / 2), py(f * f / 8)) for f in range(-8, 34)], INK))
for left in (60, 50, 40, 30, 20, 10, 0):
    f = next(p[1] for p in path if stop[3] - p[3] <= left)
    out.append(f'<circle cx="{px(f):.1f}" cy="{py(f * f / 2):.1f}" r="4.5" fill="{BLUE}"/>'
               + text(px(f) - 9, py(f * f / 2) - 4, left, "end", BLUE))
out.append(text(px(4.6), py(128), "e-folds left", "middle", BLUE))
out.append(text((L + R) / 2, Y0 + 44, "field / Planck mass"))
out.append(text(0, 0, "potential", extra=f' transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)"'))

# --- (b) ---
L, R, TM, VA, VB = 412, 664, 32, -2, 17
def px(t): return L + t / TM * (R - L)
def py(f): return Y0 - (f - VA) / (VB - VA) * (Y0 - Y1)


out.append(f'<rect x="{L}" y="{Y1}" width="{px(stop[0]) - L:.1f}" height="{Y0 - Y1}" fill="{BLUE}" fill-opacity="0.10"/>')
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{L} {py(0):.1f}H{R}" stroke="{INK}" stroke-dasharray="1 4"/>')
for t in (0, 10, 20, 30):
    out.append(f'<path d="M{px(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(t), Y0 + 20, t))
for f in (0, 5, 10, 15):
    out.append(f'<path d="M{L} {py(f):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(f) + 4, f, "end"))
out.append(line([(px(p[0]), py(p[1])) for p in path[::20] if p[0] <= TM], BLUE))
t_sr = (START - END) / sqrt(2 / 3)
out.append(line([(px(0), py(START)), (px(t_sr), py(END))], RED, "3 5"))
out.append(text(px(9.5), py(15.6), "inflation", "middle", BLUE))
out.append(text(px(25.2), py(5.2), "oscillations,"))
out.append(text(px(25.2), py(5.2) + 16, "reheating"))
out.append(text((L + R) / 2, Y0 + 44, "time × m"))
out.append(text(0, 0, "field / Planck mass", extra=f' transform="translate({L - 32} {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
