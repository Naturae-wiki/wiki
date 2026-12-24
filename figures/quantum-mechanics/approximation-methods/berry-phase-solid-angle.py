"""Berry phase of a spin one-half whose field direction goes once around a cone.

Left: the unit sphere of field directions, the loop at polar angle theta = 60 degrees and the cap of
solid angle Omega = 2 pi (1 - cos theta) = pi that it encloses. Right: Berry phase of the two spin
states against theta; lines are -Omega/2 and +Omega/2, circles and squares are the phases of the
discrete product of overlaps around the loop, computed from numerically diagonalized Hamiltonians.
Used by content/quantum-mechanics/approximation-methods/berry-phase.md.

Writes a small hand-built SVG next to this script.
Run: python figures/quantum-mechanics/approximation-methods/berry-phase-solid-angle.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 720, 330
CX, CY, R, TILT = 165, 175, 120, np.radians(20)    # sphere on screen, seen from 20 degrees above


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def proj(theta, phi):
    """Point on the sphere -> pixel, viewer in the direction phi = -90 degrees, raised by TILT."""
    x, y, z = np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)
    return CX + R * x, CY - R * (z * np.cos(TILT) + y * np.sin(TILT))


def berry(theta, state, steps=400):
    """Gauge-invariant discrete Berry phase -arg prod <u_k|u_{k+1}>; state 0 is lower, 1 is upper."""
    vecs = []
    for phi in 2 * np.pi * np.arange(steps) / steps:
        off = np.sin(theta) * np.exp(-1j * phi)
        ham = np.array([[np.cos(theta), off], [np.conj(off), -np.cos(theta)]])
        vecs.append(np.linalg.eigh(ham)[1][:, state])
    prod = 1.0
    for a, b in zip(vecs, vecs[1:] + vecs[:1]):
        prod *= np.vdot(a, b)
    return -np.angle(prod)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="DejaVu Sans, Verdana, sans-serif">']
TH = np.pi / 3
phi = np.linspace(0, 2 * np.pi, 73)
lx, ly = proj(TH, phi)
# visible outline of the cap: an arc of the sphere's outline, closed by the front part of the loop,
# which meets the outline at the azimuths where sin(phi) = cot(theta) tan(TILT)
meet = np.arcsin(np.tan(TILT) / np.tan(TH))
qx, qy = proj(TH, meet)
end = np.arctan2(CY - qy, qx - CX)
sil = np.linspace(end, np.pi - end, 40)
fx, fy = proj(TH, np.linspace(np.pi - meet, 2 * np.pi + meet, 50))
cap = " ".join(f"{a:.1f},{b:.1f}" for a, b in
               list(zip(CX + R * np.cos(sil), CY - R * np.sin(sil))) + list(zip(fx, fy)))
out.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}"/>')
loop = " ".join(f"{a:.1f},{b:.1f}" for a, b in zip(lx, ly))
out.append(f'<polygon points="{cap}" fill="{GREEN}" fill-opacity="0.2"/>')
ex, ey = proj(np.pi / 2, phi)
out.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in zip(ex, ey))
           + f'" fill="none" stroke="{INK}" stroke-width="0.7" stroke-dasharray="3 3"/>')
out.append(f'<polyline points="{loop}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
# direction arrow on the front of the loop (phi = -90 degrees), pointing to growing phi (right)
ax, ay = proj(TH, -np.pi / 2)
out.append(f'<path d="M{ax - 6:.1f} {ay - 6:.1f}l12 6l-12 6z" fill="{RED}"/>')
out.append(f'<path d="M{CX} {CY}V{CY - R * np.cos(TILT) - 35:.1f}m-4 9l4 -9l4 9" stroke="{INK}" fill="none"/>')
out.append(text(CX + 12, CY - R - 16, "z", anchor="start", size=13))
fx, fy = proj(TH, np.radians(-20))
ang = np.degrees(np.arctan2(fy - CY, fx - CX))
out.append(f'<path d="M{CX} {CY}L{fx:.1f} {fy:.1f}" stroke="{BLUE}" stroke-width="2.5"/>')
out.append(f'<path transform="translate({fx:.1f} {fy:.1f}) rotate({ang:.1f})" d="M2 0l-12 -5v10z" fill="{BLUE}"/>')
arcpts = [proj(t, np.radians(-20)) for t in np.linspace(0, TH, 9)]
out.append('<polyline points="' + " ".join(f"{CX + 0.3 * (a - CX):.1f},{CY + 0.3 * (b - CY):.1f}" for a, b in arcpts)
           + f'" fill="none" stroke="{INK}"/>')
out.append(text(CX + 26, CY - 38, "θ", size=13))
out.append(text(fx - 4, fy + 20, "B", BLUE, "start", 14))
out.append(text(CX - 45, CY - 52, "Ω", GREEN, size=16))
out.append(text(CX, CY + 60, "θ = 60°, Ω = π"))
out.append(text(CX, 18, "directions of the field", size=13))

# --- Right: phase against theta ---
X0, X1, Y0, Y1 = 400, 690, 270, 45


def px(deg):
    return X0 + deg / 180 * (X1 - X0)


def py(g):
    return (Y0 + Y1) / 2 - g / (2 * np.pi) * (Y0 - Y1) / 2


deg = np.linspace(0, 180, 46)
half = np.pi * (1 - np.cos(np.radians(deg)))
for s, colour, dash in ((-1, RED, ""), (1, BLUE, "7 4")):
    pts = " ".join(f"{px(d):.1f},{py(s * g):.1f}" for d, g in zip(deg, half))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="2.2"{d}/>')
for d in range(15, 180, 15):
    t = np.radians(d)
    want = np.pi * (1 - np.cos(t))
    up, low = berry(t, 1), berry(t, 0)
    up += 2 * np.pi * round((-want - up) / (2 * np.pi))       # same branch as the line
    low += 2 * np.pi * round((want - low) / (2 * np.pi))
    assert abs(up + want) < 1e-3 and abs(low - want) < 1e-3
    out.append(f'<circle cx="{px(d):.1f}" cy="{py(up):.1f}" r="3.8" fill="{RED}"/>')
    out.append(f'<rect x="{px(d) - 3.5:.1f}" y="{py(low) - 3.5:.1f}" width="7" height="7" fill="{BLUE}"/>')
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}M{X0} {py(0):.1f}H{X1}'
           + "".join(f"M{px(d):.1f} {Y0}v5" for d in range(0, 181, 60))
           + "".join(f"M{X0} {py(k * np.pi):.1f}h-5" for k in range(-2, 3)) + f'" fill="none" stroke="{INK}"/>')
for d in range(0, 181, 60):
    out.append(text(px(d), Y0 + 19, f"{d}°"))
for k, lab in zip(range(-2, 3), ("−2π", "−π", "0", "π", "2π")):
    out.append(text(X0 - 9, py(k * np.pi) + 4, lab, anchor="end"))
out.append(text((X0 + X1) / 2, Y0 + 42, "polar angle θ of the field"))
out.append(text((X0 + X1) / 2, 18, "Berry phase after one loop", size=13))
out.append(text(px(8), py(1.7 * np.pi), "spin against the field", BLUE, "start"))
out.append(text(px(8), py(1.7 * np.pi) + 15, "+Ω/2 (dashed, squares)", BLUE, "start"))
out.append(text(px(8), py(-1.4 * np.pi), "spin along the field", RED, "start"))
out.append(text(px(8), py(-1.4 * np.pi) + 15, "−Ω/2 (solid, circles)", RED, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
