"""Deuteron stripping 16O(d,p)17O in the plane-wave picture.

Left: the momentum given to the captured neutron, q = k_d - (A/(A+1)) k_p, as a triangle drawn to
scale for 10 MeV deuterons and a proton angle of 45 degrees (centre-of-mass wave numbers).
Right: |j_l(qR)|^2 against the proton angle for l = 0 (17O level at 0.871 MeV) and l = 2 (ground
state), R = 5 fm, each scaled to a maximum of one.
Used by content/nuclear-physics/nuclear-reactions/direct-reactions.md.

Run: python figures/nuclear-physics/nuclear-reactions/stripping-angular-distributions.py
"""
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 700, 320
Y0, Y1 = 262, 34
U, HBARC = 931.494, 197.32698
MD, MO, MP, MF = 2.014102, 15.994915, 1.007825, 16.999132  # d, 16O, p, 17O, in u
Q0, TD, R = 1.9185, 10.0, 5.0                              # MeV, MeV, fm


def wave_numbers(ex):
    """k_d and (A/(A+1)) k_p in 1/fm when 17O is left with excitation energy ex in MeV."""
    ei = TD * MO / (MD + MO)
    ef = ei + Q0 - ex
    kd = sqrt(2 * U * MD * MO / (MD + MO) * ei) / HBARC
    kp = sqrt(2 * U * MP * MF / (MP + MF) * ef) / HBARC
    return kd, 16 / 17 * kp


def j(l, x):
    """Spherical Bessel functions of order 0 and 2."""
    if l == 0:
        return sin(x) / x
    return (3 / x ** 3 - 1 / x) * sin(x) - 3 / x ** 2 * cos(x)


def curve(l, ex):
    kd, f = wave_numbers(ex)
    v = [j(l, R * sqrt(kd * kd + f * f - 2 * kd * f * cos(radians(t)))) ** 2 for t in range(0, 121)]
    return [x / max(v) for x in v]


def px(t): return 392 + t / 120 * 290
def py(v): return Y0 - v * (Y0 - Y1) / 1.05


if __name__ == "__main__":
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}"><defs>']
    for i, c in enumerate((INK, RED, BLUE)):
        o.append(f'<marker id="b{i}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" '
                 f'markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{c}"/></marker>')
    o.append('</defs>')
    # left, top: the process
    o.append(f'<path d="M22 60h86" stroke="{INK}" stroke-dasharray="4 3" marker-end="url(#b0)"/>'
             f'<circle cx="26" cy="52" r="7" fill="{RED}"/><circle cx="26" cy="67" r="7" fill="#fff" '
             f'stroke="{BLUE}" stroke-width="2"/>'
             f'<circle cx="170" cy="92" r="34" fill="{INK}" fill-opacity="0.1" stroke="{INK}"/>'
             f'<circle cx="164" cy="64" r="7" fill="#fff" stroke="{BLUE}" stroke-width="2"/>'
             f'<path d="M150 48Q200 40 262 78" fill="none" stroke="{RED}" stroke-width="1.6" '
             f'marker-end="url(#b1)"/><circle cx="272" cy="84" r="7" fill="{RED}"/>'
             '<text x="14" y="36">deuteron</text><text x="286" y="89">proton</text>'
             '<text x="170" y="98" text-anchor="middle">¹⁶O</text>'
             '<text x="170" y="142" text-anchor="middle">neutron captured at the surface</text>')
    # left, bottom: momentum triangle
    kd, f = wave_numbers(0)
    s, x0, y0, th = 250, 60, 215, radians(45)
    xa, xb, yb = x0 + s * kd, x0 + s * f * cos(th), y0 + s * f * sin(th) * 0.0 - s * f * sin(th)
    y0, yb = 292, yb + 77
    o.append(f'<g stroke-width="2" fill="none"><path d="M{x0} {y0}H{xa:.1f}" stroke="{INK}" '
             f'marker-end="url(#b0)"/><path d="M{x0} {y0}L{xb:.1f} {yb:.1f}" stroke="{RED}" '
             f'marker-end="url(#b1)"/><path d="M{xb:.1f} {yb:.1f}L{xa:.1f} {y0}" stroke="{BLUE}" '
             f'stroke-dasharray="6 3" marker-end="url(#b2)"/>'
             f'<path d="M{x0 + 34} {y0}A34 34 0 0 0 {x0 + 34 * cos(th):.1f} {y0 - 34 * sin(th):.1f}" '
             f'stroke="{INK}" stroke-width="1"/></g>'
             f'<text x="{x0 + 40}" y="{y0 - 12}">θ</text>'
             f'<text x="{(x0 + xa) / 2:.0f}" y="{y0 + 17}" text-anchor="middle">deuteron</text>'
             f'<text x="{(x0 + xb) / 2 - 8:.0f}" y="{(y0 + yb) / 2 - 6:.0f}" text-anchor="end" fill="{RED}">'
             f'proton</text><text x="{(xa + xb) / 2 + 10:.0f}" y="{(y0 + yb) / 2 - 4:.0f}" fill="{BLUE}">'
             f'q, to the neutron</text>')
    # right: angular distributions
    o.append(f'<path d="M392 {Y1 - 6}V{Y0}H684" fill="none" stroke="{INK}"/>')
    t = "".join(f"M{px(a):.1f} {Y0}v5" for a in range(0, 121, 30))
    t += "".join(f"M392 {py(v):.1f}h-5" for v in (0, .5, 1))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    o += [f'<text x="{px(a):.1f}" y="{Y0 + 18}" text-anchor="middle">{a}°</text>' for a in range(0, 121, 30)]
    o += [f'<text x="383" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}</text>' for v in (0, .5, 1)]
    for l, ex, c, d in ((0, .871, RED, ""), (2, 0, BLUE, ' stroke-dasharray="7 4"')):
        pts = " ".join(f"{px(a):.1f},{py(v):.1f}" for a, v in enumerate(curve(l, ex)) if a % 2 == 0)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2"{d}/>')
    o.append(f'<text x="{px(16):.1f}" y="{py(.86):.1f}" fill="{RED}">l = 0</text>'
             f'<text x="{px(63):.1f}" y="{py(.9):.1f}" fill="{BLUE}">l = 2, ground state</text>'
             f'<text x="{px(60):.1f}" y="{Y0 + 40}" text-anchor="middle">proton angle θ (centre of mass)</text>'
             f'<text x="352" y="16">relative cross section, plane waves</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
