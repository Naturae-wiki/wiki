"""Radiation reaction: runaway and pre-accelerated solutions, and a damped charged oscillator.

Left: solutions of a - tau da/dt = F/m for a force constant from t = 0 to T = 5 tau: the bounded one and
the one with a = 0 until t = 0. Right: x'' - tau x''' + w0^2 x = 0 without its runaway part, for the
exaggerated value w0 tau = 0.05: x = exp(-g t) cos(w t), with g, w from the complex root of the cubic.
Used by content/electromagnetism/radiation/radiation-reaction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/runaway-and-damped-oscillator.py
"""
from math import cos, exp, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 320
Y0, Y1 = 262, 50
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def line(d, color=INK, w=2.0, extra=""):
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" {extra}/>')


def curve(pts, color, w=2.6, extra=""):
    line("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, w, extra)


# --- Left: response to a rectangular push; a in units of F/m, t in units of tau ---
T, XL, XR, A0, A1 = 5.0, 50, 320, -1.0, 1.5


def px(t):
    return XL + (t + 4) / 12 * (XR - XL)


def py(a):
    return Y0 - (a - A0) / (A1 - A0) * (Y0 - Y1)


def bounded(t):
    if t < 0:
        return exp(t) * (1 - exp(-T))
    return 1 - exp(t - T) if t < T else 0.0


line(f"M{XL} {Y1}V{Y0}M{XL} {py(0):.1f}H{XR}" + "".join(f"M{px(t):.1f} {py(0):.1f}v5" for t in range(-4, 9, 2))
     + "".join(f"M{XL} {py(a):.1f}h-5" for a in (-1, 0, 1)), w=1.4)
line(f"M{px(-4):.1f} {py(0):.1f}H{px(0):.1f}V{py(1):.1f}H{px(T):.1f}V{py(0):.1f}H{px(8):.1f}", BLUE, 1.4)
curve([(px(i / 8), py(bounded(i / 8))) for i in range(-32, 65)], INK)
curve([(px(i / 40), py(1 - exp(i / 40))) for i in range(28)], RED, 2.6, 'stroke-dasharray="7 4"')
for t in range(-4, 9, 2):
    if t and t > -4:
        text(px(t), py(0) + 20, str(t).replace("-", "−"))
for a in (-1, 0, 1):
    text(XL - 9, py(a) + 5, str(a).replace("-", "−"), "end")
text(px(2.6), py(1) - 9, "force / m", color=BLUE)
text(px(-0.9), py(0.75), "bounded", "end")
text(px(1.3), py(-0.8), "runaway", "start", RED)
text(185, 20, "acceleration under a short push")
text(185, Y0 + 42, "time / τ")

# --- Right: damped oscillation ---
WT = 0.05
s = complex(0, 1)                                  # root of s^2 - WT s^3 + 1 = 0 near i (Newton's method)
for _ in range(20):
    s -= (s * s - WT * s**3 + 1) / (2 * s - 3 * WT * s * s)
X0, X1, TM, YM = 420, 680, 12, (Y0 + Y1) / 2       # TM: number of periods shown


def qx(t):
    return X0 + t / TM * (X1 - X0)


def qy(x):
    return YM - x * (Y0 - Y1) / 2


line(f"M{X0} {Y1}V{Y0}M{X0} {YM}H{X1}" + "".join(f"M{qx(t):.1f} {YM - 3}v6" for t in range(0, TM + 1, 2))
     + "".join(f"M{X0} {qy(x):.1f}h-5" for x in (-1, 0, 1)), w=1.4)
ts = [i / 14 for i in range(14 * TM + 1)]
curve([(qx(t), qy(exp(s.real * 2 * pi * t) * cos(s.imag * 2 * pi * t))) for t in ts], INK, 1.8)
for sign in (1, -1):
    curve([(qx(t), qy(sign * exp(s.real * 2 * pi * t))) for t in ts[::14]], RED, 1.8, 'stroke-dasharray="6 4"')
for t in range(0, TM + 1, 4):
    text(qx(t), Y0 + 20, str(t))
for x in (-1, 0, 1):
    text(X0 - 9, qy(x) + 5, str(x).replace("-", "−"), "end")
text(qx(4.2), qy(0.75), "envelope", "start", RED)
text(550, 20, "charge on a spring: displacement")
text(550, Y0 + 42, "time / period")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
