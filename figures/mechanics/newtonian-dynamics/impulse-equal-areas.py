"""Impulse as the area under F(t).

Left: a half-sine force pulse on a batted ball and the constant average force with the same area.
Right: the net force on a person landing with stiff and with bent knees, two pulses of equal area.
Used by content/mechanics/newtonian-dynamics/impulse.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/newtonian-dynamics/impulse-equal-areas.py
"""
from math import atan2, cos, hypot, pi, sin, sqrt  # noqa: F401
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 290
Y0, Y1 = 240, 34


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript; the next text returns to the baseline with up()."""
    return f'<tspan dy="3" font-size="10">{s}</tspan>'


def up(s):
    return f'<tspan dy="-3">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def arrow(x0, y0, x1, y1, color, width=2.2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    a = atan2(y1 - y0, x1 - x0)
    bx, by = x1 - 8 * cos(a), y1 - 8 * sin(a)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    head = " ".join(f"{px:.1f},{py:.1f}" for px, py in (
        (x1, y1), (bx - 4 * sin(a), by + 4 * cos(a)), (bx + 4 * sin(a), by - 4 * cos(a))))
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" '
            f'stroke-width="{width}"{d}/><polygon points="{head}" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="none">']
XL, XR, PW = 52, 392, 250                 # left edge of each plot and common width
FL, FR = 24.0, 30.0                       # top of each force axis, kN
J_BALL, T_BALL = 0.145 * 90, 1.0          # N s, ms
J_LAND = 70 * 5.0                         # N s


def pulse(x0, tmax, fmax, j, tau, n=24):
    """Points of a half-sine pulse of impulse j (N s) and duration tau (ms); force in kN."""
    peak = pi * j / (2 * tau)
    return [(x0 + tau * i / n / tmax * PW, Y0 - peak * sin(pi * i / n) / fmax * (Y0 - Y1))
            for i in range(n + 1)]


def poly(pts, color, dash="", op=0.16):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polygon points="{p}" fill="{color}" fill-opacity="{op}"/>'
            f'<polyline points="{p}" stroke="{color}" stroke-width="2"{d}/>')


def axes(x0, xt, tmax, yt, fmax):
    d = f"M{x0} {Y1 - 6}V{Y0}H{x0 + PW + 6}"
    d += "".join(f"M{x0 + t / tmax * PW:.1f} {Y0}v4" for t in xt)
    d += "".join(f"M{x0} {Y0 - f / fmax * (Y0 - Y1):.1f}h-4" for f in yt)
    out.append(f'<path d="{d}" stroke="{INK}"/>')
    for t in xt:
        out.append(text(x0 + t / tmax * PW, Y0 + 17, f"{t:g}", anchor="middle"))
    for f in yt:
        out.append(text(x0 - 7, Y0 - f / fmax * (Y0 - Y1) + 4, f"{f:g}", anchor="end"))
    out.append(text(x0 + PW / 2, Y0 + 36, "time (ms)", anchor="middle"))


# Left: ball. The contact lasts from 0 to 1 ms on an axis of 1.25 ms.
out.append(poly(pulse(XL, 1.25, FL, J_BALL, T_BALL), RED))
avg = Y0 - J_BALL / T_BALL / FL * (Y0 - Y1)
xe = XL + T_BALL / 1.25 * PW
out.append(f'<path d="M{XL} {avg:.1f}H{xe:.1f}V{Y0}" stroke="{BLUE}" stroke-width="2" '
           f'stroke-dasharray="6 4"/>')
axes(XL, (0, 0.25, 0.5, 0.75, 1), 1.25, (0, 5, 10, 15, 20), FL)
out.append(text(XL + 4, 18, "Ball on bat: force (kN)"))
out.append(text(XL + 128, 52, f"peak {pi / 2 * J_BALL / T_BALL:.1f} kN", RED))
out.append(text(xe + 5, avg - 2, "average", BLUE))
out.append(text(xe + 5, avg + 13, f"{J_BALL / T_BALL:.2f} kN", BLUE))
out.append(text(XL + 100, 190, "area = " + it("J"), anchor="middle"))
out.append(text(XL + 100, 206, f"{J_BALL:.2f} N s", anchor="middle"))

# Right: landing.
out.append(poly(pulse(XR, 220, FR, J_LAND, 200), BLUE, "6 4"))
out.append(poly(pulse(XR, 220, FR, J_LAND, 20), RED))
axes(XR, (0, 50, 100, 150, 200), 220, (0, 10, 20, 30), FR)
out.append(text(XR + 4, 18, "Landing: net force (kN)"))
out.append(text(XR + 30, 66, "stiff legs, 20 ms", RED))
out.append(text(XR + 30, 82, f"peak {pi / 2 * J_LAND / 20:.1f} kN, area {J_LAND:.0f} N s", RED))
out.append(text(XR + 70, 188, "bent knees, 200 ms", BLUE))
out.append(text(XR + 70, 204, f"peak {pi / 2 * J_LAND / 200:.2f} kN, area {J_LAND:.0f} N s", BLUE))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
