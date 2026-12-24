"""Rayleigh criterion: sum of two Airy patterns at three separations.

Each panel shows, along the line joining two equal incoherent point sources, the pattern
(2 J1(u) / u)^2 of each (dashed) and their sum (solid) for separations 2, 1.22 and 0.9 in units of
lambda / D.
Used by content/optics/wave-optics/resolving-power.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/wave-optics/rayleigh-criterion-airy.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 320
RAYLEIGH = 3.8317059702 / pi            # first zero of J1 over pi
PANELS = ((2.0, "2 λ/D", "resolved"), (RAYLEIGH, "1.22 λ/D", "just resolved"),
          (0.9, "0.9 λ/D", "not resolved"))
QM, IM = 2.5, 1.8                       # angle range (units of lambda / D) and intensity range
Y0, Y1, PW = 255, 58, 180               # rows of the axes, width of a panel


def bessel_j1(u, n=100):
    """J1(u) from its integral representation, midpoint rule."""
    return sum(cos(t - u * sin(t)) for t in ((i + .5) * pi / n for i in range(n))) / n


def airy(q):
    u = pi * q
    return 1.0 if abs(u) < 1e-9 else (2 * bessel_j1(u) / u) ** 2


def py(i):
    return Y0 - i / IM * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}" '
       f'stroke-linejoin="round">']
for k, (sep, label, verdict) in enumerate(PANELS):
    x0 = 62 + k * (PW + 18)

    def px(q):
        return x0 + (q + QM) / (2 * QM) * PW

    out.append(f'<g fill="none" stroke="{INK}"><path d="M{x0} {Y1}V{Y0}H{x0 + PW}'
               + "".join(f"M{px(q):.1f} {Y0}v4" for q in range(-2, 3))
               + "".join(f"M{x0} {py(i):.1f}h-4" for i in (0, .5, 1, 1.5)) + '"/>')
    for s, c in ((-sep / 2, RED), (sep / 2, GREEN)):
        pts = " ".join(f"{px(i / 16):.1f},{py(airy(i / 16 - s)):.1f}" for i in range(-40, 41))
        out.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="1.6" '
                   f'stroke-dasharray="{"6 3" if s < 0 else "2 3"}"/>')
    pts = " ".join(f"{px(i / 20):.1f},{py(airy(i / 20 - sep / 2) + airy(i / 20 + sep / 2)):.1f}"
                   for i in range(-50, 51))
    out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2.2"/></g>')
    out.append(f'<g text-anchor="middle"><text x="{x0 + PW / 2}" y="20" font-weight="bold">{label}'
               f'</text><text x="{x0 + PW / 2}" y="40">{verdict}</text>')
    for q in range(-2, 3):
        out.append(f'<text x="{px(q):.1f}" y="{Y0 + 19}">{str(q).replace("-", "−")}</text>')
    out.append('</g>')
    if k == 0:
        for i in (0, .5, 1, 1.5):
            out.append(f'<text x="{x0 - 8}" y="{py(i) + 5:.1f}" text-anchor="end">{i:g}</text>')
    if k == 1:
        mid = 2 * airy(sep / 2)
        out.append(f'<text x="{px(0):.1f}" y="{py(1.28):.1f}" text-anchor="middle">{mid:.3f}</text>')
        out.append(f'<path d="M{px(0):.1f} {py(1.24):.1f}V{py(mid) - 3:.1f}m-3 -5l3 5l3 -5" fill="none" '
                   f'stroke="{INK}"/>')
out.append(f'<text x="350" y="{Y0 + 46}" text-anchor="middle">angle θ, in units of λ/D</text>')
out.append(f'<text transform="translate(20 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
           'intensity / peak of one source</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
