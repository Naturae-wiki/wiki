"""Euler's equations without torque, integrated for a phone-shaped box.

Uniform box of 0.20 kg, 150 x 75 x 8 mm, spun at 10 rad/s with an error of 0.1 rad/s in omega_1.
Left: about axis 3 (largest moment). Right: about axis 2 (intermediate moment).
Used by content/mechanics/rigid-body/eulers-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/rigid-body/phone-spin-components.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def it(s, sub=""):
    """Italic symbol with an optional subscript."""
    tail = f'<tspan font-size="9" dy="3">{sub}</tspan><tspan dy="-3">\u200b</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{tail}'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, w=1.5, dash="", fill="none", extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{da}{extra}/>')


def poly(pts):
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def arrow(x0, y0, x1, y1, color=INK, w=2, dash=""):
    """Straight arrow from (x0, y0) to (x1, y1), in pixels."""
    n = hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 9 * ux, y1 - 9 * uy
    path(f"M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}", color, w, dash)
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * uy:.1f} {by + 4 * ux:.1f}'
               f'L{bx + 4 * uy:.1f} {by - 4 * ux:.1f}z" fill="{color}"/>')


M, A, B, C = 0.20, 0.150, 0.075, 0.008
I1, I2, I3 = M * (B * B + C * C) / 12, M * (A * A + C * C) / 12, M * (A * A + B * B) / 12


def rate(w):
    return ((I2 - I3) * w[1] * w[2] / I1, (I3 - I1) * w[2] * w[0] / I2, (I1 - I2) * w[0] * w[1] / I3)


def solve(w, t_end, frames, steps=40):
    """Fourth-order Runge-Kutta; returns frames + 1 samples."""
    h = t_end / frames / steps
    res = [w]
    for _ in range(frames):
        for _ in range(steps):
            k1 = rate(w)
            k2 = rate([a + h / 2 * k for a, k in zip(w, k1)])
            k3 = rate([a + h / 2 * k for a, k in zip(w, k2)])
            k4 = rate([a + h * k for a, k in zip(w, k3)])
            w = [a + h / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(w, k1, k2, k3, k4)]
        res.append(w)
    return res


T_END, N = 4.0, 100
Y0, Y1 = 240, 40
STYLE = ((BLUE, ""), (RED, "8 4"), (GREEN, "2 3"))


def py(w):
    return (Y0 + Y1) / 2 - w / 12 * (Y0 - Y1) / 2


for x0, start, title in ((58, [0.1, 0.0, 10.0], "spin about axis 3: stable"),
                         (378, [0.1, 10.0, 0.0], "spin about axis 2: unstable")):
    def px(t):
        return x0 + t / T_END * 262

    path(f"M{x0} {Y1}V{Y0}H{px(T_END):.1f}")
    path(f"M{x0} {py(0):.1f}H{px(T_END):.1f}", INK, 0.6)
    for k in range(5):
        path(f"M{px(k):.1f} {Y0}v4M{x0} {py(5 * k - 10):.1f}h-4", INK, 1)
        text(px(k), Y0 + 17, f"{k}", "middle")
        text(x0 - 7, py(5 * k - 10) + 4, f"{5 * k - 10}".replace("-", "−"), "end")
    data = solve(start, T_END, N)
    for c, (color, dash) in enumerate(STYLE):
        path(poly((px(T_END * i / N), py(w[c])) for i, w in enumerate(data)), color, 2, dash)
    text(px(T_END / 2), 22, title, "middle", INK, ' font-weight="bold"')
    text(px(T_END / 2), Y0 + 38, f"time {it('t')} (s)", "middle")
    if start[2]:
        text(px(2), py(10) + 20, it("ω", "3"), "middle", GREEN)
        text(px(2), py(0) - 10, f"{it('ω', '1')} and {it('ω', '2')}: at most 0.1", "middle")
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" text-anchor="middle">'
           f'body components of {it("ω")} (rad/s)</text>')
for k, (color, dash) in enumerate(STYLE):
    x = 230 + 76 * k
    path(f"M{x} 292h30", color, 2.2, dash)
    text(x + 36, 296, it("ω", str(k + 1)), "start", color)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
