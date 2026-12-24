"""Left: height against time for a ball of 0.2 kg thrown up and caught at the same height 1 s later:
the true motion y = g t (T - t) / 2 and varied paths y + eps sin(pi t / T).
Right: action of the varied path minus action of the true motion, for the ball and for the same
mass on a spring of 3.2 N/m (half period 0.785 s) over the same 1 s. The first is a minimum, the
second is not. The actions are integrated numerically.
Used by content/mechanics/lagrangian-mechanics/principle-of-least-action.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/lagrangian-mechanics/action-of-trial-paths.py
"""
from math import cos, pi, sin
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


def dot(x, y, r=4, color=INK, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or color}" stroke="{color}"/>'


def write(parts, w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *parts, "</svg>"]) + "\n",
                                                  encoding="utf-8")


G, M, T, K = 9.81, 0.2, 1.0, 3.2


def action(eps, spring=False, n=400):
    """Midpoint-rule action of the varied path; the spring's true path is taken as x = 0."""
    s, dt = 0.0, T / n
    for i in range(n):
        t = (i + 0.5) * dt
        y, v = eps * sin(pi * t / T), eps * pi / T * cos(pi * t / T)
        if spring:
            s += (M * v * v / 2 - K * y * y / 2) * dt
        else:
            y, v = y + G * t * (T - t) / 2, v + G * (T / 2 - t)
            s += (M * v * v / 2 - M * G * y) * dt
    return s


X0, X1, Y0, S = 60, 300, 235, 108       # left plot; S pixels per metre
MARKS = [(-0.6, BLUE, "7 4"), (0.0, INK, ""), (0.4, GREEN, "2 4")]


def shape(eps, x, y, color):
    if eps < 0:
        return f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="{color}"/>'
    if eps == 0:
        return dot(x, y, 5, color)
    return (f'<polygon points="{x:.1f},{y - 6:.1f} {x - 5.5:.1f},{y + 4:.1f} {x + 5.5:.1f},{y + 4:.1f}" '
            f'fill="{color}"/>')


out = [text((X0 + X1) / 2, 22, "Trial paths of a thrown ball", "middle", size=13)]
out.append(line([(X0, 40), (X0, Y0), (X1, Y0)], INK, 1))
for t in (0, 0.5, 1):
    out.append(text(X0 + t * (X1 - X0), Y0 + 18, f"{t:g}", "middle"))
for h in (0, 0.5, 1, 1.5):
    out.append(line([(X0 - 4, Y0 - S * h), (X0, Y0 - S * h)], INK, 1)
               + text(X0 - 8, Y0 - S * h + 4, f"{h:g}", "end"))
out.append(text((X0 + X1) / 2, Y0 + 36, "time (s)", "middle"))
out.append(f'<text transform="translate(18 140) rotate(-90)" text-anchor="middle" font-size="12" '
           f'fill="{INK}">height (m)</text>')
for eps, color, dash in MARKS:
    pts = [(i / 30, G * i / 30 * (1 - i / 30) / 2 + eps * sin(pi * i / 30)) for i in range(31)]
    out.append(line([(X0 + t * (X1 - X0), Y0 - S * y) for t, y in pts], color, 2.5 if eps == 0 else 1.8, dash))
    top = pts[15][1]
    out.append(shape(eps, X0 + (X1 - X0) / 2, Y0 - S * top, color))
    out.append(text(X0 + (X1 - X0) / 2, Y0 - S * top + 26, f"{action(eps):.3f} J s".replace("-", "−"),
                    "middle", color))
    print("eps", eps, "S", round(action(eps), 4))

XC, SX, YC, SY = 510, 150, 140, 420     # right plot: pixels per metre and per J s
out.append(text(XC, 22, "Change of the action", "middle", size=13))
out.append(line([(XC - 125, YC), (XC + 125, YC)], INK, 1) + line([(XC, 45), (XC, 235)], INK, 1))
for e in (-0.6, -0.3, 0.3, 0.6):
    out.append(line([(XC + SX * e, YC - 3), (XC + SX * e, YC + 3)], INK, 1)
               + (text(XC + SX * e, YC + 17, f"{e:g}".replace("-", "−"), "middle") if abs(e) > 0.5 else ""))
for v in (-0.2, -0.1, 0.1, 0.2):
    out.append(line([(XC - 3, YC - SY * v), (XC + 3, YC - SY * v)], INK, 1)
               + text(XC + 7, YC - SY * v + 4, f"{v:g}".replace("-", "−")))
base = action(0)
grid = [i / 20 - 0.7 for i in range(29)]
out.append(line([(XC + SX * e, YC - SY * (action(e) - base)) for e in grid], INK, 2.5))
out.append(line([(XC + SX * e, YC - SY * action(e, True)) for e in grid], RED, 2.5, "7 4"))
for eps, color, _ in MARKS:
    out.append(shape(eps, XC + SX * eps, YC - SY * (action(eps) - base), color))
out.append(text(XC + 74, 72, "ball", "end"))
out.append(text(XC + 78, 208, "spring", "end", RED))
out.append(text(XC, Y0 + 36, f'size {it("ε")} of the variation (m); vertical axis in J s', "middle"))
print("curvatures", round(action(1) - base, 4), round(action(1, True), 4))
write(out, 660, 285)
