"""Ramsey signal of a caesium fountain clock.

Two pi/2 pulses of 10 ms separated by 0.5 s. Left: probability of a transition against detuning
over the whole pattern (the fringes are too dense to draw one by one, so their upper and lower
envelopes are shown and the band between them is shaded). Right: the central fringes, with the two
points at half height where the clock compares the counts.
Used by content/atomic-molecular-optical-physics/cold-atoms-and-precision/atomic-clocks.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/ramsey-fringes.py
"""
from math import cos, hypot, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """A label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
        out.append(f'<rect x="{x0 - 2:.1f}" y="{y - size:.1f}" width="{box + 4}" '
                   f'height="{size + 4}" fill="#fff"/>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


T, TAU = 0.5, 0.010          # free time and pulse length, s
OMEGA = pi / 2 / TAU         # Rabi frequency that makes each pulse a pi/2 pulse, 1/s
Y0, Y1 = 246, 40


def parts(nu):
    """Amplitude 2(Om/Om') sin(Om' tau/2) and the cos/sin coefficients of the fringe."""
    d = 2 * pi * nu
    g = hypot(OMEGA, d)
    s, c = sin(g * TAU / 2), cos(g * TAU / 2)
    return 2 * OMEGA / g * s, c, d / g * s


def prob(nu):
    a, c, s = parts(nu)
    return (a * (c * cos(pi * nu * T) - s * sin(pi * nu * T))) ** 2


def upper(nu):
    a, c, s = parts(nu)
    return a * a * (c * c + s * s)


def py(p):
    return Y0 - p * (Y0 - Y1)


def lx(nu):
    return 52 + (nu + 125) / 250 * 250


def rx(nu):
    return 392 + (nu + 2.4) / 4.8 * 252


# Left: envelope
pts = [(lx(n), py(upper(n))) for n in range(-125, 126, 2)]
path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f"L{lx(125):.1f} {Y0}L{lx(-125):.1f} {Y0}Z",
     BLUE, 1.5, fill="#dbe5ec")
path(f"M{lx(0):.1f} {py(1):.1f}V{Y0}", RED, 2)
# Right: fringes
curve([(rx(n / 50), py(prob(n / 50))) for n in range(-120, 121)], BLUE)
half = 0.5
while prob(half) > 0.5:
    half += 1e-4
while prob(half) < 0.5:
    half -= 1e-4
path(f"M{rx(-half):.1f} {py(.5):.1f}H{rx(half):.1f}", RED, 1.5, "5 3")
for s in (-1, 1):
    out.append(f'<circle cx="{rx(s * half):.1f}" cy="{py(.5):.1f}" r="4.5" fill="{RED}"/>')
text(rx(0), py(0.5) + 17, f"{2 * half:.2f} Hz", "middle", RED)
for x0, x1, f, ticks in ((52, 302, lx, (-100, -50, 0, 50, 100)), (392, 644, rx, (-2, -1, 0, 1, 2))):
    path(f"M{x0} {Y1 - 8}V{Y0}H{x1}")
    path("".join(f"M{f(t):.1f} {Y0}v4" for t in ticks) + "".join(f"M{x0} {py(p):.1f}h-4" for p in (0, .5, 1)))
    for t in ticks:
        text(f(t), Y0 + 17, str(t).replace("-", "−"), "middle")
    for p in (0, .5, 1):
        text(x0 - 7, py(p) + 4, f"{p:g}", "end")
    text((x0 + x1) / 2, Y0 + 38, "detuning (Hz)", "middle")
vtext(14, (Y0 + Y1) / 2, "transition probability")
vtext(356, (Y0 + Y1) / 2, "transition probability")
text(177, 18, "whole pattern (envelope of the fringes)", "middle")
text(518, 18, "the central fringes", "middle")
text(lx(52), py(0.93), "centre:", color=RED, size=11)
text(lx(52), py(0.93) + 14, "see right", color=RED, size=11)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
