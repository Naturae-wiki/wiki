"""Reflection and refraction at a dielectric surface, and the reflectance from the Fresnel equations.

Left: incident, reflected and refracted waves for air to glass (index 1.50) at 50 degrees, to scale in
angle, with the s and p directions of the electric field. Right: R_s and R_p against the angle of
incidence, air to glass and glass to air, with the Brewster angles and the critical angle.
Used by content/electromagnetism/electromagnetic-waves/fresnel-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electromagnetic-waves/fresnel-reflectance.py
"""
from cmath import sqrt as csqrt
from math import asin, atan, atan2, cos, degrees, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 720, 340
N = 1.5
X0, X1, Y0, Y1 = 330, 700, 285, 30            # right plot, pixels


def reflectance(n1, n2, deg):
    """(R_s, R_p) at the angle of incidence deg, from medium n1 to medium n2."""
    a = radians(deg)
    c1, c2 = cos(a), csqrt(1 - (n1 * sin(a) / n2) ** 2)
    rs = (n1 * c1 - n2 * c2) / (n1 * c1 + n2 * c2)
    rp = (n2 * c1 - n1 * c2) / (n2 * c1 + n1 * c2)
    return abs(rs) ** 2, abs(rp) ** 2


def px(deg):
    return X0 + deg / 90 * (X1 - X0)


def py(r):
    return Y0 - r * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def arrow(x1, y1, x2, y2, color=INK, w=2.2, s=9):
    a = atan2(y2 - y1, x2 - x1)
    p = [(x2, y2)] + [(x2 - s * cos(a + k), y2 - s * sin(a + k)) for k in (0.42, -0.42)]
    out.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2 - s * .8 * cos(a):.1f} {y2 - s * .8 * sin(a):.1f}" '
               f'stroke="{color}" stroke-width="{w}"/><polygon points="'
               + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{color}"/>')


# --- Left: geometry ---
XC, YC, LEN, T1 = 145, 165, 130, radians(50)
T2 = asin(sin(T1) / N)
out.append(f'<rect x="15" y="{YC}" width="260" height="130" fill="{INK}" fill-opacity=".09"/>'
           f'<path d="M15 {YC}H275" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M{XC} 45V290" stroke="{INK}" stroke-dasharray="2 4"/>')
rays = [((XC - LEN * sin(T1), YC - LEN * cos(T1)), (XC, YC), "incident"),
        ((XC, YC), (XC + LEN * sin(T1), YC - LEN * cos(T1)), "reflected"),
        ((XC, YC), (XC + LEN * sin(T2), YC + LEN * cos(T2)), "refracted")]
for (xa, ya), (xb, yb), name in rays:
    arrow(xa, ya, xb, yb, BLUE, 2.6, 10)
    ux, uy = (xb - xa) / LEN, (yb - ya) / LEN
    f = 0.36 if name == "incident" else 0.62
    xm, ym = xa + f * (xb - xa), ya + f * (yb - ya)
    out.append(f'<circle cx="{xm:.1f}" cy="{ym:.1f}" r="4" fill="{RED}"/>')
    xm, ym = xm + 22 * ux, ym + 22 * uy
    for s in (1, -1):
        arrow(xm, ym, xm - s * 15 * uy, ym + s * 15 * ux, GREEN, 2, 6)
text(45, 66, "incident", "middle", BLUE)
text(243, 66, "reflected", "middle", BLUE)
text(246, 266, "refracted", "middle", BLUE)
for r, a, below in ((42, T1, False), (42, -T1, False), (52, T2, True)):
    sg = 1 if below else -1
    out.append(f'<path d="M{XC} {YC + sg * r}A{r} {r} 0 0 {1 if (a < 0) else 0} '
               f'{XC + (abs(a) / a) * sg * r * sin(abs(a)):.1f} {YC + sg * r * cos(a):.1f}" '
               f'fill="none" stroke="{INK}"/>')
text(XC - 22, YC - 48, "θ₁")
text(XC + 22, YC - 48, "θ₁")
text(XC + 14, YC + 70, "θ₂")
text(24, YC - 8, "n₁ = 1", "start")
text(24, YC + 20, "n₂ = 1.50", "start")
out.append(f'<circle cx="28" cy="313" r="4" fill="{RED}"/>')
text(38, 318, "E for s", "start", RED)
arrow(130, 313, 142, 313, GREEN, 2, 6)
arrow(130, 313, 118, 313, GREEN, 2, 6)
text(150, 318, "E for p", "start", GREEN)

# --- Right: reflectance ---
ticks = "".join(f"M{px(d):.1f} {Y0}v5" for d in range(0, 91, 15))
ticks += "".join(f"M{X0} {py(k / 5):.1f}h-5" for k in range(6))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for d in range(0, 91, 15):
    text(px(d), Y0 + 20, f"{d}°")
for k in range(6):
    text(X0 - 9, py(k / 5) + 4, f"{k / 5:.1f}", "end")
text((X0 + X1) / 2, Y0 + 42, "angle of incidence θ₁")
text(X0 + 8, Y1 - 12, "reflectance R", "start")
crit = degrees(asin(1 / N))
for n1, n2, w in ((1, N, 2.8), (N, 1, 1.3)):
    top = 90 if n1 < n2 else crit
    for pol, color, dash in ((0, RED, ""), (1, GREEN, ' stroke-dasharray="7 4"')):
        pts = [top * (1 - (1 - i / 50) ** 2) for i in range(51)]
        out.append('<polyline points="' + " ".join(
            f"{px(a):.1f},{py(reflectance(n1, n2, min(a, 89.999))[pol]):.1f}" for a in pts)
            + f'" fill="none" stroke="{color}" stroke-width="{w}"{dash}/>')
out.append(f'<path d="M{px(crit):.1f} {py(1):.1f}H{X1}" stroke="{INK}" stroke-width="1.3"/>')
for b in (degrees(atan(N)), degrees(atan(1 / N))):
    out.append(f'<circle cx="{px(b):.1f}" cy="{Y0}" r="4" fill="{GREEN}"/>')
text(px(56.3), Y0 - 9, "56.3°")
out.append(f'<path d="M{px(33.7):.1f} {Y0}L{px(25):.1f} {py(0.12):.1f}" stroke="{INK}" stroke-width=".8"/>')
text(px(25), py(0.12) - 5, "33.7°", "end")
text(px(crit) + 8, py(0.93), "total reflection from", "start")
text(px(crit) + 8, py(0.93) + 17, f"{crit:.1f}° (glass to air)", "start")
text(px(22), py(0.42), "glass to air")
text(px(60), py(0.42), "air to glass")
text(px(64.5), py(0.27), "s", "middle", RED)
text(px(78), py(0.08), "p", "middle", GREEN)
text(px(36), py(0.27), "s", "end", RED)
text(px(crit) + 6, py(0.27), "p", "start", GREEN)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
