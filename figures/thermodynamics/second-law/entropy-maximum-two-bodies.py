"""Entropy of an isolated pair of bodies against the way they share a fixed energy.

1 kg of water at 80 C and 1 kg at 20 C. Left: total entropy change against the temperature of
the first body (the second is at 100 C minus that). Right: the two contributions at the maximum.
Used by content/thermodynamics/second-law/principle-of-increase-of-entropy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/second-law/entropy-maximum-two-bodies.py
"""
from math import log, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12.5" fill="{INK}">']


def text(x, y, s, color=INK, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(pts, color=INK, width=2.2, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def arrow(x1, y1, x2, y2, color=INK, width=2.2):
    """Straight arrow from (x1, y1) to (x2, y2)."""
    n = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    path(f"M{x1:.1f} {y1:.1f}L{bx:.1f} {by:.1f}", color, width)
    out.append(f'<polygon points="{x2:.1f},{y2:.1f} {bx - 4.5 * uy:.1f},{by + 4.5 * ux:.1f} '
               f'{bx + 4.5 * uy:.1f},{by - 4.5 * ux:.1f}" fill="{color}"/>')


def dot(x, y, color=INK, r=4):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')


C, K = 4186.0, 273.15       # heat capacity of 1 kg of water (J/K); Celsius offset
Y0, Y1 = 240, 40


def parts(t):
    """Entropy changes of the two bodies when the first is at t (Celsius)."""
    return C * log((t + K) / (80 + K)), C * log((100 - t + K) / (20 + K))


def at(t, s):
    return 62 + (85 - t) / 70 * 330, Y0 - s / 42 * (Y0 - Y1)


path(f"M62 {Y1 - 6}V{Y0}H396")
for t in range(80, 10, -10):
    x = at(t, 0)[0]
    path(f"M{x:.1f} {Y0}v4")
    text(x, Y0 + 18, str(t))
for s in (0, 10, 20, 30, 40):
    y = at(85, s)[1]
    path(f"M62 {y:.1f}h-4")
    text(54, y + 4, str(s), INK, "end")
curve([at(t, sum(parts(t))) for t in range(80, 18, -2)], RED)
top = at(50, sum(parts(50)))
path(f"M{top[0]:.1f} {top[1]:.1f}V{at(0, 18)[1]:.1f}M{top[0]:.1f} {at(0, 9)[1]:.1f}V{Y0}", INK, 1, "3 4")
dot(*at(80, 0))
dot(*top)
text(at(80, 0)[0] + 9, Y0 - 9, "start", INK, "start")
text(top[0], top[1] - 12, "equilibrium: +36.2 J/K")
arrow(*at(76.5, 17.2), *at(68.5, 31.2), BLUE)
arrow(*at(23.5, 17.2), *at(31.5, 31.2), BLUE)
text(top[0], at(0, 14)[1], "heat flows this way,", BLUE)
text(top[0], at(0, 14)[1] + 16, "from either side", BLUE)
text(229, Y0 + 38, "temperature of the first body (°C)")
text(0, 0, "total entropy change (J/K)", extra=f' transform="translate(16 {(Y0 + Y1) / 2}) rotate(-90)"')

# --- Right: the bookkeeping at equilibrium ---
Z = 140                     # pixel row of zero
SC = 88 / 420               # pixels per J/K
hot, cold = parts(50)
path(f"M440 {Z}H650")
for x, v, color, name in ((475, hot, RED, "hot body"), (545, cold, BLUE, "cold body"), (615, hot + cold, INK, "total")):
    h = abs(v) * SC
    out.append(f'<rect x="{x - 20}" y="{Z - h if v > 0 else Z:.1f}" width="40" height="{h:.1f}" fill="{color}"/>')
    text(x, Z - h - 7 if v > 0 else Z + h + 16, f"{v:+.1f}".replace("-", "−"), color)
    text(x, Z + 16 if v > 0 else Z - 8, name, color, extra=' font-size="11.5"')
text(545, Y0 + 38, "entropy changes (J/K)")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
