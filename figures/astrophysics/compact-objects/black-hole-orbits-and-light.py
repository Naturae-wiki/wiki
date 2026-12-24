"""Orbits and light near a non-rotating black hole (Schwarzschild metric).

Left: effective potential V = (1 - rs/r)(1 + L^2/(c^2 r^2)), in units of c^2, for three angular momenta L; a circle
marks the stable circular orbit, which for L^2 = 3 c^2 rs^2 merges with the unstable one at r = 3 rs.
Right: parallel light rays, integrated from u'' = (3/2) rs u^2 - u (u = 1/r, derivative with respect to angle).
Used by content/astrophysics/compact-objects/astrophysical-black-holes.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/compact-objects/black-hole-orbits-and-light.py
"""
from math import cos, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, TOP, BOT = 660, 330, 34, 270
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<clipPath id="f"><rect x="372" y="34" width="280" height="272"/></clipPath>']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


# --- Left: effective potential, lengths in rs, L in c rs ---
V0, V1, R1 = 0.84, 1.08, 12


def px(r):
    return 62 + r / R1 * 262


def py(v):
    return BOT - (v - V0) / (V1 - V0) * (BOT - TOP)


def pot(r, l2):
    return (1 - 1 / r) * (1 + l2 / r**2)


out.append(f'<path d="M62 {TOP}V{BOT}H{px(R1)}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M62 {py(1):.1f}H{px(R1)}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 4"/>')
for v in (0.85, 0.9, 0.95, 1, 1.05):
    out.append(f'<path d="M62 {py(v):.1f}h-5" stroke="{INK}"/>')
    text(54, py(v) + 5, f"{v:.2f}", "end")
for r in range(0, 13, 3):
    out.append(f'<path d="M{px(r):.1f} {BOT}v5" stroke="{INK}"/>')
    text(px(r), BOT + 20, r)
for l2, color, dash in ((4.4, BLUE, "8 4"), (3, RED, ""), (1.5, GREEN, "2 4")):
    pts = [(1 + i * 0.125, pot(1 + i * 0.125, l2)) for i in range(1, 89)]
    pts = [(r, v) for r, v in pts if V0 <= v <= V1]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(f"{px(r):.1f},{py(v):.1f}" for r, v in pts)}" fill="none" '
               f'stroke="{color}" stroke-width="2.2"{d}/>')
    if l2 >= 3:
        r = l2 * (1 + sqrt(1 - 3 / l2))
        out.append(f'<circle cx="{px(r):.1f}" cy="{py(pot(r, l2)):.1f}" r="5" fill="{color}"/>')
        print(f"L^2 = {l2}: stable orbit at {r:.2f} rs, V = {pot(r, l2):.4f}")
text(px(2.7), py(1.055), "large L", "start", BLUE)
text(px(2.2), py(0.871), "last stable", "start", RED)
text(px(8.6), py(0.876), "small L", "start", GREEN)
text(px(6), BOT + 42, "distance r / Schwarzschild radius")
text(0, 0, "effective potential / c²", extra=f' transform="translate(14 {(TOP + BOT) / 2:.0f}) rotate(-90)"')

# --- Right: light rays, coming from the left ---
CX, CY, S = 512, 170, 19.0


def ray(b):
    """Path of a ray with impact parameter b (in rs), as points (x, y); stops at the horizon or far away."""
    u, w, phi, h = 1e-3, 1 / b, 0.0, 0.004
    pts = []
    n = 0
    while u < 1 and u > 9e-4 and phi < 12:
        def f(uu):
            return 1.5 * uu * uu - uu
        k1u, k1w = w, f(u)
        k2u, k2w = w + h / 2 * k1w, f(u + h / 2 * k1u)
        k3u, k3w = w + h / 2 * k2w, f(u + h / 2 * k2u)
        k4u, k4w = w + h * k3w, f(u + h * k3u)
        u += h / 6 * (k1u + 2 * k2u + 2 * k3u + k4u)
        w += h / 6 * (k1w + 2 * k2w + 2 * k3w + k4w)
        phi += h
        n += 1
        if u > 0.08 and n % 24 == 0:
            pts.append((-cos(phi) / u, sin(phi) / u))
    return pts, u >= 1


out.append('<g clip-path="url(#f)" fill="none">')
for b in (0.8, 1.7, 2.4, 2.75, 3.4, 4.5, 5.8):
    pts, captured = ray(b)
    style = f'stroke="{RED}" stroke-dasharray="5 3"' if captured else f'stroke="{BLUE}"'
    for sign in (1, -1):
        line = f"370,{CY - sign * b * S:.1f} " + " ".join(f"{CX + x * S:.1f},{CY - sign * y * S:.1f}" for x, y in pts)
        out.append(f'<polyline points="{line}" {style} stroke-width="1.5"/>')
    print("b =", b, "captured" if captured else "escapes")
out.append(f'<circle cx="{CX}" cy="{CY}" r="{1.5 * S}" stroke="{INK}" stroke-dasharray="2 3"/></g>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="{S}"/>')
text(CX, 22, "parallel light rays from the left")
text(CX - 70, H - 6, "dashed: captured", color=RED)
text(CX + 70, H - 6, "solid: escape", color=BLUE)
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
