"""Mach cone and pressure along a converging-diverging nozzle.

Left: circular pulses sent out at equal intervals by a source moving at Mach 2, and the cone that
touches them. Right: section of a nozzle (exit area 1.6875 times the throat) and the pressure
along it, from the area-Mach number relation for gamma = 1.4 and the normal-shock jumps, for four
outlet pressures.
Used by content/fluid-dynamics/compressible-flow/supersonic-flow.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import asin, cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 350


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, w=2.2, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


# --- Gas dynamics, gamma = 1.4 ---
def area(m):
    return ((1 + .2 * m * m) / 1.2) ** 3 / m


def p_ratio(m):
    return (1 + .2 * m * m) ** -3.5


def mach(a, supersonic):
    """Invert area(m) = a by bisection on the chosen branch."""
    lo, hi = (1, 6) if supersonic else (1e-3, 1)
    for _ in range(60):
        mid = (lo + hi) / 2
        if (area(mid) < a) == supersonic:
            lo = mid
        else:
            hi = mid
    return lo


def section(x):
    """Area over throat area; inlet at x = -1, throat at 0, exit at 1.5."""
    return 1 + 1.6 * x * x if x < 0 else 1 + (area(2) - 1) * (3 * (x / 1.5) ** 2 - 2 * (x / 1.5) ** 3)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: Mach cone ---
X, Y, STEP, M = 262, 180, 33, 2.0
out.append(text(145, 20, "Body moving at Mach 2"))
for n in range(1, 6):
    out.append(f'<circle cx="{X - n * STEP}" cy="{Y}" r="{n * STEP / M:.1f}" stroke="{BLUE}" stroke-width="1.5"/>'
               f'<circle cx="{X - n * STEP}" cy="{Y}" r="2" fill="{INK}"/>')
mu = asin(1 / M)
L = 5 * STEP * cos(mu) + 25
for s in (1, -1):
    out.append(poly([(X, Y), (X - L * cos(mu), Y + s * L * sin(mu))], RED, 2.4))
out.append(f'<path d="M{X - 5 * STEP} {Y}H{X}" stroke="{INK}" stroke-dasharray="2 3"/>')
c = (X - 5 * STEP, Y)
r = 5 * STEP / M
out.append(poly([c, (c[0] + r * sin(mu), Y - r * cos(mu))], INK, 1.5))
out.append(f'<circle cx="{X}" cy="{Y}" r="5" fill="{INK}"/><path d="M{X + 8} {Y}h30m-8 -4l8 4l-8 4" stroke="{INK}" stroke-width="2"/>')
out.append(f'<path d="M{X - 60} {Y}A60 60 0 0 1 {X - 60 * cos(mu):.1f} {Y - 60 * sin(mu):.1f}" stroke="{INK}"/>')
out.append(text(X - 40, Y - 5, "μ") + text(c[0] + 14, Y - 40, "ct", anchor="end") + text(X + 24, Y + 20, "v"))
out.append(text(X - 20, Y - 90, "no signal yet") + text(X - 20, Y + 98, "no signal yet"))
out.append(text(145, 332, "sin μ = ct / vt = 1/M"))


# --- Right: nozzle ---
def px(x):
    return 368 + (x + 1) / 2.5 * 240


def py(p):
    return 310 - p * 190


xs = [-1 + i / 20 for i in range(51)]
out.append(text(488, 20, "Pressure along a nozzle"))
for s in (1, -1):
    out.append(poly([(px(x), 66 + s * 13 * section(x)) for x in xs], INK, 2.4))
out.append(f'<path d="M385 66h40m-8 -4l8 4l-8 4" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<path d="M368 110V310H608M{px(0)} 84V310" stroke="{INK}" stroke-width="1"/>'.replace(
    f"M{px(0)} 84V310", ""))
out.append(f'<path d="M{px(0):.1f} 84V310" stroke="{INK}" stroke-dasharray="2 3"/>')
for p in (0, .2, .4, .6, .8, 1):
    out.append(f'<path d="M364 {py(p):.1f}h4" stroke="{INK}"/>' + text(360, py(p) + 5, f"{p:g}", anchor="end"))
sub = [(x, p_ratio(mach(section(x), False))) for x in xs]
sup = [(x, p_ratio(mach(section(x), x > 0))) for x in xs]
# a: subsonic throughout, sonic area 0.8 of the throat
a = [(x, p_ratio(mach(section(x) / .8, False))) for x in xs]
# c: normal shock where the area is about 1.3 times the throat
xs_shock = min((x for x in xs if x > 0), key=lambda x: abs(section(x) - 1.3))
a_s = section(xs_shock)
m1 = mach(a_s, True)
jump = 1 + 2.8 / 2.4 * (m1 * m1 - 1)
m2 = sqrt((.4 * m1 * m1 + 2) / (2.8 * m1 * m1 - .4))
p02 = p_ratio(m1) * jump / p_ratio(m2)
after = [(x, p02 * p_ratio(mach(section(x) * area(m2) / a_s, False))) for x in xs if x >= xs_shock]


def draw(pts, color, w, dash=""):
    out.append(poly([(px(x), py(p)) for x, p in pts], color, w, dash))


draw(a, GREEN, 2.2, "2 4")
draw(sub, BLUE, 2.2, "8 4")
draw([(xs_shock, p_ratio(m1))] + after, RED, 2.4, "5 2")
draw(sup, INK, 2.4)
for tag, p, col in (("a", a[-1][1], GREEN), ("b", sub[-1][1], BLUE), ("c", after[-1][1], RED), ("d", sup[-1][1], INK)):
    out.append(text(620, py(p) + (1 if tag == "a" else 7 if tag == "b" else 5), tag, col))
out.append(text(px(xs_shock) + 10, py(.5), "shock", RED, "start"))
out.append(text(px(0), 328, "throat") + text(608, 328, "exit") + text(385, 328, "inlet"))
out.append(f'<text transform="translate(326 215) rotate(-90)" fill="{INK}" text-anchor="middle">p/p₀</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
