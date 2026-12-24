"""Lines of D, eps0 E and P in a capacitor with an insulating slab, and of E and D for an electret.

Left: a slab with P = 0.6 D between charged plates. Each line stands for one fifth of the charge
density on the plates: five lines of D cross everything, three of eps0 E end on the bound
charge of the slab, and P has three lines, inside the slab only.
Right: a uniformly polarized sphere with no free charge. Outside, both fields are that of a
dipole, with lines r = L sin^2(theta); inside, eps0 E = -P/3 and D = +2P/3.
Used by content/electromagnetism/fields-in-matter/electric-displacement.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/fields-in-matter/displacement-slab-and-electret.py
"""
from math import asin, atan2, cos, degrees, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def head(x, y, dx, dy, color):
    """Arrowhead centred at (x, y) along the direction (dx, dy)."""
    return (f'<path d="M5 0L-4 -4V4z" transform="translate({x:.1f} {y:.1f}) '
            f'rotate({degrees(atan2(dy, dx)):.0f})" fill="{color}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: the capacitor, once for each field ---
TOP, S0, S1, BOT = 52, 112, 200, 260     # plates and faces of the slab
WIDE = 84


def vline(x, y0, y1, color, dash=""):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y0}V{y1}" stroke="{color}" stroke-width="1.8"{style}/>')
    out.append(head(x, (y0 + y1) / 2 + 2, 0, 1, color))


for k, (name, color) in enumerate((("D", RED), ("ε₀E", BLUE), ("P", GREEN))):
    x0 = 8 + k * 104
    out.append(f'<rect x="{x0}" y="{S0}" width="{WIDE}" height="{S1 - S0}" fill="{INK}" fill-opacity="0.09"/>')
    out.append(f'<path d="M{x0} {TOP - 3}h{WIDE}M{x0} {BOT + 3}h{WIDE}" stroke="{INK}" stroke-width="6"/>')
    out.append(text(x0 + WIDE / 2, 296, name, color))
    xs = [x0 + 10 + 16 * i for i in range(5)]
    for i, x in enumerate(xs):
        bound = i in (0, 2, 4)           # three of the five lines meet bound charge
        out.append(text(x, TOP - 11, "+"))
        out.append(text(x, BOT + 19, "−"))
        if name == "D":
            vline(x, TOP, BOT, color)
        elif name == "ε₀E":
            if bound:
                vline(x, TOP, S0, color, "6 3")
                vline(x, S1, BOT, color, "6 3")
                out.append(text(x, S0 + 13, "−"))
                out.append(text(x, S1 - 4, "+"))
            else:
                vline(x, TOP, BOT, color, "6 3")
        elif bound:
            vline(x, S0, S1, color, "2 3")
out.append(text(154, 320, "slab between charged plates"))

# --- Right: electret sphere ---
R, CY = 32, 156
for cx, name, color, dash in ((408, "E", BLUE, "6 3"), (584, "D", RED, "")):
    clip = f"c{name}"
    out.append(f'<clipPath id="{clip}"><rect x="{cx - 72}" y="36" width="144" height="240"/></clipPath>')
    out.append(f'<circle cx="{cx}" cy="{CY}" r="{R}" fill="{INK}" fill-opacity="0.09" stroke="{INK}"/>')
    style = f' stroke-dasharray="{dash}"' if dash else ""
    for s in (-1, 1):
        for x in (0.35, 0.7, 0.88):
            t0 = asin(x)
            big = R / x ** 2
            ts = [t0 + (pi - 2 * t0) * i / 40 for i in range(41)]
            pts = [(cx + s * big * sin(t) ** 3, CY - big * sin(t) ** 2 * cos(t)) for t in ts]
            line = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
            out.append(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="1.6"{style} '
                       f'clip-path="url(#{clip})"/>')
            if x > 0.5:                  # on the equator the outside field is opposite to P
                out.append(head(pts[20][0], CY + 1, 0, 1, color))
            else:
                a, b = pts[3], pts[4]
                out.append(head(*b, b[0] - a[0], b[1] - a[1], color))
                a, b = pts[36], pts[37]
                out.append(head(*a, b[0] - a[0], b[1] - a[1], color))
            half = R * cos(t0)
            if name == "D":
                out.append(f'<path d="M{cx + s * x * R:.1f} {CY - half:.1f}v{2 * half:.1f}" stroke="{color}" stroke-width="1.6"/>')
                if x < 0.8:
                    out.append(head(cx + s * x * R, CY - 2, 0, -1, color))
        if name == "E":
            x = 0.42 * R
            half = (R * R - x * x) ** 0.5
            out.append(f'<path d="M{cx + s * x:.1f} {CY - half:.1f}v{2 * half:.1f}" stroke="{color}" stroke-width="1.6"{style}/>')
            out.append(head(cx + s * x, CY + 2, 0, 1, color))
    out.append(text(cx, 296, name, color))
out.append(f'<path d="M496 {CY + 24}v-42" stroke="{GREEN}" stroke-width="3"/>'
           f'<path d="M496 {CY - 28}l-6 12h12z" fill="{GREEN}"/>')
out.append(text(496, CY + 40, "P", GREEN))
out.append(text(496, 320, "uniformly polarized sphere, no free charge"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
