"""Left: a pendulum of length l and mass m hanging from a block of mass M that slides on a rail,
with its two generalized coordinates x and theta. Right: theta(t) for l = 1 m, M = 1 kg,
m = 0.5 kg, released at rest at 20 degrees, from the full equations (4th-order Runge-Kutta), and
the same pendulum with the block clamped.
Used by content/mechanics/lagrangian-mechanics/lagranges-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/pendulum-on-sliding-block.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
            f'font-size="{size}">{s}</text>')


def line(points, color=INK, width=1.5, dash=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, width=2, dash=""):
    """Straight arrow with a filled head at (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    head = (f"{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} "
            f"{bx + 4 * uy:.1f},{by - 4 * ux:.1f}")
    return line([(x1, y1), (bx, by)], color, width, dash) + f'<polygon points="{head}" fill="{color}"/>'


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


def write(parts, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


G, L, MB, M, START = 9.81, 1.0, 1.0, 0.5, 20.0


def accel(th, w, free):
    """Angular acceleration, after eliminating the block's acceleration."""
    if not free:
        return -G / L * sin(th)
    return -sin(th) * ((MB + M) * G + M * L * w * w * cos(th)) / (L * (MB + M * sin(th) ** 2))


def solve(free, t_end=4.0, dt=0.002):
    th, w, data, prev, crossings = radians(START), 0.0, [], None, []
    for i in range(int(t_end / dt) + 1):
        if i % 25 == 0:
            data.append((i * dt, th * 180 / pi))
        if prev is not None and prev > 0 >= th:
            crossings.append(i * dt)
        prev = th
        k1 = (w, accel(th, w, free))
        k2 = (w + dt / 2 * k1[1], accel(th + dt / 2 * k1[0], w + dt / 2 * k1[1], free))
        k3 = (w + dt / 2 * k2[1], accel(th + dt / 2 * k2[0], w + dt / 2 * k2[1], free))
        k4 = (w + dt * k3[1], accel(th + dt * k3[0], w + dt * k3[1], free))
        th += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        w += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    return data, crossings


out = []
# --- Left: the system ---
ox, oy, ln, th = 130, 85, 130, radians(32)
bx, by = ox + ln * sin(th), oy + ln * cos(th)
out.append(line([(20, 101), (262, 101)], INK, 2))
out.append(f'<rect x="{ox - 32}" y="{oy - 16}" width="64" height="32" fill="#e4ded6" stroke="{INK}"/>')
out.append(line([(ox, oy), (ox, oy + 125)], INK, 1, "3 3"))
out.append(line([(ox, oy), (bx, by)], BLUE, 2.5) + dot(ox, oy, 3) + dot(bx, by, 9, RED))
out.append(line([(ox + 60 * sin(th * i / 8), oy + 60 * cos(th * i / 8)) for i in range(9)], INK, 1))
out.append(text(ox + 14, oy + 76, it("θ")))
out.append(text(ox - 24, oy + 5, it("M"), size=13))
out.append(text(bx + 15, by + 5, it("m"), size=13))
out.append(text((ox + bx) / 2 + 14, (oy + by) / 2 + 6, it("ℓ"), size=14, color=BLUE))
out.append(line([(30, 40), (30, 101)], INK, 1) + arrow(30, 52, ox, 52, INK, 1.5))
out.append(line([(ox, 46), (ox, oy - 16)], INK, 1, "2 3"))
out.append(text(80, 45, it("x"), "middle", size=13))
out.append(text(145, 22, "Two coordinates, two equations", "middle", size=13))

# --- Right: theta(t) ---
X0, X1, YC, S = 345, 635, 140, 4.2      # time axis, zero row, pixels per degree


def tp(t):
    return X0 + t / 4 * (X1 - X0)


out.append(text((X0 + X1) / 2, 22, "Swing after release at 20°", "middle", size=13))
out.append(line([(X0, YC - 95), (X0, YC + 95)], INK, 1) + line([(X0, YC), (X1, YC)], INK, 1))
for d in (-20, -10, 0, 10, 20):
    out.append(line([(X0 - 4, YC - S * d), (X0, YC - S * d)], INK, 1)
               + text(X0 - 8, YC - S * d + 4, f"{d}°".replace("-", "−"), "end"))
for t in (1, 2, 3, 4):
    out.append(line([(tp(t), YC - 3), (tp(t), YC + 3)], INK, 1)
               + text(tp(t), YC + 112, t, "middle"))
out.append(text(X0 + 4, YC + 112, "time (s)"))
for free, color, dash in ((False, INK, "5 4"), (True, RED, "")):
    data, zero = solve(free)
    out.append(line([(tp(t), YC - S * d) for t, d in data], color, 2 if free else 1.5, dash))
    print("free block" if free else "clamped", "period", round(zero[1] - zero[0], 4), "s")
out.append(line([(345, 276), (375, 276)], RED, 2) + text(381, 280, "block free to slide"))
out.append(line([(510, 276), (540, 276)], INK, 1.5, "5 4") + text(546, 280, "block clamped"))
write(out, 660, 290)
