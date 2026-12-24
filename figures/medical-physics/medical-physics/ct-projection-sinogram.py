"""One CT projection of a simple phantom, and the sinogram traced by an off-centre insert.

Phantom: a water disc of radius 10 cm with a cortical-bone insert of radius 1.5 cm centred at
(4 cm, 3 cm). Linear attenuation coefficients at 60 keV from the NIST tables (mu/rho times
density): water 0.2059 /cm, cortical bone 0.3148 * 1.92 = 0.604 /cm.
A ray at angle theta has signed distance s = x cos(theta) + y sin(theta) from the centre and
measures p = -ln(I/I0) = integral of mu along the ray (sum of mu times chord length).
Left: rays at theta = 90 deg (horizontal) and the projection p(s) they give.
Right: sinogram, s against theta: the insert's centre traces s = 4 cos(theta) + 3 sin(theta).
Used by content/medical-physics/medical-physics/x-ray-imaging-and-ct.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/medical-physics/medical-physics/ct-projection-sinogram.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
MU_W, MU_B = 0.2059, 0.3148 * 1.92       # 1/cm at 60 keV
R_W, R_B, XB, YB = 10.0, 1.5, 4.0, 3.0  # cm
W, H = 680, 330
CX, CY, SC = 150, 165, 10               # left: phantom centre (px) and pixels per cm
P_X0, P_SC = 290, 14                    # left: projection baseline column, pixels per unit of p
S_X0, S_X1 = 440, 650                   # right: theta 0..180 deg


def chord(s, r, s0=0.0):
    """Length of the chord at distance s through a disc of radius r whose centre projects to s0."""
    d = s - s0
    return 2 * sqrt(r * r - d * d) if abs(d) < r else 0.0


def proj(s, theta):
    """Line integral of mu at (s, theta)."""
    sb = XB * cos(theta) + YB * sin(theta)
    return MU_W * chord(s, R_W) + (MU_B - MU_W) * chord(s, R_B, sb)


def ys(s):
    """Vertical pixel row of distance s (cm), shared by both panels; +s is up."""
    return round(CY - s * SC)


def tx(theta_deg):
    return round(S_X0 + theta_deg / 180 * (S_X1 - S_X0))


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}" stroke-linejoin="round">']
# Left: phantom
out.append(f'<circle cx="{CX}" cy="{CY}" r="{round(R_W * SC)}" fill="#dde6ec" stroke="{BLUE}" '
           f'stroke-width="1.5"/>')
out.append(f'<circle cx="{CX + round(XB * SC)}" cy="{ys(YB)}" r="{round(R_B * SC)}" '
           f'fill="#e9d3cd" stroke="{RED}" stroke-width="2"/>')
# rays at theta = 90 deg: horizontal, from the source (left) to the detector (right)
rays = "".join(f"M40 {ys(s)}H262" for s in range(-8, 9, 2))
out.append(f'<path d="{rays}" stroke="{OCHRE}" stroke-dasharray="4 3"/>')
# detector and projection axes
out.append(f'<path d="M{P_X0 - 18} {ys(11)}V{ys(-11)}" stroke-width="3"/>')
out.append(f'<path d="M{P_X0} {ys(11)}V{ys(-11)}"/>')
ticks = "".join(f"M{P_X0 + p * P_SC} {ys(-11)}v4" for p in range(0, 7, 2))
out.append(f'<path d="{ticks}"/>')
th = radians(90)
pts = " ".join(f"{P_X0 + proj(s / 10, th) * P_SC:.0f},{ys(s / 10)}" for s in range(-105, 106))
out.append(f'<polyline points="{pts}" stroke="{INK}" stroke-width="2"/>')
# Right: sinogram axes
out.append(f'<path d="M{S_X0} {ys(11)}V{ys(-11)}H{S_X1}"/>')
ticks = "".join(f"M{tx(t)} {ys(-11)}v4" for t in range(0, 181, 45))
ticks += "".join(f"M{S_X0} {ys(s)}h-4" for s in range(-10, 11, 5))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{S_X0} {ys(R_W)}H{S_X1}M{S_X0} {ys(-R_W)}H{S_X1}" stroke="{BLUE}" '
           f'stroke-width="1.5"/>')
band_hi = " ".join(f"{tx(t)},{ys(XB * cos(radians(t)) + YB * sin(radians(t)) + R_B)}"
                   for t in range(0, 181, 3))
band_lo = " ".join(f"{tx(t)},{ys(XB * cos(radians(t)) + YB * sin(radians(t)) - R_B)}"
                   for t in range(180, -1, -3))
out.append(f'<polygon points="{band_hi} {band_lo}" fill="#e9d3cd" stroke="none"/>')
mid = " ".join(f"{tx(t)},{ys(XB * cos(radians(t)) + YB * sin(radians(t)))}"
               for t in range(0, 181, 3))
out.append(f'<polyline points="{mid}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{tx(90)} {ys(11)}V{ys(-11)}" stroke="{OCHRE}" stroke-dasharray="4 3"/>')
out.append("</g>")
out.append(f'<circle cx="{tx(90)}" cy="{ys(YB)}" r="4" fill="{INK}"/>')
# labels
out.append('<g text-anchor="middle">')
out.append(f'<text x="{CX}" y="22" font-weight="bold">projection at θ = 90°</text>')
out.append(f'<text x="{CX}" y="{ys(-1.5)}">water</text>')
out.append(f'<text x="{CX + round(XB * SC)}" y="{ys(YB + R_B) - 6}" fill="{RED}">bone</text>')
out.append(f'<text x="{P_X0 - 18}" y="{ys(11) - 8}">detector</text>')
out.append(f'<text x="70" y="{ys(11) - 8}">X-rays →</text>')
for p in range(0, 7, 2):
    out.append(f'<text x="{P_X0 + p * P_SC}" y="{ys(-11) + 17}">{p}</text>')
out.append(f'<text x="{P_X0 + 45}" y="{ys(-11) + 32}">p = −ln(I/I₀)</text>')
out.append(f'<text x="{(S_X0 + S_X1) // 2}" y="22" font-weight="bold">sinogram</text>')
for t in range(0, 181, 45):
    out.append(f'<text x="{tx(t)}" y="{ys(-11) + 17}">{t}°</text>')
out.append(f'<text x="{(S_X0 + S_X1) // 2}" y="{ys(-11) + 32}">projection angle θ</text>')
out.append(f'<text transform="translate({S_X0 - 34} {CY}) rotate(-90)">ray position s (cm)'
           f'</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for s in range(-10, 11, 5):
    out.append(f'<text x="{S_X0 - 7}" y="{ys(s) + 4}">{str(s).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{S_X1}" y="{ys(R_W) - 5}" fill="{BLUE}" text-anchor="end">edge of '
           f'water disc</text>')
out.append(f'<text x="{tx(150)}" y="{ys(1.0)}" fill="{RED}" text-anchor="middle">bone '
           f'insert</text>')
out.append(f'<text x="{P_X0 + round(proj(YB, th) * P_SC) + 4}" y="{ys(YB) + 4}" font-size="11">'
           f'{proj(YB, th):.2f}</text>')
out.append(f'<text x="{P_X0 + round(proj(0, th) * P_SC) + 4}" y="{ys(0) + 4}" font-size="11">'
           f'{proj(0, th):.2f}</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
