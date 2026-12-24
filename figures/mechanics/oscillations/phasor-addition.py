"""Two oscillations of the same frequency added as rotating vectors (left) and as functions of time (right):
amplitudes 3 and 4 cm, phase difference 60 degrees, so the sum has amplitude 6.08 cm and phase 34.7 degrees.
Used by content/mechanics/oscillations/superposition-of-harmonic-motions.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/phasor-addition.py
"""
from math import atan2, cos, degrees, exp, hypot, log10, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def svg(w, h):
    """Wrap everything drawn so far and write it next to this script."""
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
            f'stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([head, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")


def path(d, color=INK, width=1, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def poly(pts, color=INK, width=2, dash="", close=False):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else ""), color, width, dash)


def dot(x, y, r=4, color=INK):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def arrow(x0, y0, x1, y1, color=INK, width=2, dash=""):
    a = atan2(y1 - y0, x1 - x0)
    path(f"M{x0:.1f} {y0:.1f}L{x1 - 7 * cos(a):.1f} {y1 - 7 * sin(a):.1f}", color, width, dash)
    tips = [(x1, y1)] + [(x1 - 10 * cos(a + s), y1 - 10 * sin(a + s)) for s in (0.4, -0.4)]
    out.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in tips) + f'" fill="{color}"/>')


def text(x, y, s, color=INK, anchor="start", size=12, rot=0):
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" '
               f'font-size="{size}"{turn}>{s}</text>')


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, i):
    return f'{it(s)}<tspan dy="3" font-size="11">{i}</tspan><tspan dy="-3">\u200b</tspan>'


A1, A2, D = 3.0, 4.0, radians(60)
SX, SY = A1 + A2 * cos(D), A2 * sin(D)
A, PHI = hypot(SX, SY), atan2(SY, SX)
U = 38                      # pixels per centimetre
X0, Y0 = 40, 215


def P(x, y):
    return X0 + U * x, Y0 - U * y


def arc(r, a, b, color):
    poly([(X0 + r * cos(a + (b - a) * i / 12), Y0 - r * sin(a + (b - a) * i / 12)) for i in range(13)], color, 1.2)


path(f"M20 {Y0}H262M{X0} 235V50", INK, 0.7)
poly([P(A1, 0), P(SX, SY), P(A2 * cos(D), A2 * sin(D))], INK, 1, "3 3")
arrow(*P(0, 0), *P(A1, 0), BLUE, 2.4)
arrow(*P(0, 0), *P(A2 * cos(D), A2 * sin(D)), OCHRE, 2.4, "7 3")
arrow(*P(0, 0), *P(SX, SY), RED, 3)
arc(34, 0, PHI, RED)
arc(84, 0, D, OCHRE)
text(108, Y0 + 17, f"{sub('A', 1)} = 3 cm", BLUE)
text(48, 72, f"{sub('A', 2)} = 4 cm", OCHRE)
text(200, 160, f"{it('A')} = {A:.2f} cm", RED)
text(X0 + 64, Y0 - 66, "60°", OCHRE, size=11)
text(X0 + 38, Y0 - 5, f"{degrees(PHI):.1f}°", RED, size=11)
text(20, 28, "phasors at the instant when the first points along the axis", size=11)


def tx(p):
    return 335 + p * 300


def ty(y):
    return 165 - y * 17


path(f"M335 40V285M335 {ty(0)}H645", INK)
for y in (-6, -3, 0, 3, 6):
    path(f"M335 {ty(y)}h-4")
    text(327, ty(y) + 4, str(y).replace("-", "−"), anchor="end")
for p, s in ((0.5, f"{it('T')}/2"), (1, it("T"))):
    path(f"M{tx(p)} {ty(0)}v4", INK)
    text(tx(p) + 3, ty(0) + 17, s, anchor="middle")
N = 48
curves = ((A1, 0, BLUE, 1.6, ""), (A2, D, OCHRE, 1.6, "7 3"), (A, PHI, RED, 2.6, ""))
for amp, ph, color, wid, dash in curves:
    poly([(tx(i / N), ty(amp * cos(2 * pi * i / N + ph))) for i in range(N + 1)], color, wid, dash)
xs = 1 - PHI / (2 * pi)
path(f"M{tx(xs):.1f} {ty(A):.1f}V{ty(-6.9):.1f}M{tx(1):.1f} {ty(A1):.1f}V{ty(-6.9):.1f}", INK, 0.8, "2 3")
text(652, ty(-7.7), f"{degrees(PHI):.1f}° early", anchor="end", size=11)
text(302, 165, "displacement (cm)", anchor="middle", rot=-90)
text(tx(0.42), 52, "thick: the sum", RED)
svg(660, 305)
