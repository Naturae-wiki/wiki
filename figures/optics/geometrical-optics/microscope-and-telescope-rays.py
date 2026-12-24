"""Ray paths in a microscope and in an astronomical telescope (paraxial tracing, thin lenses).

Top: three rays from the tip of a small object; the objective forms an enlarged intermediate image and
the eyepiece sends out parallel light. Bottom: light from two stars, one on the axis and one off it.
Used by content/optics/geometrical-optics/optical-instruments.md.
"""
import re
from math import atan2, cos, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s, after=""):
    """Subscript, followed by text back on the baseline."""
    return f'<tspan dy="4" font-size="10">{s}</tspan>' + (f'<tspan dy="-4">{after}</tspan>' if after else "")


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    if "<tspan" in s and anchor != "start":     # place by estimated width: some renderers misplace tspans
        width = 7.7 * len(re.sub("<[^>]*>", "", s))
        x, anchor = x - width / (2 if anchor == "middle" else 1), "start"
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


W, H = 660, 430


def lens(x, axis, half):
    """Symbol of a thin converging lens."""
    line([(x, axis - half), (x, axis + half)], INK, 2)
    head((x, axis + half), (x, axis - half), INK)
    head((x, axis - half), (x, axis + half), INK)


def trace(axis, h, u, x, lenses, x_end, color, dash=""):
    """Follow a ray (height h, slope u, start x) through thin lenses [(position, focal length)]."""
    pts = [(x, axis - h)]
    for xl, f in lenses:
        h += u * (xl - x)
        x = xl
        u -= h / f
        pts.append((x, axis - h))
    pts.append((x_end, axis - h - u * (x_end - x)))
    line(pts, color, 1.6, dash)
    return pts


def dimension(xa, xb, y, s):
    line([(xa, y), (xb, y)], INK, 1)
    head((xb, y), (xa, y), size=6)
    head((xa, y), (xb, y), size=6)
    text((xa + xb) / 2, y - 6, s)


# --- Microscope: objective 50 px, optical tube length 250 px, eyepiece 75 px ---
AX, XO, FO, DELTA, FE = 110, 100, 50, 250, 75
s = FO + FO**2 / DELTA                    # object distance for an image at FO + DELTA
XI, XE, TIP = XO + FO + DELTA, XO + FO + DELTA + FE, 8
line([(12, AX), (648, AX)], INK, 1, "8 3 2 3")
for h, dash in ((15, ""), (0, "6 4"), (-15, "2 3")):
    p = trace(AX, TIP, (h - TIP) / s, XO - s, [(XO, FO), (XE, FE)], 625, BLUE, dash)
    head(p[-2], p[-1], BLUE)
lens(XO, AX, 34)
lens(XE, AX, 72)
line([(XO - s, AX), (XO - s, AX - TIP)], RED, 4)
line([(XI, AX), (XI, AX + TIP * DELTA / FO)], RED, 4)
text(12, 18, "Microscope", "start", extra=' font-weight="bold"')
text(XO, AX - 44, "objective")
text(XE, AX - 80, "eyepiece")
text(XO - s, AX + 20, "object", color=RED)
text(XI + 14, AX + 62, "intermediate image", "end", RED)
dimension(XO + FO, XI, AX - 26, "optical tube length Δ")
text(640, 178, "parallel light to the eye", "end", BLUE)

# --- Telescope: objective 300 px, eyepiece 70 px ---
AX, XO, FO, FE = 310, 110, 300, 70
XE, U = XO + FO + FE, -0.09               # slope of the light from the second star
line([(12, AX), (648, AX)], INK, 1, "8 3 2 3")
for h in (42, 0, -42):
    for u, color, dash in ((0, INK, ""), (U, RED, "6 4")):
        if h == 0 and u == 0:
            continue
        p = trace(AX, h - u * 90, u, XO - 90, [(XO, FO), (XE, FE)], 632, color, dash)
        head(p[0], p[1], color, 0.55)
        head(p[-2], p[-1], color)
lens(XO, AX, 52)
lens(XE, AX, 58)
line([(XO + FO, AX), (XO + FO, AX - U * FO)], RED, 4)
xp = XE + FE * (1 + FE / FO)              # image of the objective: the exit pupil
r = 42 * FE / FO
line([(xp, AX - 34), (xp, AX - r)], GREEN, 3)
line([(xp, AX + r), (xp, AX + 34)], GREEN, 3)
text(12, 222, "Telescope", "start", extra=' font-weight="bold"')
text(XO, AX - 62, "objective")
text(XE, AX - 66, "eyepiece")
text(xp + 6, AX + 50, "exit pupil", color=GREEN)
text(XO + FO - 8, AX + 48, "intermediate image", "end", RED)
dimension(XO, XO + FO, 392, it("f") + sub("ob"))
dimension(XO + FO, XE, 392, it("f") + sub("e"))
text(12, 418, "solid: star on the axis; dashed: star off the axis", "start")
save(W, H)
