"""Classification of planar fixed points by trace and determinant, with a sample portrait of each type.

Left: the (trace, determinant) plane and the path of the damped-pendulum example (omega0 = 2 /s).
Right: linear flows computed exactly from the matrix exponential, for the letters on the left.
Used by content/mechanics/nonlinear-dynamics-and-chaos/fixed-points.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/nonlinear-dynamics-and-chaos/trace-determinant-plane.py
"""
from math import *
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=None, extra=""):
    fill = f' fill="{color}"' if color else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fill}{extra}>{s}</text>')


def line(pts, color=INK, w=1.6, dash="", extra=""):
    """Polyline through pixel points."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def head(x, y, dx, dy, color=INK, s=5):
    """Arrowhead at pixel (x, y) pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<path d="M{x + a:.1f} {y + b:.1f}L{x - a - b * .8:.1f} {y - b + a * .8:.1f}'
               f'L{x - a + b * .8:.1f} {y - b - a * .8:.1f}z" fill="{color}"/>')


def dot(x, y, color=INK, filled=True, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color if filled else "#fff"}" '
               f'stroke="{color}" stroke-width="1.6"/>')


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


def rk4(f, s, h):
    """One fourth-order Runge-Kutta step."""
    a = f(s)
    b = f([x + h / 2 * k for x, k in zip(s, a)])
    c = f([x + h / 2 * k for x, k in zip(s, b)])
    d = f([x + h * k for x, k in zip(s, c)])
    return [x + h / 6 * (p + 2 * q + 2 * r + t) for x, p, q, r, t in zip(s, a, b, c, d)]


CX, Y0, SX, SY = 172, 206, 25, 21.5


def to(t, d):
    return CX + SX * t, Y0 - SY * d


# --- Left: the plane, tau in 1/s and Delta in 1/s^2 ---
out.append(f'<path d="M12 {Y0}H328M{CX} 336V28" stroke="{INK}" fill="none"/>')
head(330, Y0, 1, 0)
head(CX, 26, 0, -1)
text(334, Y0 + 17, f"trace {it('τ')}", "end")
text(CX + 9, 22, f"determinant {it('Δ')}")
line([to(t / 2, t * t / 16) for t in range(-11, 12)], RED, 1.8, "7 4")
text(*to(4.55, 4.0), f"{it('τ')}² = 4{it('Δ')}", color=RED)
for t, d, s in ((-2.35, 5.2, "stable focus"), (2.3, 5.2, "unstable focus"), (-4.6, 1.2, "stable node"),
                (4.4, 1.2, "unstable node"), (3, -3.2, "saddle"), (-3.4, -3.2, "saddle")):
    text(*to(t, d), s, "middle")
text(to(0, 7.2)[0] + 7, to(0, 7.2)[1], "centres on axis")
for t, d, s in ((-1, -4, "A"), (-5, 4, "B"), (-1, 4, "C"), (0, 4, "D")):
    x, y = to(t, d)
    dot(x, y, GREEN)
    text(x + (9 if s != "B" else 0), y + (4 if s != "B" else 18), s, "start" if s != "B" else "middle",
         GREEN, ' font-weight="bold"')

# --- Right: linearised damped pendulum, y1' = y2, y2' = -Delta y1 + tau y2 ---
R = 58                               # half-width of a panel
for k, (name, tau, det, starts, T) in enumerate((
        ("A  saddle", -1, -4, [(-1, .5), (-1, .95), (1, -.5), (1, -.95), (-.45, 1), (.45, -1)], 3),
        ("B  stable node", -5, 4, [(-1, 0), (-1, 1), (1, 0), (1, -1), (0, 1), (0, -1)], 5),
        ("C  stable focus", -1, 4, [(-1, 0), (1, 0)], 6),
        ("D  centre", 0, 4, [(.35, 0), (.65, 0), (.95, 0)], pi))):
    cx, cy = 432 + 154 * (k % 2), 90 + 168 * (k // 2)
    out.append(f'<rect x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}" fill="none" stroke="{INK}"/>')
    text(cx, cy - R - 8, name, "middle", extra=' font-weight="bold"')
    text(cx, cy + R + 15, f"{it('τ')} = {tau}, {it('Δ')} = {det}".replace("= -", "= −"), "middle", extra=' font-size="11"')
    q = tau * tau - 4 * det
    if q > 0:                        # eigenvector directions (1, lambda), with y2 drawn in units of 2/s
        for lam in ((tau + sqrt(q)) / 2, (tau - sqrt(q)) / 2):
            m = lam / 2
            e = min(1, 1 / abs(m))
            line([(cx - R * e, cy + R * e * m), (cx + R * e, cy - R * e * m)], RED, 1.6, "5 3")
            for sg in (1, -1):
                u = .62 * e * sg
                w = 1 if lam > 0 else -1
                head(cx + R * u, cy - R * u * m, w * sg, -w * sg * m, RED, 4)
    for s in starts:
        s, pts, h = list(s), [s], T / 400
        for i in range(1, 401):
            s = rk4(lambda z: [2 * z[1], -det / 2 * z[0] + tau * z[1]], s, h)
            if max(map(abs, s)) > 1.001:
                break
            if i % (8 if q < 0 else 10) == 0:
                pts.append(tuple(s))
        pix = [(cx + R * a, cy - R * b) for a, b in pts]
        line(pix, BLUE, 1.4)
        i = len(pix) // 4 if name[0] in "AB" else 5
        if len(pix) > i + 1:
            head(*pix[i], pix[i + 1][0] - pix[i - 1][0], pix[i + 1][1] - pix[i - 1][1], BLUE, 4)
    dot(cx, cy, INK, name[0] != "A", 3)

save(660, 350)
