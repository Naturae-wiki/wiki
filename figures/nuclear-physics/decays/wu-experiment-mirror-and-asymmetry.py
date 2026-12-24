"""Wu experiment: the arrangement and its mirror image, and the angular distribution of the electrons.

Left: a cobalt-60 nucleus with spin up emits electrons mostly downwards. In a mirror whose plane contains
the vertical the sense of rotation reverses, so the spin points down, while a vertical motion does not
change: the image emits electrons along its spin, which is never observed. Right: W = 1 - P (v/c) cos(theta)
for an unpolarized source, for P = 0.6 and electrons of 0.10 MeV, and for full polarization at the
maximum energy 0.318 MeV.
Used by content/nuclear-physics/decays/parity-violation-in-beta-decay.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/decays/wu-experiment-mirror-and-asymmetry.py
"""
from math import cos, radians, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, X0, X1, Y0, Y1 = 720, 340, 430, 700, 280, 40

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


def arrow(x, ya, yb, colour, width, dash=""):
    s = 1 if yb > ya else -1
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {ya}V{yb - 8 * s}" stroke="{colour}" stroke-width="{width}"{d}/>'
               f'<path d="M{x - 5} {yb - 9 * s}h10l-5 {9 * s}z" fill="{colour}"/>')


# --- Left: the arrangement (x = 95) and its mirror image (x = 265); mirror plane at x = 180 ---
text(95, 18, "observed", extra=' font-weight="bold"')
text(265, 18, "mirror image", extra=' font-weight="bold"')
out.append(f'<path d="M180 30V300" stroke="{INK}" stroke-width="1.5" stroke-dasharray="8 4"/>')
text(180, 318, "mirror")
for x, up in ((95, True), (265, False)):
    out.append(f'<circle cx="{x}" cy="160" r="26" fill="white" stroke="{INK}" stroke-width="2"/>')
    text(x, 157, "Co", extra=' font-size="11"')
    text(x, 170, "60", extra=' font-size="11"')
    arrow(x, 130, 60, RED, 3.5) if up else arrow(x, 60, 128, RED, 3.5)
    text(x + (-10 if up else 10), 82, "spin", "end" if up else "start", RED)
    # Rotation seen from slightly above: the front of the ring moves right for spin up, left for spin down.
    tip = x + 34 if up else x - 34
    s = 1 if up else -1
    out.append(f'<path d="M{x - 34 * s} 156C{x - 26 * s} 208 {x + 26 * s} 208 {tip} 160" fill="none" stroke="{GREEN}" stroke-width="2"/>'
               f'<path d="M{tip + 1 * s} 151l{-9 * s} 9l{12 * s} 4z" fill="{GREEN}"/>')
    for dx, y in ((-26, 268), (0, 290), (26, 268)):
        arrow(x + dx, 212, y, BLUE, 2, "6 3")
    text(x + (-36 if up else 36), 250, "e−", "end" if up else "start", BLUE)

# --- Right: angular distribution ---
px = lambda d: X0 + d / 180 * (X1 - X0)
py = lambda w: Y0 - w / 2 * (Y0 - Y1)
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}' + "".join(f"M{px(d):.1f} {Y0}v4" for d in range(0, 181, 45))
           + "".join(f"M{X0} {py(w / 2):.1f}h-4" for w in range(5)) + f'" fill="none" stroke="{INK}"/>')
for d in range(0, 181, 45):
    text(px(d), Y0 + 18, f"{d}°")
for w in range(5):
    text(X0 - 8, py(w / 2) + 4, f"{w / 2:.1f}", "end")
text((X0 + X1) / 2, Y0 + 40, "angle between spin and electron, θ")
text(0, 0, "relative number of electrons, W", extra=f' transform="translate(392 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
speed = lambda t: sqrt(1 - (0.510999 / (t + 0.510999)) ** 2)
for a, colour, dash in ((0, INK, "3 3"), (0.6 * speed(0.10), BLUE, "8 4"), (speed(0.31788), RED, "")):
    pts = " ".join(f"{px(d):.1f},{py(1 - a * cos(radians(d))):.1f}" for d in range(0, 181, 6))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="2.2"{d}/>')
for y, colour, dash, s in ((48, RED, "", "P = 1, 0.318 MeV"), (66, BLUE, "8 4", "P = 0.6, 0.10 MeV"),
                           (84, INK, "3 3", "P = 0")):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{X0 + 12} {y}h28" stroke="{colour}" stroke-width="2.2"{d}/>')
    text(X0 + 46, y + 4, s, "start", colour)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
