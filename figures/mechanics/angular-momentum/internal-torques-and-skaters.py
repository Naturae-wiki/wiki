"""Why internal torques cancel, and two skaters whose total angular momentum stays fixed.

Used by content/mechanics/angular-momentum/angular-momentum-of-a-system.md.
Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/angular-momentum/internal-torques-and-skaters.py
"""
from math import atan2, cos, hypot, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s, sub=""):
    """Italic symbol, with an optional upright subscript."""
    low = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, w=1.5, dash="", fill="none"):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}"{style}/>'


def arrow(a, b, color=INK, w=2, dash="", head=9):
    """Arrow from pixel a to pixel b, with a filled head."""
    t = atan2(b[1] - a[1], b[0] - a[0])
    h = min(head, 0.6 * hypot(b[0] - a[0], b[1] - a[1]))
    base = (b[0] - h * cos(t), b[1] - h * sin(t))
    s = 0.42 * h
    tri = (b, (base[0] - s * sin(t), base[1] + s * cos(t)), (base[0] + s * sin(t), base[1] - s * cos(t)))
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in tri)
    return line([a, base], color, w, dash) + f'<polygon points="{pts}" fill="{color}"/>'


def curve_arrow(pts, color=INK, w=1.5, dash=""):
    """Curve through pixel points, with a head on its last stretch."""
    return line(pts[:-1], color, w, dash) + arrow(pts[-2], pts[-1], color, w, head=1e-6) + arrow(
        pts[-4], pts[-1], color, 0.1, head=8)


def save(out, w, h):
    top = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([top, *out, "</svg>"]) + "\n", encoding="utf-8")


W, H = 660, 300


def dot(p, r, color):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{color}"/>'


out = [text(140, 20, "a pair of internal forces", anchor="middle"),
       text(470, 20, "two skaters, seen from above", anchor="middle")]
# --- Left: common line of action, common lever arm ---
O, A, B = (60, 245), (88, 92), (240, 188)
L = hypot(B[0] - A[0], B[1] - A[1])
u = ((B[0] - A[0]) / L, (B[1] - A[1]) / L)
out.append(line([(A[0] - 45 * u[0], A[1] - 45 * u[1]), (B[0] + 28 * u[0], B[1] + 28 * u[1])], INK, 1, "5 4"))
s = (O[0] - A[0]) * u[0] + (O[1] - A[1]) * u[1]
F = (A[0] + s * u[0], A[1] + s * u[1])
out.append(line([O, F], OCHRE, 2, "2 3"))
q = ((O[0] - F[0]) / hypot(O[0] - F[0], O[1] - F[1]), (O[1] - F[1]) / hypot(O[0] - F[0], O[1] - F[1]))
out.append(line([(F[0] + 9 * q[0], F[1] + 9 * q[1]), (F[0] + 9 * (q[0] + u[0]), F[1] + 9 * (q[1] + u[1])),
                 (F[0] + 9 * u[0], F[1] + 9 * u[1])], INK, 1))
out.append(text((O[0] + F[0]) / 2 + 9, (O[1] + F[1]) / 2 + 9, it("d"), OCHRE))
out.append(line([O, A], INK, 1) + line([O, B], INK, 1))
out.append(text(56, 170, it("r", "i"), anchor="end") + text(158, 232, it("r", "j")))
out.append(arrow(A, (A[0] + 48 * u[0], A[1] + 48 * u[1]), RED, 3))
out.append(arrow(B, (B[0] - 48 * u[0], B[1] - 48 * u[1]), BLUE, 3))
out.append(text(A[0] + 38, A[1] + 6, it("F", "ij"), RED) + text(B[0] - 28, B[1] - 40, it("F", "ji"), BLUE))
out.append(dot(A, 7, RED) + dot(B, 7, BLUE) + dot(O, 3.5, INK))
out.append(text(A[0] - 2, A[1] - 13, it("i"), RED, "middle") + text(B[0] + 4, B[1] - 13, it("j"), BLUE, "middle"))
out.append(text(O[0] - 9, O[1] + 5, it("O"), anchor="end"))
out.append(text(140, 280, f"torques −{it('Fd')} and +{it('Fd')}", anchor="middle"))

# --- Right: skaters before (parallel lines 1.0 m apart) and after (circling on a pole) ---
S, YC = 130, 145                    # pixels per metre, row of the center of mass
XB, XA = 385, 545
top, bot = YC - 0.6 * S, YC + 0.4 * S
out.append(line([(310, YC), (640, YC)], INK, 0.7, "1 4"))
out.append(line([(315, top), (460, top)], INK, 0.8, "5 4") + line([(315, bot), (460, bot)], INK, 0.8, "5 4"))
out.append(arrow((340, top), (340 + 60, top), RED, 3) + dot((340, top), 8, RED))
out.append(arrow((430, bot), (430 - 40, bot), BLUE, 3) + dot((430, bot), 10, BLUE))
out.append(text(325, top - 14, "50 kg, 3 m/s", RED) + text(445, bot + 28, "75 kg, 2 m/s", BLUE, "end"))
out.append(text(XB, YC - 26, "0.6 m", anchor="middle") + text(XB, YC + 26, "0.4 m", anchor="middle"))
out.append(arrow((XB, YC - 38), (XB, top + 2), INK, 1, head=6) + arrow((XB, YC - 22), (XB, YC - 1), INK, 1, head=6))
out.append(arrow((XB, YC + 13), (XB, YC + 1), INK, 1, head=6) + arrow((XB, YC + 30), (XB, bot - 1), INK, 1, head=6))
circ = [(XA + 0.6 * S * cos(radians(a)), YC - 0.6 * S * sin(radians(a))) for a in range(0, 361, 10)]
out.append(line(circ, RED, 1, "5 4"))
circ = [(XA + 0.4 * S * cos(radians(a)), YC - 0.4 * S * sin(radians(a))) for a in range(0, 361, 12)]
out.append(line(circ, BLUE, 1, "2 3"))
out.append(line([(XA, top), (XA, bot)], INK, 3))
out.append(arrow((XA, top), (XA + 60, top), RED, 3) + arrow((XA, bot), (XA - 40, bot), BLUE, 3))
out.append(dot((XA, top), 8, RED) + dot((XA, bot), 10, BLUE))
out.append(line([(XA - 6, YC), (XA + 6, YC)], INK, 2) + text(XA + 9, YC - 6, "cm"))
out.append(text(XB, 258, "before: moving", anchor="middle") + text(XA, 258, "after: holding a pole", anchor="middle"))
out.append(text((XB + XA) / 2, 280, f"{it('L')} = 150 kg m²/s, clockwise, in both", anchor="middle"))
save(out, W, H)
