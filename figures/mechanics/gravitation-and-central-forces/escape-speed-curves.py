"""Speed against distance for bodies launched from the Earth at four speeds.
Used by content/mechanics/gravitation-and-central-forces/escape-velocity.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/gravitation-and-central-forces/escape-speed-curves.py
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 370


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, color=INK, anchor="start", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash="", fill="none", close=False):
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
    style = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

GM, R = 3.986e5, 6371       # km^3/s^2 and km
V_ESC = sqrt(2 * GM / R)
# launch speed (km/s), colour, dash pattern
SHOTS = [(8, OCHRE, "2 4"), (10, GREEN, "8 4"), (V_ESC, RED, ""), (12, BLUE, "10 3 2 3")]


def px(q):
    """Distance in Earth radii, 1 to 12 -> pixel column."""
    return 62 + (q - 1) / 11 * 560


def py(v):
    return 312 - v / 13 * 290


out.append(line([(px(1), py(13)), (px(1), py(0)), (px(12), py(0))], width=1))
for q in range(1, 13):
    out.append(line([(px(q), 312), (px(q), 317)], width=1) + text(px(q), 331, q, anchor="middle"))
for v in range(0, 13, 2):
    out.append(line([(px(1), py(v)), (px(1) - 5, py(v))], width=1) + text(px(1) - 9, py(v) + 4, v, anchor="end"))
out.append(text(px(6.5), 355, f"distance from the Earth's centre, {it('r')} / {it('R')}", anchor="middle"))
out.append(f'<text transform="translate(20 167) rotate(-90)" text-anchor="middle" fill="{INK}">speed (km/s)</text>')
for v0, color, dash in SHOTS:
    c = v0 * v0 - V_ESC**2          # v^2 at infinity (negative if bound)
    q_max = min(12, V_ESC**2 / -c) if c < -1e-6 else 12
    # equal steps in v resolve the steep end; q = V_ESC^2 / (v^2 - c)
    v_end = sqrt(max(0, c + V_ESC**2 / q_max))
    vs = [v0 + (v_end - v0) * i / 40 for i in range(41)]
    out.append(line([(px(V_ESC**2 / (v * v - c)), py(v)) for v in vs], color, 2.2, dash))
    if q_max < 12:
        out.append(f'<circle cx="{px(q_max):.1f}" cy="{py(0):.1f}" r="5" fill="{color}"/>')
v_inf = sqrt(144 - V_ESC**2)
out.append(line([(px(1), py(v_inf)), (px(12), py(v_inf))], BLUE, 1, "3 4"))
out.append(text(px(3.6), py(v_inf) + 15, "4.34 km/s left at infinity", BLUE))
out.append(text(px(3.3), py(8.3), "launched at 12 km/s: escapes with speed to spare", BLUE))
out.append(text(px(6.3), py(4.85), "11.19 km/s: slows towards zero, never stops", RED))
out.append(text(px(5.15), py(0.45), "10 km/s: turns back at 4.98", GREEN))
out.append(text(px(2.2), py(0.45), "8 km/s: at 2.05", OCHRE))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
