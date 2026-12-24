"""Cooling power of one Peltier couple against the current.

Q_c = S T_c I - R I^2/2 - K (T_h - T_c), with S = 400 uV/K, R = 20 mohm, K = 3 mW/K and the hot
side held at 300 K, for three temperatures of the cold side.
Used by content/thermodynamics/irreversible-thermodynamics/thermoelectric-effects.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/irreversible-thermodynamics/peltier-cooling-power.py
"""
from math import hypot
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def text(x, y, s, anchor="start", color=INK, size=12, rot=None):
    """Text at a pixel position; rot turns it about that point."""
    turn = f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot is not None else ""
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}"{turn}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def dot(x, y, color=INK, r=4.5):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


def head(x, y, dx, dy, color=INK, s=8):
    """Arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = hypot(dx, dy)
    a, b = dx / n * s, dy / n * s
    out.append(f'<polygon points="{x:.1f},{y:.1f} {x - a - b * .45:.1f},{y - b + a * .45:.1f} '
               f'{x - a + b * .45:.1f},{y - b - a * .45:.1f}" fill="{color}"/>')


def write(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
           f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n",
                                                  encoding="utf-8")

S, R, K, TH = 400e-6, 0.020, 3e-3, 300.0
X0, X1, Y0, Y1 = 76, 520, 270, 30
I_MAX, Q_LO, Q_HI = 10.0, -0.1, 0.4


def q_cold(i, tc):
    return S * tc * i - R * i * i / 2 - K * (TH - tc)


def px(i):
    return X0 + i / I_MAX * (X1 - X0)


def py(q):
    return Y0 - (q - Q_LO) / (Q_HI - Q_LO) * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}M{X0} {py(0):.1f}H{X1}")
for i in range(2, 11, 2):
    path(f"M{px(i):.1f} {py(0):.1f}v5")
    text(px(i), py(0) + 18, str(i), "middle")
for q in (-0.1, 0, 0.1, 0.2, 0.3, 0.4):
    path(f"M{X0} {py(q):.1f}h-5")
    text(X0 - 9, py(q) + 4, f"{q:.1f}".replace("-", "−"), "end")
for tc, c, d in ((300, RED, ""), (280, BLUE, "8 4"), (260, GREEN, "2 4")):
    pts = [(i / 4, q_cold(i / 4, tc)) for i in range(41)]
    curve([(px(i), py(q)) for i, q in pts], c, 2.3, d)
    best = S * tc / R
    dot(px(best), py(q_cold(best, tc)), c)
    label = "no difference" if tc == 300 else f"{TH - tc:.0f} K colder"
    text(px(10) + 8, py(q_cold(10, tc)) + 4, label, "start", c)
text(px(1.2), py(0.36), "pumping grows", "middle")
text(px(1.2), py(0.36) + 16, "as I", "middle")
text(px(9.1), py(0.36), "Joule heat grows", "middle")
text(px(9.1), py(0.36) + 16, "as I²", "middle")
text(px(4.6), py(-0.075), "below zero: the cold side warms up", "middle")
text((X0 + X1) / 2, Y0 + 24, "current I (A)", "middle")
text(24, (Y0 + Y1) / 2, "heat removed from the cold side (W)", "middle", rot=-90)
write(660, 305)
