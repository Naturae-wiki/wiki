"""Reflection and refraction at a flat interface between air (n = 1.00) and glass (n = 1.50).

Left: a ray from the air meets the glass at 50 degrees from the normal; the reflected ray leaves
at 50 degrees and the refracted ray enters at the angle given by Snell's law. Right: the angle of
refraction against the angle of incidence, for light going from air into glass (solid) and from
glass into air (dashed), which stops at the critical angle; beyond it the light is totally
reflected. The dotted diagonal is the case of equal indices.
Used by content/optics/geometrical-optics/reflection-and-refraction.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/geometrical-optics/snell-refraction-angles.py
"""
from math import asin, cos, degrees, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 300
N_AIR, N_GLASS = 1.00, 1.50
THETA_I = 50.0                      # angle of incidence of the ray on the left, degrees


def snell(theta_deg, n1, n2):
    """Angle of refraction in degrees, or None beyond the critical angle."""
    s = n1 / n2 * sin(radians(theta_deg))
    return degrees(asin(s)) if s <= 1 else None


THETA_T = snell(THETA_I, N_AIR, N_GLASS)
THETA_C = degrees(asin(N_AIR / N_GLASS))

# --- left panel: geometry, pixels ---
OX, OY, R = 170, 150, 115           # point of incidence and ray length


def ray_end(angle_deg, up, right):
    """End point of a ray of length R from (OX, OY), at angle_deg from the normal."""
    a = radians(angle_deg)
    return (round(OX + (1 if right else -1) * R * sin(a)),
            round(OY + (-1 if up else 1) * R * cos(a)))


def arc(r, a0, a1, up):
    """Arc of radius r around the point of incidence, from a0 to a1 (degrees from the normal,
    negative = left of the normal), in the upper or lower half."""
    pts = []
    for k in range(13):
        a = radians(a0 + (a1 - a0) * k / 12)
        pts.append(f"{round(OX + r * sin(a))},{round(OY + (-1 if up else 1) * r * cos(a))}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}"/>'


def arrow_mid(x0, y0, x1, y1, color):
    """Small arrowhead at the middle of a segment, pointing from (x0, y0) to (x1, y1)."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    L = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / L, dy / L
    p1 = (round(mx - 9 * ux + 5 * uy), round(my - 9 * uy - 5 * ux))
    p2 = (round(mx - 9 * ux - 5 * uy), round(my - 9 * uy + 5 * ux))
    return (f'<polygon points="{round(mx)},{round(my)} {p1[0]},{p1[1]} {p2[0]},{p2[1]}" '
            f'fill="{color}"/>')


def it(s):
    """Symbols are written upright: cairosvg misplaces tspans in anchored text."""
    return s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# glass block and interface
out.append(f'<rect x="20" y="{OY}" width="300" height="125" fill="{BLUE}" fill-opacity="0.10"/>')
out.append(f'<path d="M20 {OY}H320" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<path d="M{OX} 25V275" stroke="{INK}" stroke-dasharray="4 4"/>')
xi, yi = ray_end(THETA_I, True, False)
xr, yr = ray_end(THETA_I, True, True)
xt, yt = ray_end(THETA_T, False, True)
out.append(f'<path d="M{xi} {yi}L{OX} {OY}" stroke="{INK}" stroke-width="2"/>')
out.append(f'<path d="M{OX} {OY}L{xr} {yr}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
out.append(f'<path d="M{OX} {OY}L{xt} {yt}" stroke="{BLUE}" stroke-width="2"/>')
out.append(arrow_mid(xi, yi, OX, OY, INK))
out.append(arrow_mid(OX, OY, xr, yr, RED))
out.append(arrow_mid(OX, OY, xt, yt, BLUE))
out.append(arc(38, -THETA_I, 0, True))
out.append(arc(46, 0, THETA_I, True))
out.append(arc(44, 0, THETA_T, False))
out.append(f'<text x="{OX - 6}" y="{OY - 95}" text-anchor="end">{it("θ")}₁ = {THETA_I:.0f}°</text>')
out.append(f'<text x="{OX + 6}" y="{OY - 95}" fill="{RED}">{it("θ")}ᵣ = {THETA_I:.0f}°</text>')
out.append(f'<text x="{OX + 30}" y="{OY + 62}" fill="{BLUE}">{it("θ")}₂ = {THETA_T:.1f}°</text>')
out.append(f'<text x="28" y="{OY - 10}">air, {it("n")}₁ = {N_AIR:.2f}</text>')
out.append(f'<text x="28" y="{OY + 20}">glass, {it("n")}₂ = {N_GLASS:.2f}</text>')
out.append(f'<text x="{xi - 4}" y="{yi - 6}">incident</text>')
out.append(f'<text x="{xr - 50}" y="{yr - 6}" fill="{RED}">reflected</text>')
out.append(f'<text x="{xt - 30}" y="{yt + 16}" fill="{BLUE}">refracted</text>')
out.append(f'<text x="{OX + 4}" y="20">normal</text>')

# --- right panel: angle of refraction vs angle of incidence ---
X0, X1, Y0, Y1 = 410, 650, 250, 30


def px(a):
    return round(X0 + a / 90 * (X1 - X0))


def py(a):
    return round(Y0 - a / 90 * (Y0 - Y1))


out.append(f'<rect x="{px(THETA_C)}" y="{Y1}" width="{px(90) - px(THETA_C)}" height="{Y0 - Y1}" '
           f'fill="{OCHRE}" fill-opacity="0.15"/>')
ticks = "".join(f"M{px(a)} {Y0}v4M{X0} {py(a)}h-4" for a in range(0, 91, 30))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{px(0)} {py(0)}L{px(90)} {py(90)}" stroke="{INK}" stroke-dasharray="2 3"/>')
a_g = " ".join(f"{px(a)},{py(snell(a, N_AIR, N_GLASS))}" for a in range(0, 91, 2))
out.append(f'<polyline points="{a_g}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
g_a = [a / 4 for a in range(0, int(THETA_C * 4) + 1)] + [THETA_C]
g_a = " ".join(f"{px(a)},{py(snell(a, N_GLASS, N_AIR))}" for a in g_a)
out.append(f'<polyline points="{g_a}" fill="none" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="7 4"/>')
out.append(f'<circle cx="{px(THETA_C)}" cy="{py(90)}" r="4" fill="{RED}"/>')
out.append(f'<path d="M{px(THETA_C)} {py(90)}V{Y0}" stroke="{RED}" stroke-dasharray="2 3"/>')
out.append(f'<circle cx="{px(THETA_I)}" cy="{py(THETA_T)}" r="4" fill="{BLUE}"/>')
out.append('<g text-anchor="middle">')
for a in range(0, 91, 30):
    out.append(f'<text x="{px(a)}" y="{Y0 + 17}">{a}°</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">angle of incidence {it("θ")}₁</text>')
out.append(f'<text transform="translate({X0 - 40} {(Y0 + Y1) // 2}) rotate(-90)">'
           f'angle of refraction {it("θ")}₂</text>')
out.append(f'<text x="{px(THETA_C)}" y="{Y1 - 8}" fill="{RED}">{it("θ")}c = {THETA_C:.1f}°</text>')
out.append(f'<text x="{(px(THETA_C) + px(90)) // 2 + 8}" y="{py(84)}">total internal</text>')
out.append(f'<text x="{(px(THETA_C) + px(90)) // 2 + 8}" y="{py(84) + 15}">reflection</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for a in range(0, 91, 30):
    out.append(f'<text x="{X0 - 7}" y="{py(a) + 4}">{a}°</text>')
out.append("</g>")
out.append(f'<text x="{px(52)}" y="{py(19)}" fill="{BLUE}">air → glass</text>')
out.append(f'<text x="{px(6)}" y="{py(52)}" fill="{RED}">glass → air</text>')
out.append(f'<text x="{px(64)}" y="{py(60)}" font-size="10">equal indices</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
