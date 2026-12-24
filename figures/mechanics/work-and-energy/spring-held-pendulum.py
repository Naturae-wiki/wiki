"""An upright rod held by a torsion spring: the upright position loses its stability.

U(theta) - U(0) = k theta^2/2 + m g L (cos theta - 1), with k = 4.0 N m/rad and L = 0.50 m, for
three masses at the top of the rod. The curvature at zero, k - m g L, changes sign at 0.815 kg.
Used by content/mechanics/work-and-energy/stability-of-equilibrium.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/work-and-energy/spring-held-pendulum.py
"""
from math import cos, degrees, hypot, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 350


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(d, color=INK, width=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def curve(points, color=INK, width=2.0, extra=""):
    return line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, extra)


def arrow(x0, y0, x1, y1, color=INK, width=2.0, size=8):
    """Straight arrow from (x0, y0) to (x1, y1), with a filled head."""
    length = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    bx, by, half = x1 - size * ux, y1 - size * uy, 0.45 * size
    head = (f"{x1:.1f},{y1:.1f} {bx - half * uy:.1f},{by + half * ux:.1f} "
            f"{bx + half * uy:.1f},{by - half * ux:.1f}")
    return (line(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, width)
            + f'<polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
K, L, G = 4.0, 0.5, 9.81
MC = K / (G * L)


def u(deg, m):
    t = radians(deg)
    return 0.5 * K * t * t + m * G * L * (cos(t) - 1)


def tilt(m):
    """Non-zero equilibrium angle for m > MC, by bisection on K t = m g L sin t."""
    lo, hi = 0.1, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if K * mid < m * G * L * sin(mid) else (lo, mid)
    return degrees(lo)


# --- The device ---
CX, CY, LEN, T = 112, 262, 170, radians(24)
TX, TY = CX + LEN * sin(T), CY - LEN * cos(T)
out.append(line(f"M50 {CY + 22}H175", INK, 2.5))
out.append(line("".join(f"M{x} {CY + 22}l-8 9" for x in range(62, 176, 14)), INK, 1))
out.append(line(f"M{CX} {CY}V{CY - LEN - 20}", INK, 1, ' stroke-dasharray="4 4"'))
out.append(line(f"M{CX} {CY + 22}V{CY}", INK, 2))
spiral = [(CX + (4 + 1.5 * a) * sin(a), CY - (4 + 1.5 * a) * cos(a)) for a in (i * 0.35 for i in range(37))]
out.append(curve(spiral, OCHRE, 1.8))
out.append(line(f"M{CX} {CY}L{TX:.1f} {TY:.1f}", INK, 3))
out.append(f'<circle cx="{TX:.1f}" cy="{TY:.1f}" r="12" fill="{BLUE}"/>')
out.append(arrow(TX, TY + 12, TX, TY + 54, RED, 2.2) + text(TX + 7, TY + 48, f"{it('mg')}", RED, "start"))
out.append(text(TX + 17, TY + 4, it("m"), BLUE, "start"))
arc = [(CX + 92 * sin(T * i / 8), CY - 92 * cos(T * i / 8)) for i in range(9)]
out.append(curve(arc, INK, 1.2) + text(CX + 21, CY - 100, it("θ")))
out.append(text(CX + 58, CY - 62, it("L"), INK, "start"))
out.append(text(CX + 30, CY + 6, "torsion spring", OCHRE, "start"))
out.append(text(112, 318, f"{it('κ')} = 4.0 N m/rad, {it('L')} = 0.50 m"))

# --- Potential energy ---
X0, X1, DM = 300, 640, 100


def px(d):
    return X0 + (d + DM) / (2 * DM) * (X1 - X0)


def py(e):
    return 215 - 135 * e


out.append(line(f"M{X0} 25V285H{X1}") + line(f"M{X0} {py(0):.1f}H{X1}", INK, 0.6))
for e in (-0.4, 0, 0.4, 0.8, 1.2):
    label = "0" if e == 0 else f"{e}".replace("-", "−")
    out.append(line(f"M{X0} {py(e):.1f}h-4") + text(X0 - 8, py(e) + 4, label, INK, "end"))
for d in (-90, -45, 0, 45, 90):
    out.append(line(f"M{px(d):.1f} 285v4") + text(px(d), 303, f"{d}°".replace("-", "−")))
out.append(text(px(0), 325, f"tilt {it('θ')}"))
out.append(text(0, 0, f"{it('U')}({it('θ')}) − {it('U')}(0) (J)", INK, "middle", ' transform="translate(252 150) rotate(-90)"'))
for m, color, dashes in ((0.6, BLUE, ""), (MC, OCHRE, ' stroke-dasharray="2 4"'), (1.0, RED, ' stroke-dasharray="8 4"')):
    pts = [(px(d), py(u(d, m))) for d in range(-100, 101, 4) if u(d, m) < 1.38]
    out.append(curve(pts, color, 2.4, dashes))
for d in (-tilt(1.0), tilt(1.0)):
    out.append(f'<circle cx="{px(d):.1f}" cy="{py(u(d, 1.0)):.1f}" r="5" fill="{RED}"/>')
out.append(f'<circle cx="{px(0):.1f}" cy="{py(0):.1f}" r="5" fill="#fff" stroke="{RED}" stroke-width="2"/>')
for i, (lab, color, dashes) in enumerate((("0.60 kg", BLUE, ""), ("0.815 kg", OCHRE, ' stroke-dasharray="2 4"'),
                                          ("1.0 kg", RED, ' stroke-dasharray="8 4"'))):
    out.append(line(f"M430 {36 + 18 * i}h30", color, 2.4, dashes) + text(466, 40 + 18 * i, lab, color, "start"))
out.append(text(px(tilt(1.0)), py(u(tilt(1.0), 1.0)) + 21, f"+{tilt(1.0):.0f}°", RED))
out.append(text(px(-tilt(1.0)), py(u(tilt(1.0), 1.0)) + 21, f"−{tilt(1.0):.0f}°", RED))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
