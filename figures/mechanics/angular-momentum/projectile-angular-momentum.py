"""Torque and angular momentum of a projectile about its launch point.

Left: a 0.50 kg ball thrown from O at 12 m/s, 60 degrees above the horizontal, with the lever arm
x of its weight at t = 1.5 s. Right: its angular momentum about O against time; the slope of the
curve is the torque -mgx.
Used by content/mechanics/angular-momentum/angular-momentum-theorem.md.
Run: python figures/mechanics/angular-momentum/projectile-angular-momentum.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def line(x1, y1, x2, y2, color=INK, w=1.0, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'


def arrow(x1, y1, x2, y2, color=INK, w=2.0):
    """Straight arrow in pixel coordinates."""
    n = hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    return (line(x1, y1, bx, by, color, w)
            + f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4 * uy:.1f},{by + 4 * ux:.1f} '
              f'{bx + 4 * uy:.1f},{by - 4 * ux:.1f}" fill="{color}"/>')


def save(width, height, body):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" '
            f'font-size="12" fill="none" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *body, "</svg>"]) + "\n",
                                                  encoding="utf-8")


M, G, V0, ANGLE = 0.50, 9.81, 12.0, pi / 3
VX, VY = V0 * cos(ANGLE), V0 * sin(ANGLE)
T_END = 2 * VY / G
T = 1.5                      # instant shown

X0, Y0, S = 34, 222, 20.5    # left panel: pixel position of O, pixels per metre


def pos(t):
    return X0 + S * VX * t, Y0 - S * (VY * t - G * t * t / 2)


def lz(t):
    """Angular momentum about O, x p_y - y p_x."""
    x, y = VX * t, VY * t - G * t * t / 2
    return M * (x * (VY - G * t) - y * VX)


def qx(t):
    return 392 + t / 2.2 * 240


def qy(value):
    return 52 - value / 70 * 170


out = []
# Left panel
out.append(line(X0 - 14, Y0, X0 + S * 13.4, Y0))
pts = " ".join("%.1f,%.1f" % pos(T_END * i / 40) for i in range(41))
out.append(f'<polyline points="{pts}" stroke="{INK}" stroke-width="1.3" stroke-dasharray="5 4"/>')
bx, by = pos(T)
out.append(arrow(X0, Y0, bx, by, INK))
out.append(line(bx, by + 46, bx, Y0, RED, 1, "2 3"))
out.append(line(X0, Y0 + 9, bx, Y0 + 9, BLUE, 3))
out.append(arrow(bx, by, bx, by + 50, RED, 2.5))
out.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5.5" fill="{INK}"/>')
out.append(f'<circle cx="{X0}" cy="{Y0}" r="4" fill="{INK}"/>')
out.append(text(X0 - 12, Y0 - 7, it("O"), "end"))
out.append(text((X0 + bx) / 2 - 8, (Y0 + by) / 2 - 8, it("r"), "end"))
out.append(text(bx + 8, by + 44, it("mg"), color=RED))
out.append(text((X0 + bx) / 2, Y0 + 27, f'lever arm {it("x")} = {VX * T:.1f} m', "middle", BLUE))
out.append(text(bx + 10, by - 6, f'{it("t")} = {T} s'))
out.append(text(X0, 22, "path of the ball"))
# Right panel
out.append(line(qx(0), 52, qx(2.25), 52))
out.append(line(qx(0), 44, qx(0), qy(-70)))
for t in (0.5, 1, 1.5, 2):
    out.append(line(qx(t), 52, qx(t), 48) + text(qx(t), 43, f"{t:g}", "middle"))
for v in (0, -20, -40, -60):
    out.append(line(qx(0) - 4, qy(v), qx(0), qy(v)))
    out.append(text(qx(0) - 8, qy(v) + 4, str(v).replace("-", "−"), "end"))
pts = " ".join(f"{qx(T_END * i / 30):.1f},{qy(lz(T_END * i / 30)):.1f}" for i in range(31))
out.append(f'<polyline points="{pts}" stroke="{INK}" stroke-width="2"/>')
slope = -M * G * VX * T
ta, tb = T - 0.6, T + 0.6
out.append(line(qx(ta), qy(lz(T) + slope * (ta - T)), qx(tb), qy(lz(T) + slope * (tb - T)),
                RED, 1.8, "7 3"))
out.append(f'<circle cx="{qx(T):.1f}" cy="{qy(lz(T)):.1f}" r="5" fill="{INK}"/>')
out.append(text(qx(1.36), qy(-41), "slope = torque", "end", RED))
out.append(text(qx(1.36), qy(-41) + 16, f'−{it("mgx")} = −{-slope:.1f} N m', "end", RED))
out.append(text(qx(1.1), 22, f'time {it("t")} (s)', "middle"))
out.append(f'<text transform="translate(350 137) rotate(-90)" text-anchor="middle" fill="{INK}">'
           f'{it("L")} about {it("O")} (kg m²/s)</text>')
save(660, 262, out)
