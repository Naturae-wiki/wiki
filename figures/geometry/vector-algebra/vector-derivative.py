"""The derivative of a vector function as the limit of a difference quotient, and the
derivative of a vector of constant length.

Left: the curve traced by A(t) = (2t, 3t - t²). At t = 0.5 the difference quotients
[A(t + Δt) - A(t)] / Δt for Δt = 1 and Δt = 0.5 are (2, 1) and (2, 1.5); as Δt shrinks they
turn into the derivative dA/dt = (2, 3 - 2t) = (2, 2), tangent to the curve. All three are
drawn from A(0.5), to the same scale as the curve. Right: a vector of constant length R = 1.5 rotating with
angular velocity ω = 1; the chord ΔA for Δθ = 40° and the derivative, of length ωR,
perpendicular to A (also drawn to scale).
Used by content/geometry/vector-algebra/vector-functions-of-a-scalar.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geometry/vector-algebra/vector-derivative.py
"""
from math import atan2, cos, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
GREY = "#9a948e"
W, H = 680, 300
SCALE = [52, 62]                        # pixels per unit in each panel
ORIGINS = [(40, 250), (510, 178)]       # pixel position of the origin in each panel
T0, DTS, Q = 0.5, (1.0, 0.5), 1.0       # point, the two Δt, drawing scale of the derivatives
R, OMEGA, TH, DTH = 1.5, 1.0, radians(35), radians(40)


def A(t):
    return (2 * t, 3 * t - t * t)


def dA(t):
    return (2.0, 3 - 2 * t)


def quotient(t, dt):
    a, b = A(t), A(t + dt)
    return ((b[0] - a[0]) / dt, (b[1] - a[1]) / dt)


QS = [quotient(T0, dt) for dt in DTS]
assert all(abs(q[0] - e[0]) < 1e-12 and abs(q[1] - e[1]) < 1e-12
           for q, e in zip(QS, [(2, 1), (2, 1.5)]))
assert dA(T0) == (2.0, 2.0)


def P(panel, p):
    ox, oy = ORIGINS[panel]
    return round(ox + SCALE[panel] * p[0]), round(oy - SCALE[panel] * p[1])


def arrow(p, q, color, width=2.5, dash="", head=11):
    ang = atan2(q[1] - p[1], q[0] - p[0])
    hw = head * 0.42
    bx, by = q[0] - head * cos(ang), q[1] - head * sin(ang)
    h1 = (round(bx + hw * sin(ang)), round(by - hw * cos(ang)))
    h2 = (round(bx - hw * sin(ang)), round(by + hw * cos(ang)))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{p[0]} {p[1]}L{round(bx)} {round(by)}" stroke="{color}" '
            f'stroke-width="{width}"{d}/>'
            f'<polygon points="{q[0]},{q[1]} {h1[0]},{h1[1]} {h2[0]},{h2[1]}" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12):
    return f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def vec(s):
    """A symbol with an arrow over it is hard in SVG text; use a bold italic letter."""
    return f'<tspan font-style="italic" font-weight="bold">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">']

# --- Left panel ---
o = P(0, (0, 0))
out.append(f'<path d="M{o[0] - 10} {o[1]}H{P(0, (6.6, 0))[0]}M{o[0]} {o[1] + 10}'
           f'V{P(0, (0, 3.6))[1]}" stroke="{GREY}" stroke-width="1"/>')
curve = " ".join("%d,%d" % P(0, A(3 * k / 40)) for k in range(41))
out.append(f'<polyline points="{curve}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
p0 = P(0, A(T0))
styles = [(OCHRE, "3 3"), (BLUE, "7 4")]
for dt, (col, dash) in zip(DTS, styles):
    pt = P(0, A(T0 + dt))
    out.append(f'<circle cx="{pt[0]}" cy="{pt[1]}" r="3.5" fill="{col}"/>')
out.append(arrow(o, p0, INK, 1.5, head=8))
for q, (col, dash) in zip(QS, styles):
    out.append(arrow(p0, P(0, (A(T0)[0] + Q * q[0], A(T0)[1] + Q * q[1])), col, 2.5, dash))
d0 = dA(T0)
tip = P(0, (A(T0)[0] + Q * d0[0], A(T0)[1] + Q * d0[1]))
out.append(arrow(p0, tip, RED, 3))
out.append(f'<circle cx="{p0[0]}" cy="{p0[1]}" r="3.5" fill="{INK}"/>')
out.append(text(p0[0] + 10, p0[1] + 16, f"{vec('A')}({T0:g})"))
out.append(text(tip[0] - 70, tip[1] - 8, f"d{vec('A')}/d{it('t')} = ({d0[0]:g}, {d0[1]:g})", RED))
for k, (dt, q, (col, _)) in enumerate(zip(DTS, QS, styles)):
    pt = P(0, A(T0 + dt))
    out.append(text(pt[0] + 2, pt[1] + 18, f"{vec('A')}({T0 + dt:g})", col, size=11))
x0 = 210
out.append(text(x0, 252, f"{vec('A')}({it('t')}) = (2{it('t')}, 3{it('t')} − {it('t')}²)"))
for k, (dt, q, (col, _)) in enumerate(zip(DTS, QS, styles)):
    out.append(text(x0, 270 + 16 * k, f"Δ{it('t')} = {dt:g}:  Δ{vec('A')}/Δ{it('t')} = "
                    f"({q[0]:g}, {q[1]:g})", col, size=11))
out.append(text(20, 20, "difference quotients turn into the tangent", size=13))

# --- Right panel ---
c = P(1, (0, 0))
out.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{round(R * SCALE[1])}" fill="none" stroke="{GREY}" '
           f'stroke-dasharray="2 3"/>')
a1 = (R * cos(TH), R * sin(TH))
a2 = (R * cos(TH + DTH), R * sin(TH + DTH))
v = (-OMEGA * R * sin(TH), OMEGA * R * cos(TH))
assert abs(a1[0] * v[0] + a1[1] * v[1]) < 1e-12
p1, p2 = P(1, a1), P(1, a2)
out.append(arrow(c, p2, GREY, 1.5, "5 3"))
out.append(arrow(c, p1, BLUE, 2.5))
out.append(arrow(p1, p2, OCHRE, 2, "3 3"))
vt = P(1, (a1[0] + Q * v[0], a1[1] + Q * v[1]))
out.append(arrow(p1, vt, RED, 3))
# right angle between A and its derivative
u = (cos(TH), sin(TH))
t = (-sin(TH), cos(TH))
r = 0.17
m = [P(1, (a1[0] - r * u[0], a1[1] - r * u[1])),
     P(1, (a1[0] - r * u[0] + r * t[0], a1[1] - r * u[1] + r * t[1])),
     P(1, (a1[0] + r * t[0], a1[1] + r * t[1]))]
out.append(f'<path d="M{m[0][0]} {m[0][1]}L{m[1][0]} {m[1][1]}L{m[2][0]} {m[2][1]}" fill="none" '
           f'stroke="{INK}" stroke-width="1"/>')
q = P(1, (a1[0] * 0.5, a1[1] * 0.5))
out.append(text(q[0] + 8, q[1] + 12, f"{vec('A')}({it('t')})", BLUE))
out.append(text(p2[0] - 120, p2[1] - 4, f"{vec('A')}({it('t')} + Δ{it('t')})", GREY))
mc = P(1, ((a1[0] + a2[0]) / 2, (a1[1] + a2[1]) / 2))
out.append(text(mc[0] - 28, mc[1] + 20, f"Δ{vec('A')}", OCHRE))
out.append(text(vt[0] + 6, vt[1] + 2, f"d{vec('A')}/d{it('t')}", RED))
out.append(text(390, 20, f"constant length: d{vec('A')}/d{it('t')} perpendicular to {vec('A')}",
                size=13))
out.append(text(410, 286, f"|{vec('A')}| = {R:g},  ω = {OMEGA:g},  "
                f"|d{vec('A')}/d{it('t')}| = ω{it('R')} = {OMEGA * R:g}", size=11))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
