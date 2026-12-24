"""Field lines of a charge given a short push, and the angular pattern of the radiation.

Left: a charge at rest until t = 0 is accelerated for a time DT to 0.2 c and then coasts. At time T the
lines are radial from the start outside r = cT, radial from the present position (with relativistic
crowding) inside the inner circle, and joined by straight pieces between. Right: sin^2(theta) as a
polar curve, for a non-relativistic charge.
Used by content/electromagnetism/radiation/larmor-formula.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/radiation/kinked-field-and-pattern.py
"""
from math import atan2, cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 340
CX, CY = 165, 180                             # start of the charge, pixels
BETA, T, DT, REACH = 0.2, 105.0, 16.0, 150.0  # speed / c; times as c t in pixels; end of the lines
GAMMA = 1 / sqrt(1 - BETA**2)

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


# --- Left: kinked lines ---
now = BETA * (T - DT / 2)                     # present position; mean speed BETA/2 during the push
mid, rin = BETA * DT / 2, T - DT              # centre and radius of the inner circle (end of the push)
paths = []
for k in range(16):
    th = 2 * pi * (k + 0.5) / 16
    al = atan2(GAMMA * sin(th), cos(th))      # direction of the same line around the moving charge
    b = (now - mid) * cos(al)                 # where the ray from `now` meets the inner circle
    s = -b + sqrt(b * b - (now - mid) ** 2 + rin**2)
    pts = [(now + 7 * cos(al), 7 * sin(al)), (now + s * cos(al), s * sin(al)),
           (T * cos(th), T * sin(th)), (REACH * cos(th), REACH * sin(th))]
    paths.append("M" + "L".join(f"{CX + x:.1f} {CY - y:.1f}" for x, y in pts))
out.append(f'<path d="{"".join(paths)}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-linejoin="round"/>')
out.append(f'<g fill="none" stroke="{INK}" stroke-dasharray="4 4"><circle cx="{CX}" cy="{CY}" r="{T:.0f}"/>'
           f'<circle cx="{CX + mid:.1f}" cy="{CY}" r="{rin:.0f}"/></g>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="3.5" fill="none" stroke="{INK}"/>'
           f'<circle cx="{CX + now:.1f}" cy="{CY}" r="6" fill="{RED}"/>')
text(CX, 18, "field lines after a short push")

# --- Right: pattern sin^2(theta), acceleration to the right ---
PX, PY, S = 530, 180, 120
curve = " ".join(f"{PX + S * sin(t) ** 2 * cos(t):.1f},{PY - S * sin(t) ** 2 * sin(t):.1f}"
                 for t in (radians(3 * i) for i in range(121)))
out.append(f'<polygon points="{curve}" fill="{GREEN}" fill-opacity=".15" stroke="{GREEN}" stroke-width="2.4"/>')
arrow(PX, PY, PX + 95, PY, RED)
text(PX + 108, PY + 5, "a", "middle", RED)
out.append(f'<circle cx="{PX}" cy="{PY}" r="6" fill="{RED}"/>')
th = radians(50)
r = S * sin(th) ** 2
out.append(f'<path d="M{PX} {PY}L{PX + 135 * cos(th):.1f} {PY - 135 * sin(th):.1f}" stroke="{INK}" stroke-dasharray="3 4"/>'
           f'<circle cx="{PX + r * cos(th):.1f}" cy="{PY - r * sin(th):.1f}" r="4" fill="{INK}"/>'
           f'<path d="M{PX + 34} {PY}A34 34 0 0 0 {PX + 34 * cos(th):.1f} {PY - 34 * sin(th):.1f}" fill="none" stroke="{INK}"/>')
text(PX + 45, PY - 14, "θ")
text(PX + 135 * cos(th) + 6, PY - 135 * sin(th) + 2, "observer", "start")
text(PX - 12, PY + S + 20, "most at 90°")
text(PX - 100, PY + 5, "none along a")
text(PX, 18, "power per unit solid angle")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
