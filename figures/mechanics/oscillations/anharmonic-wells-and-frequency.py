"""Left: a lopsided well (quadratic term in the force) and the centre of the swing at five energies.
Right: frequency against amplitude for a cubic term, exact and first correction.
Used by content/mechanics/oscillations/anharmonic-oscillations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/anharmonic-wells-and-frequency.py
"""
from math import atan2, cos, degrees, exp, hypot, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def svg(w, h):
    """Wrap everything drawn so far and write it next to this script."""
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            f'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def poly(pts, color=INK, width=2, dash="", close=False):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else ""), color, width, dash)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    a = atan2(y1 - y0, x1 - x0)
    path(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * cos(a):.1f} {y1 - 7 * sin(a):.1f}", color, width, dash)
    tips = [(x1, y1)] + [(x1 - 10 * cos(a + s), y1 - 10 * sin(a + s)) for s in (0.4, -0.4)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in tips) + f'" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{turn}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    return f'{it(s)}<tspan dy="3" font-size="11">{i}</tspan><tspan dy="-3">\u200b</tspan>'


# --- Left: V/(m w0^2) = x^2/2 + b x^3/3, b in units of 1/length ---
B = -0.3


def V(x):
    return x * x / 2 + B * x ** 3 / 3


def px(x):
    return 165 + x * 68


def py(v):
    return 262 - v * 135


def root(e, a, b):
    """Solve V(x) = e between a and b by bisection."""
    for _ in range(60):
        c = (a + b) / 2
        if (V(a) - e) * (V(c) - e) <= 0:
            b = c
        else:
            a = c
    return (a + b) / 2


path(f"M{px(-1.95):.0f} 262H{px(2.4):.0f}M{px(0):.1f} 262V45", INK)
poly([(px(x / 20), py(x * x / 800)) for x in range(-34, 35)], INK, 1.5, "5 4")
poly([(px(x / 20), py(V(x / 20))) for x in range(-30, 45)], BLUE, 2.2)
mids = [(px(0), py(0))]
for e in (0.2, 0.5, 0.8, 1.1, 1.35):
    a, b = root(e, -2, 0), root(e, 0, 1 / -B)
    path(f"M{px(a):.1f} {py(e):.1f}H{px(b):.1f}", INK, 0.8)
    mids.append((px((a + b) / 2), py(e)))
poly(mids, RED, 1.6, "2 3")
for m in mids:
    dot(*m, 3.6, RED)
text(px(2.4), 279, f"displacement {it('x')}", anchor="end")
text(22, 150, "energy", rot=-90)
text(20, 30, "parabola (dashed)", size=11)
text(px(1.05), 30, "lopsided well", BLUE, size=11)
text(px(0.4), 70, "centre of the swing", RED, "middle", 11)

# --- Right: exact frequency of x'' + w0^2 x + alpha x^3 = 0, s = |alpha| A^2 / w0^2 ---
def ratio(s):
    """omega/omega_0, by the midpoint rule; s carries the sign of alpha."""
    n = 400
    q = sum(1 / sqrt(1 + s / 2 * (1 + sin((i + 0.5) * pi / 2 / n) ** 2)) for i in range(n)) / n
    return 1 / q


def qx(s):
    return 410 + s * 220


def qy(w):
    return 262 - (w - 0.4) * 210


path(f"M410 35V262H{qx(1.02):.0f}", INK)
for i in range(6):
    path(f"M{qx(i / 5):.1f} 262v4")
    text(qx(i / 5), 279, f"{i / 5:.1f}", anchor="middle")
for w in (0.4, 0.6, 0.8, 1.0, 1.2, 1.4):
    path(f"M410 {qy(w):.1f}h-4")
    text(402, qy(w) + 4, f"{w:.1f}", anchor="end")
path(f"M410 {qy(1):.1f}H{qx(1):.1f}", INK, 0.7, "1 3")
for sign, color in ((1, BLUE), (-1, RED)):
    last = 1.0 if sign > 0 else 0.97
    poly([(qx(last * i / 40), qy(ratio(sign * last * i / 40))) for i in range(41)], color, 2.2)
    poly([(qx(0), qy(1)), (qx(1), qy(1 + sign * 3 / 8))], color, 1.4, "6 4")
dot(qx(0.18), qy(ratio(0.18)), 4.5, INK)
text(qx(0.17), qy(ratio(0.18)) - 11, "example", anchor="middle", size=11)
text(qx(0.32), qy(1.32), "hardening", BLUE)
text(qx(0.22), qy(0.70), "softening", RED)
text(372, 150, f"{it('ω')} / {sub('ω', 0)}", anchor="middle", rot=-90)
text(520, 299, f"|{it('α')}| {it('A')}² / {sub('ω', 0)}²", anchor="middle")
text(qx(0), 24, "solid: exact   dashed: first correction", size=11)
svg(660, 308)
