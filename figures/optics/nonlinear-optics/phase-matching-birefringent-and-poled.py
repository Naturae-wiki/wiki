"""Two ways to phase-match second-harmonic generation.

Left: ordinary and extraordinary index of beta barium borate against vacuum wavelength, from its
Sellmeier formulas, and the extraordinary index at the angle for which the harmonic at 532 nm
has the ordinary index of the fundamental at 1064 nm. Right: harmonic intensity along the
crystal for weak conversion, by direct integration: matched, with the sign of the nonlinear
coefficient reversed at every coherence length, and unmatched.
Used by content/optics/nonlinear-optics/phase-matching.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/nonlinear-optics/phase-matching-birefringent-and-poled.py
"""
from cmath import exp
from math import asin, cos, degrees, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, YT, YB = 660, 330, 40, 280


def sellmeier(l, *terms):
    """Index from pairs (B, C), l in micrometres (Tamosauskas et al. 2018, refractiveindex.info)."""
    return sqrt(1 + sum(b * l * l / (l * l - c) for b, c in terms))


def n_o(l):
    """Ordinary index of BBO; l in micrometres."""
    return sellmeier(l, (0.90291, 0.003926), (0.83155, 0.018786), (0.76536, 60.01))


def n_e(l):
    """Principal extraordinary index of BBO."""
    return sellmeier(l, (1.151075, 0.007142), (0.21803, 0.02259), (0.656, 263))


def n_angle(l, th):
    """Extraordinary index for a wave at the angle th to the optic axis."""
    return 1 / sqrt((cos(th) / n_o(l)) ** 2 + (sin(th) / n_e(l)) ** 2)


TH = asin(sqrt((n_o(1.064) ** -2 - n_o(0.532) ** -2) / (n_e(0.532) ** -2 - n_o(0.532) ** -2)))


def px(l):
    return 62 + (l - 0.4) / 0.8 * 250


def py(n):
    return YB - (n - 1.52) / 0.18 * (YB - YT)


def qx(z):
    return 395 + z / 6 * 210


def qy(i):
    return YB - i / 16 * (YB - YT)


def poly(pts, color, dash="", w=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" '
            f'stroke-width="{w}"{d}/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none">',
       f'<path d="M{px(.4):.0f} {YT}V{YB}H{px(1.2):.0f}M{qx(0):.0f} {YT}V{YB}H{qx(6):.0f}" stroke="{INK}"/>']
ticks = "".join(f"M{px(l / 10):.1f} {YB}v5" for l in range(4, 13, 2))
ticks += "".join(f"M62 {py(n / 100):.1f}h-5" for n in range(155, 171, 5))
ticks += "".join(f"M{qx(z):.1f} {YB}v5" for z in range(7))
ticks += "".join(f"M395 {qy(i):.1f}h-5" for i in range(0, 17, 4))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
ls = [0.4 + 0.02 * i for i in range(41)]
out.append(poly([(px(l), py(n_o(l))) for l in ls], INK))
out.append(poly([(px(l), py(n_e(l))) for l in ls], BLUE, "2 3"))
out.append(poly([(px(l), py(n_angle(l, TH))) for l in ls], RED, "7 4"))
nm = n_o(1.064)
out.append(f'<path d="M{px(.532):.1f} {YB}V{py(nm):.1f}H{px(1.064):.1f}V{YB}" stroke="{INK}" '
           'stroke-width=".8" stroke-dasharray="1 3"/>')

STEP = 1 / 40                   # integration step in coherence lengths (midpoint rule)
grow = {"matched": [0j], "poled": [0j], "none": [0j]}
for k in range(240):
    z = (k + 0.5) * STEP
    ph = exp(1j * pi * z)
    for key, s in (("matched", 1), ("poled", ph * (-1) ** int(z)), ("none", ph)):
        grow[key].append(grow[key][-1] + s * STEP)
for key, color, dash in (("matched", INK, ""), ("poled", RED, "7 4"), ("none", BLUE, "2 3")):
    pts = [(qx(k * STEP), qy(abs(a) ** 2)) for k, a in enumerate(grow[key])
           if k % 5 == 0 and abs(a) ** 2 <= 16.001]
    out.append(poly(pts, color, dash))
out.append("</g>")
out.append(f'<circle cx="{px(1.064):.1f}" cy="{py(nm):.1f}" r="4.5" fill="{INK}"/>')
out.append(f'<circle cx="{px(.532):.1f}" cy="{py(nm):.1f}" r="4.5" fill="{RED}"/>')
out.append('<g text-anchor="middle">')
out += [f'<text x="{px(l / 10):.1f}" y="{YB + 19}">{l * 100}</text>' for l in range(4, 13, 2)]
out += [f'<text x="{qx(z):.1f}" y="{YB + 19}">{z}</text>' for z in range(7)]
out.append(f'<text x="187" y="{YB + 40}">vacuum wavelength (nm)</text>')
out.append(f'<text x="500" y="{YB + 40}">distance / coherence length</text>')
out.append(f'<text transform="translate(14 160) rotate(-90)">refractive index</text>')
out.append(f'<text transform="translate(362 160) rotate(-90)">intensity at 2ω (arb. units)</text>')
out.append('<text x="187" y="20">birefringent crystal (BBO)</text>')
out.append('<text x="500" y="20">growth along the crystal</text></g>')
out.append('<g text-anchor="end">')
out += [f'<text x="54" y="{py(n / 100) + 4:.1f}">{n / 100:.2f}</text>' for n in range(155, 171, 5)]
out += [f'<text x="387" y="{qy(i) + 4:.1f}">{i}</text>' for i in range(0, 17, 4)]
out.append("</g>")
out += [f'<text x="{x:.0f}" y="{y:.0f}" fill="{c}">{t}</text>' for x, y, c, t in (
    (px(.62), py(1.672), INK, "ordinary"),
    (px(.62), py(1.619), RED, f"extraordinary, θ = {degrees(TH):.1f}°"),
    (px(.62), py(1.556), BLUE, "extraordinary, θ = 90°"),
    (qx(1.35), qy(14.6), INK, "matched"), (qx(4.0), qy(4.6), RED, "poled"),
    (qx(3.1), qy(.95), BLUE, "unmatched"))]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
