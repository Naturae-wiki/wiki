"""An Alfven wave on a field line, and the phase speeds of the three ideal MHD waves.

Left: snapshot of a shear Alfven wave travelling to the right along a field line, with the fluid
velocity (solid arrows) and the magnetic tension force (dashed arrows) computed from the
displacement xi = a cos(kz - wt): velocity ~ sin(kz - wt), tension ~ -cos(kz - wt).
Right: polar plot of phase speed against the angle to the field, for sound speed 0.6 v_A, from
v^4 - v^2 (c_s^2 + v_A^2) + c_s^2 v_A^2 cos^2(theta) = 0 and v = v_A |cos(theta)|.
Used by content/plasma-physics/magnetohydrodynamics/alfven-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
CS = 0.6


def poly(pts, color, width=2.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return ('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            + f'" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def arrow(x0, y0, x1, y1, color, dash=""):
    n = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
    u, v = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - 8 * u, y1 - 8 * v
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.1f} {y0:.1f}L{bx:.1f} {by:.1f}" stroke="{color}" stroke-width="2"{d}/>'
            f'<path d="M{x1:.1f} {y1:.1f}L{bx - 4 * v:.1f} {by + 4 * u:.1f}L{bx + 4 * v:.1f} '
            f'{by - 4 * u:.1f}z" fill="{color}"/>')


def text(x, y, s, anchor="start", color=INK):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: snapshot ---
X0, LEN, YM, A = 25, 310, 175, 42


def pt(p):
    """Phase kz (0 to 4 pi drawn) -> pixels."""
    return X0 + p / (3.5 * pi) * LEN, YM - A * cos(p)


o.append(f'<path d="M{X0} {YM}H{X0 + LEN}" stroke="{INK}" stroke-dasharray="2 4"/>')
o.append(poly([pt(3.5 * pi * i / 90) for i in range(91)], INK, 2.6))
for i in range(1, 7):                    # tension, largest at the crests
    x, y = pt(i * pi / 2) if i % 2 == 0 else (None, None)
    if x:
        o.append(arrow(x, y, x, y + 34 * cos(i * pi / 2), BLUE, "4 3"))
for i in (1, 3, 5):                      # velocity, largest at the zero crossings
    x, y = pt(i * pi / 2)
    o.append(arrow(x, y, x, y - 44 * sin(i * pi / 2), RED))
o.append(arrow(110, 60, 230, 60, INK) + text(170, 48, "wave travels along B", "middle"))
o.append(f'<path d="M40 268h30" stroke="{RED}" stroke-width="2"/>' + text(78, 272, "fluid velocity", color=RED))
o.append(f'<path d="M40 292h30" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 3"/>'
         + text(78, 296, "magnetic tension force", color=BLUE))
# --- right: polar plot ---
CX, CY, S = 505, 160, 94                # S pixels per v_A


def speeds(th):
    s = 1 + CS ** 2
    d = sqrt(s * s - 4 * CS ** 2 * cos(th) ** 2)
    return sqrt((s + d) / 2), abs(cos(th)), sqrt(max(0, (s - d) / 2))


for j, (color, dash) in enumerate(((GREEN, "8 3"), (INK, ""), (BLUE, "2 3"))):
    pts = []
    for i in range(97):
        th = 2 * pi * i / 96
        v = speeds(th)[j]
        pts.append((CX + S * v * cos(th), CY - S * v * sin(th)))
    o.append(poly(pts, color, 2.2, dash))
o.append(arrow(CX, CY, CX + 135, CY, RED) + text(CX + 137, CY + 18, "B", "end", RED))
o.append(text(CX, 30, "fast", "middle", GREEN))
o.append(text(CX, 298, "Alfvén (solid), slow (dotted)", "middle"))
o.append(text(CX, 319, "distance from centre = phase speed", "middle"))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
