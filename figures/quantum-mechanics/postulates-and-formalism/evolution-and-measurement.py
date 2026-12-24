"""Deterministic evolution interrupted by a measurement, for an electron spin in a 1 mT field.

The spin starts in |+>, the eigenstate of X with outcome +1. The curve is the Born probability
cos^2(omega t / 2) of the outcome +1 if X were measured at time t. X is measured at t = 12 ns; the
two branches show the same probability for later times after each of the two outcomes.
Used by content/quantum-mechanics/postulates-and-formalism/postulates-of-quantum-mechanics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/evolution-and-measurement.py
"""
from math import cos, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330


def path(d, colour=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{extra}/>'


def curve(pts, colour, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), colour, width, dash)


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

HBAR, MU_B, G = 1.054571817e-34, 9.2740100657e-24, 2.00231930436  # SI, CODATA
OMEGA = G * MU_B * 1e-3 / HBAR * 1e-9   # precession frequency in rad/ns, field 1 mT
T_M, T_MAX = 12.0, 60.0                 # time of the measurement and end of the axis, ns
X0, X1, Y0, Y1 = 62, 640, 270, 62


def prob(t):
    return cos(OMEGA * t / 2) ** 2


def px(t):
    return X0 + t / T_MAX * (X1 - X0)


def py(p):
    return Y0 - p * (Y0 - Y1)


out.append(path(f"M{X0} {Y1}V{Y0}H{X1}"))
out.append(path("".join(f"M{px(t):.1f} {Y0}v4" for t in range(0, 61, 10))
                + "".join(f"M{X0} {py(p):.1f}h-4" for p in (0, 0.5, 1))))
for t in range(0, 61, 10):
    out.append(text(px(t), Y0 + 18, t))
for p in (0, 0.5, 1):
    out.append(text(X0 - 8, py(p) + 4, p, anchor="end"))
out.append(text((X0 + X1) / 2, Y0 + 40, "time t (ns)"))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" fill="{INK}" '
           f'text-anchor="middle">probability of outcome +1</text>')

steps = 96
later = [T_M + i * (T_MAX - T_M) / steps for i in range(steps + 1)]
out.append(curve([(px(i * T_M / 24), py(prob(i * T_M / 24))) for i in range(25)], INK, 2.4))
out.append(curve([(px(t), py(prob(t - T_M))) for t in later], BLUE, 2.2))
out.append(curve([(px(t), py(1 - prob(t - T_M))) for t in later], RED, 2.2, "7 4"))
out.append(path(f"M{px(T_M):.1f} {Y1 - 14}V{Y0}", INK, 1, "2 3"))
out.append(f'<circle cx="{px(T_M):.1f}" cy="{py(prob(T_M)):.1f}" r="4.5" fill="{INK}"/>')
out.append(text(px(T_M) - 9, py(prob(T_M)) + 14, f"{prob(T_M):.2f}", anchor="end"))
out.append(text(px(T_M), Y1 - 20, "X measured"))

# legend
out.append(path("M300 22h30", BLUE, 2.2))
out.append(text(337, 26, "after outcome +1 (state |+&gt;)", BLUE, "start"))
out.append(path("M300 41h30", RED, 2.2, "7 4"))
out.append(text(337, 45, "after outcome −1 (state |−&gt;)", RED, "start"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
