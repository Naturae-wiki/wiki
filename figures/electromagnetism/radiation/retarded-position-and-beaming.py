"""Retarded and present position of a moving charge, and the forward tilt of its radiation.

Left: a charge at 0.8 c passing 3 m from the observer; the retarded position is 4 m back (3-4-5 triangle).
Right: sin^2(theta) / (1 - beta cos(theta))^5, the pattern for acceleration along the velocity, for
beta = 0, 0.3 and 0.6, each scaled to the same maximum.
Used by content/electromagnetism/radiation/lienard-wiechert-potentials.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/retarded-position-and-beaming.py
"""
from math import acos, atan2, cos, degrees, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 320

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def arrow(x1, y1, x2, y2, color=INK, w=2.4, s=10):
    a = atan2(y2 - y1, x2 - x1)
    p = [(x2, y2)] + [(x2 - s * cos(a + k), y2 - s * sin(a + k)) for k in (0.42, -0.42)]
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2 - s * .8 * cos(a):.1f} {y2 - s * .8 * sin(a):.1f}" '
               f'stroke="{color}" stroke-width="{w}"/><polygon points="'
               + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{color}"/>')


# --- Left: the 3-4-5 triangle ---
BETA, Y, S = 0.8, 3.0, 47                     # speed / c, distance of the observer (m), pixels per metre
d = Y / sqrt(1 - BETA**2)
X, YB = 255, 245                              # present position, pixels
xr, yo = X - BETA * d * S, YB - Y * S
out.append(f'<path d="M20 {YB}H350" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{xr:.1f} {YB}L{X} {yo:.1f}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>'
           f'<path d="M{X} {YB}V{yo:.1f}" stroke="{INK}"/>')
arrow(X, yo, X, yo - 62, GREEN)
out.append(f'<circle cx="{xr:.1f}" cy="{YB}" r="7" fill="none" stroke="{RED}" stroke-width="2"/>'
           f'<circle cx="{X}" cy="{YB}" r="7" fill="{RED}"/><circle cx="{X}" cy="{yo:.1f}" r="4" fill="{INK}"/>')
arrow(X + 12, YB, X + 72, YB, RED)
text(X + 72, YB - 10, "v = 0.8 c", "middle", RED)
text(X + 10, yo + 5, "observer", "start")
text(X + 10, yo - 48, "E", "start", GREEN)
text(X + 8, (YB + yo) / 2 + 5, f"R = {Y:.0f} m", "start")
text((xr + X) / 2 - 14, (YB + yo) / 2 - 10, f"d = {d:.0f} m", "end", BLUE)
text((xr + X) / 2, YB - 10, f"{BETA * d:.0f} m")
text(xr, YB + 26, "position when the")
text(xr, YB + 43, "signal left")
text(X, YB + 26, "present")
text(X, YB + 43, "position")
text(180, 18, "which position counts")

# --- Right: beaming ---
PX, PY, R = 430, 170, 125


def pattern(b, t):
    return sin(t) ** 2 / (1 - b * cos(t)) ** 5


styles = ((0.0, INK, ' stroke-dasharray="2 4"'), (0.3, BLUE, ' stroke-dasharray="8 4"'), (0.6, RED, ""))
for b, color, dash in styles:
    tm = acos((sqrt(1 + 15 * b * b) - 1) / (3 * b)) if b else radians(90)
    m = pattern(b, tm)
    pts = [(R * pattern(b, t) / m, t) for t in (radians(3 * i) for i in range(121))]
    out.append('<polygon points="' + " ".join(f"{PX + r * cos(t):.1f},{PY - r * sin(t):.1f}" for r, t in pts)
               + f'" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
    xt, yt = PX + R * cos(tm), PY - R * sin(tm)
    lab = "v much less than c" if b == 0 else f"v = {b:g} c, peak at {degrees(tm):.0f}°"
    text(xt + (0 if b == 0 else 10), yt - (9 if b == 0 else 0), lab, "middle" if b == 0 else "start", color)
arrow(PX, PY, PX + 175, PY, INK, 1.8)
text(PX + 182, PY + 5, "v and a", "start")
out.append(f'<circle cx="{PX}" cy="{PY}" r="6" fill="{RED}"/>')
text(540, 18, "pattern of the radiation")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
