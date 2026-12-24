"""Vibrations of a chain with two atoms per cell, with numbers for transverse waves in NaCl along [111].

Left: the acoustic and optical branches in the first Brillouin zone, from
omega^2 = K (1/m1 + 1/m2) -+ K sqrt((1/m1 + 1/m2)^2 - 4 sin^2(ka/2) / (m1 m2)),
with K fixed by the optical frequency 4.92 THz at k = 0. Right: displacements in four modes.
Used by content/condensed-matter-physics/lattice-dynamics/phonon-dispersion-relations.md.

Run: python figures/condensed-matter-physics/lattice-dynamics/diatomic-chain-branches.py
"""
from math import cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1 = 700, 340, 280, 34
M1, M2, F0 = 22.990, 35.453, 4.917      # masses of Na and Cl (u), optical frequency at k = 0 (THz)
S = 1 / M1 + 1 / M2


def freq(ka, sign):
    """Frequency in THz; sign -1 for the acoustic branch and +1 for the optical one."""
    r = sqrt(max(S * S - 4 * sin(ka / 2) ** 2 / (M1 * M2), 0))
    return F0 * sqrt((S + sign * r) / (2 * S))


def ratio(ka, sign):
    """W/U with the phase to the midpoint removed: real amplitude of M2 over that of M1."""
    return (2 - 2 * M1 * S * (freq(ka, sign) / F0) ** 2) / (2 * cos(ka / 2))


def px(s):
    return 52 + (s + 1) * 125


def py(f):
    return Y0 - f / 5.6 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
lo, hi = freq(pi, -1), freq(pi, 1)
out.append(f'<rect x="{px(-1)}" y="{py(hi):.1f}" width="250" height="{py(lo) - py(hi):.1f}" fill="{INK}" '
           'fill-opacity="0.1"/>')
out.append('<g fill="none">')
for sign, color, dash in ((-1, BLUE, ""), (1, RED, ' stroke-dasharray="8 3"')):
    pts = " ".join(f"{px(i / 30):.1f},{py(freq(pi * i / 30, sign)):.1f}" for i in range(-30, 31))
    out.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="2.2"{dash}/>')
slope = freq(1e-3, -1) / 1e-3 * pi       # sound line, THz per unit of ka/pi
out.append(f'<path d="M{px(0)} {py(0):.1f}L{px(0.92):.1f} {py(0.92 * slope):.1f}" stroke="{INK}" '
           'stroke-dasharray="2 3"/>')
out.append(f'<path d="M{px(-1)} {Y1 - 6}V{Y0}H{px(1)}V{Y1 - 6}' + "".join(f"M{px(-1)} {py(f):.1f}h-4" for f in range(6))
           + "".join(f"M{px(s)} {Y0}v4" for s in (-1, 0, 1)) + f'" stroke="{INK}"/>')
out.append("</g>")
out += [text(px(-1) - 8, py(f) + 4, f, anchor="end") for f in range(6)]
out += [text(px(s), Y0 + 18, t) for s, t in ((-1, "−π/a"), (0, "0"), (1, "π/a"))]
out += [text(px(0), Y0 + 40, "wave number k"),
        text(0, 0, "frequency (THz)", extra=f' transform="translate(18 {(Y0 + Y1) / 2}) rotate(-90)"'),
        text(px(0), py(4.917) - 10, "optical", RED), text(px(-0.42), py(0.9), "acoustic", BLUE, "end"),
        text(px(0), py((lo + hi) / 2) + 4, "no modes"), text(px(0.44), py(0.72), "sound", anchor="start")]
# Letters that link the modes to the curves
MODES = [("A", 0.25, -1, "acoustic, long wave"), ("B", 0, 1, "optical, k = 0"),
         ("C", 1, -1, "acoustic, k = π/a: only Cl moves"), ("D", 1, 1, "optical, k = π/a: only Na moves")]
for (tag, s, sign, name), yc in zip(MODES, (62, 134, 206, 278)):
    x, y = px(s), py(freq(pi * s, sign))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>')
    out.append(text(x + (9 if s == 1 else -9), y + (15 if tag == "B" else 4 if s == 1 else -5), tag, extra=' font-weight="bold"'))
    out.append(text(360, yc - 32, f'<tspan font-weight="bold">{tag}</tspan>  {name}', anchor="start"))
    out.append(f'<path d="M360 {yc}H686" stroke="{INK}" stroke-width="0.7"/>')
    if s < 1:
        u, w = 1, ratio(pi * s, sign)
    else:
        u, w = (0, 1) if sign < 0 else (1, 0)
    big = 17 / max(abs(u), abs(w))
    for j in range(17):
        phase = cos(pi * s * (j - (1 if s == 1 and sign < 0 else 0)) / 2)
        d = big * phase * (w if j % 2 else u)
        x = 363 + j * 20
        if abs(d) > 0.5:
            out.append(f'<path d="M{x} {yc}V{yc - d:.1f}" stroke="{INK}" stroke-width="0.8"/>')
        if j % 2:
            out.append(f'<circle cx="{x}" cy="{yc - d:.1f}" r="5.5" fill="{BLUE}"/>')
        else:
            out.append(f'<circle cx="{x}" cy="{yc - d:.1f}" r="4" fill="#fff" stroke="{RED}" stroke-width="2"/>')
out.append(f'<circle cx="440" cy="322" r="4" fill="#fff" stroke="{RED}" stroke-width="2"/>'
           f'<circle cx="560" cy="322" r="5.5" fill="{BLUE}"/>')
out += [text(450, 326, "Na (light)", RED, "start"), text(571, 326, "Cl (heavy)", BLUE, "start"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
