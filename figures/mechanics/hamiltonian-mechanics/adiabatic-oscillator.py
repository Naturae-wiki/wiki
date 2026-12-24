"""An oscillator (mass 1) whose frequency is raised from 1 to 2, slowly or suddenly.

Left: the orbits before and after the slow change; the ellipses enclose the same area. Right: energy
and action J = E/omega against time, by Runge-Kutta integration of q' = p, p' = -omega(t)^2 q with
omega = 1.5 + 0.5 tanh((t - 40)/12), and the action when the change happens at once at t = 40.
Used by content/mechanics/hamiltonian-mechanics/adiabatic-invariants.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, exp, hypot, pi, sin, sqrt, tanh
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 330
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def line(points, color=INK, width=1.5, dash="", fill="none", close=False, opacity=1):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points) + ("Z" if close else "")
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (
        f' fill-opacity="{opacity}"' if opacity != 1 else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def arrow(x0, y0, x1, y1, color=INK, width=1.5, dash=""):
    """Straight arrow in pixels, head at (x1, y1)."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    line([(x0, y0), (x1 - 7 * ux, y1 - 7 * uy)], color, width, dash)
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}Z" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


T_END, T_MID, WIDTH = 80.0, 40.0, 12.0


def slow(t):
    return 1.5 + 0.5 * tanh((t - T_MID) / WIDTH)


def run(omega, h=0.01):
    """List of (t, q, p, E, E/omega), starting with E = J = 1 on the initial orbit."""
    q, p, t, rows = 0.0, sqrt(2 * omega(0)), 0.0, []
    for i in range(round(T_END / h) + 1):
        t = i * h
        w = omega(t)
        e = (p * p + w * w * q * q) / 2
        rows.append((t, q, p, e, e / w))

        def rate(s, q, p):
            return p, -omega(s) ** 2 * q
        a = rate(t, q, p)
        b = rate(t + h / 2, q + h / 2 * a[0], p + h / 2 * a[1])
        c = rate(t + h / 2, q + h / 2 * b[0], p + h / 2 * b[1])
        d = rate(t + h, q + h * c[0], p + h * c[1])
        q += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        p += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return rows


def sudden(t):
    return 1.0 if t < T_MID else 2.0


gentle = run(slow)
actions = [r[4] for r in gentle]
print("slow: J start, end, min, max", actions[0], actions[-1], min(actions), max(actions))
print("slow: E start, end", gentle[0][3], gentle[-1][3], "omega", slow(0), slow(T_END))
print("max 2 pi omega'/omega^2:", max(2 * pi * 0.5 / WIDTH / cosh2 / slow(t) ** 2 for t in range(81)
      for cosh2 in [((exp((t - 40) / 12) + exp((40 - t) / 12)) / 2) ** 2]))
jump = run(sudden)
q40, p40 = sqrt(2) * sin(T_MID), sqrt(2) * cos(T_MID)
j_new = (p40 ** 2 + 4 * q40 ** 2) / 2 / 2
print("sudden: J", jump[0][4], "->", jump[-1][4], "exact", j_new)

# --- Left: the two ellipses ---
CX, CY, U = 145, 165, 56
for w, color, dash in ((1, BLUE, ""), (2, RED, "7 4")):
    a, b = U * sqrt(2 / w), U * sqrt(2 * w)
    line([(CX + a * cos(pi * i / 36), CY + b * sin(pi * i / 36)) for i in range(72)], color, 2.2, dash,
         color, True, 0.13)
arrow(CX - 110, CY, CX + 115, CY, width=1)
arrow(CX, 295, CX, 34, width=1)
text(CX, 16, "orbits of equal area", anchor="middle", extra=' font-weight="bold"')
text(CX + 114, CY + 16, it("q"), anchor="end")
text(CX - 7, 40, it("p"), anchor="end")
text(CX + 62, CY + 68, "before,", BLUE)
text(CX + 62, CY + 84, "\u03c9 = 1", BLUE)
text(CX + 40, CY - 100, "after, \u03c9 = 2", RED)

# --- Right: history ---
X0, Y0, UX, UY = 340, 280, 3.05, 108


def pr(t, y):
    return X0 + UX * t, Y0 - UY * y


text(X0 + 122, 16, "energy and action in time", anchor="middle", extra=' font-weight="bold"')
arrow(X0, Y0, X0 + UX * T_END + 12, Y0, width=1)
arrow(X0, Y0, X0, 34, width=1)
for t in (0, 20, 40, 60, 80):
    line([(X0 + UX * t, Y0), (X0 + UX * t, Y0 + 4)], INK, 1)
    text(X0 + UX * t, Y0 + 17, str(t), anchor="middle")
for v in (0, 1, 2):
    line([(X0 - 4, Y0 - UY * v), (X0, Y0 - UY * v)], INK, 1)
    text(X0 - 8, Y0 - UY * v + 4, str(v), anchor="end")
text(X0 + 122, Y0 + 36, f'time {it("t")}', anchor="middle")
line([pr(r[0], r[3]) for r in gentle[::100]], RED, 2, "7 4")
line([pr(r[0], r[4]) for r in gentle[::50]], BLUE, 2.4)
line([pr(0, 1), pr(T_MID, 1), pr(T_MID, j_new), pr(T_END, j_new)], OCHRE, 1.8, "2 3")
text(*pr(44, 2.06), f'{it("E")}, slow', RED, "end")
text(X0 + UX * T_END + 4, Y0 - UY * 1 - 8, f'{it("J")}, slow', BLUE, "end")
text(X0 + UX * T_END + 4, Y0 - UY * j_new - 8, f'{it("J")}, sudden', OCHRE, "end")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
