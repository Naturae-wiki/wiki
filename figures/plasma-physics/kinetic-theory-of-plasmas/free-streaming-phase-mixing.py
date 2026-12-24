"""Phase mixing of a density ripple in a collisionless gas (free streaming, no fields).

Initial distribution f = n0 g(v) [1 + eps cos(k x)], with g a Maxwellian of thermal speed v_t.
With no forces the Vlasov equation gives f(x, v, t) = f(x - v t, v, 0). Left: lines where
the ripple part cos(k (x - v t)) is zero, in the phase plane of k x (0 to 4 pi) and v / v_t
(-3 to 3), at t = 0 (dashed, vertical) and at k v_t t = 3 (solid, sheared). Right: the
density ripple amplitude, which is the velocity average of the ripple,
exp(-(k v_t t)^2 / 2).
Used by content/plasma-physics/kinetic-theory-of-plasmas/vlasov-equation.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/kinetic-theory-of-plasmas/free-streaming-phase-mixing.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 340
# Left panel: phase plane.
LX0, LX1, Y0, Y1 = 60, 330, 280, 50
KX_HI, V_HI = 4 * math.pi, 3.0
# Right panel: amplitude against k v_t t.
RX0, RX1 = 410, 650
TAU_HI = 4.0
TAU_MARK = 3.0

lx = lambda kx: LX0 + (LX1 - LX0) * kx / KX_HI
ly = lambda v: Y0 - (Y0 - Y1) * (v + V_HI) / (2 * V_HI)
rx = lambda tau: RX0 + (RX1 - RX0) * tau / TAU_HI
ry = lambda a: Y0 - (Y0 - Y1) * a


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


def clipped(kx0, tau):
    """Segment of the line k x = kx0 + tau * (v / v_t), tau >= 0, inside the phase-plane box."""
    if tau == 0:
        return (kx0, -V_HI, kx0, V_HI) if 0 <= kx0 <= KX_HI else None
    va = max(-V_HI, -kx0 / tau)
    vb = min(V_HI, (KX_HI - kx0) / tau)
    if va >= vb:
        return None
    return (kx0 + tau * va, va, kx0 + tau * vb, vb)


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
# Left panel frame and axes.
parts.append(f'<rect x="{LX0}" y="{Y1}" width="{LX1 - LX0}" height="{Y0 - Y1}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for i, lab in enumerate(["0", "\u03c0", "2\u03c0", "3\u03c0", "4\u03c0"]):
    x = lx(i * math.pi)
    parts += [seg(x, Y0, x, Y0 + 4), text(x, Y0 + 17, lab, INK, 11)]
for v in (-3, -2, -1, 0, 1, 2, 3):
    parts += [seg(LX0 - 4, ly(v), LX0, ly(v)), text(LX0 - 8, ly(v) + 4, f"{v}".replace("-", "\u2212"), INK, 11, "end")]
parts += [text((LX0 + LX1) / 2, Y0 + 38, "position, k x", INK, 12),
          text(LX0 - 34, (Y0 + Y1) / 2, "velocity, v / v\u209c", INK, 12, "middle",
               f' transform="rotate(-90 {LX0 - 34} {(Y0 + Y1) / 2})"'),
          text((LX0 + LX1) / 2, Y1 - 14, "zeros of the ripple in phase space", INK, 13)]
for n in range(-12, 18):
    kx0 = math.pi / 2 + n * math.pi
    s0 = clipped(kx0, 0.0)
    if s0:
        parts.append(seg(lx(s0[0]), ly(s0[1]), lx(s0[2]), ly(s0[3]), BLUE, 1.4, "5 4"))
    s1 = clipped(kx0, TAU_MARK)
    if s1:
        parts.append(seg(lx(s1[0]), ly(s1[1]), lx(s1[2]), ly(s1[3]), RED, 1.6))
# Right panel.
parts += [seg(RX0, Y0, RX1 + 6, Y0), seg(RX0, Y0, RX0, Y1 - 6)]
for t in range(5):
    parts += [seg(rx(t), Y0, rx(t), Y0 + 4), text(rx(t), Y0 + 17, f"{t}", INK, 11)]
for a in (0, 0.5, 1):
    parts += [seg(RX0 - 4, ry(a), RX0, ry(a)), text(RX0 - 8, ry(a) + 4, f"{a:g}", INK, 11, "end")]
parts += [text((RX0 + RX1) / 2, Y0 + 38, "time, k v\u209c t", INK, 12),
          text((RX0 + RX1) / 2, Y1 - 14, "density ripple amplitude", INK, 13)]
pts = [f"{rx(TAU_HI * j / 80):.1f},{ry(math.exp(-(TAU_HI * j / 80) ** 2 / 2)):.1f}" for j in range(81)]
parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GREEN}" stroke-width="2.2"/>')
parts.append(seg(rx(TAU_MARK), Y0, rx(TAU_MARK), Y1, INK, 1, "2 3"))
parts.append(text(rx(TAU_MARK) + 4, ry(0.3), "time of the", INK, 11, "start"))
parts.append(text(rx(TAU_MARK) + 4, ry(0.3) + 14, "solid lines", INK, 11, "start"))
parts.append(text(rx(1.25) + 6, ry(0.62), "exp(\u2212(k v\u209c t)\u00b2 / 2)", GREEN, 12, "start"))
# Legend under the left panel title.
parts += [seg(LX0 + 4, Y0 + 52, LX0 + 30, Y0 + 52, BLUE, 1.4, "5 4"), text(LX0 + 36, Y0 + 56, "t = 0", BLUE, 12, "start"),
          seg(LX0 + 110, Y0 + 52, LX0 + 136, Y0 + 52, RED, 1.6), text(LX0 + 142, Y0 + 56, "k v\u209c t = 3", RED, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
