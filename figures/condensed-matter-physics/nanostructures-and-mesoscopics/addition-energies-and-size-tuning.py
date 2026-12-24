"""Two kinds of quantum dot.

Left: energy needed to add electron N + 1, beyond that needed for electron N, in a flat dot with a
parabolic wall: level spacing 3 meV and constant charging energy 3 meV. Right: lowest optical
transition of CdSe spheres against their radius. Solid: a formula fitted to absorption
measurements at 10 K, 1.40 eV (R + 2.34 nm)/(R + 0.60 nm), from arXiv:1311.5521.
Dashed: effective-mass estimate with gap 1.84 eV, masses 0.13 and 0.45 m_e, permittivity 10.
Used by content/condensed-matter-physics/nanostructures-and-mesoscopics/quantum-dots.md.

Run: python figures/condensed-matter-physics/nanostructures-and-mesoscopics/addition-energies-and-size-tuning.py
"""
import re
from math import pi
from pathlib import Path

W, H = 660, 330
Y0, Y1 = 278, 24
INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript: smaller and lower, then back to the line."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">&#8203;</tspan>'


def label_width(s):
    """Rough width in pixels of a 12 px label that contains tspans."""
    small = sum(len(t) for t in re.findall(r'font-size="9">([^<]*)<', s))
    plain = re.sub(r"<[^>]*>|&#8203;", "", s)
    return 0.6 * 12 * (len(plain) - 0.45 * sum(c in " ,.()/|ijlt:" for c in plain) - 0.25 * small)


def text(x, y, s, color=INK, anchor="start", extra=""):
    if "<" in s and anchor != "start":      # some viewers misplace anchored text with tspans
        x -= label_width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", fill="none", opacity=1):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    style += f' fill-opacity="{opacity}"' if opacity < 1 else ""
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>'


def curve(points, color=INK, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def rotated(x, y, s):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90)">{text(0, 0, s, anchor="middle")}</g>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def x(n):
    return 62 + (n - 0.3) / 13.2 * 250


def y(e):
    return Y0 - e / 7.5 * (Y0 - Y1)


# --- Left ---
out.append(path(f"M58 {Y1}V{Y0}H312" + "".join(f"M58 {y(e):.1f}h-4" for e in range(8))))
for n in range(1, 13):
    closed = n in (2, 6, 12)
    e = 6 if closed else 3
    color = RED if closed else BLUE
    out.append(f'<rect x="{x(n) - 6:.1f}" y="{y(3):.1f}" width="12" height="{y(0) - y(3):.1f}" fill="{BLUE}" opacity="0.35"/>')
    if closed:
        out.append(f'<rect x="{x(n) - 6:.1f}" y="{y(6):.1f}" width="12" height="{y(3) - y(6):.1f}" fill="{RED}"/>')
    out.append(text(x(n), Y0 + 17, str(n), RED if closed else INK, "middle"))
for e in range(8):
    out.append(text(50, y(e) + 4, str(e), anchor="end"))
out.append(text(182, y(6.5), f"level spacing ħ{it('ω')}{sub('0')} (full shell)", RED, "middle"))
out.append(text(x(9), y(3.25), f"charging {it('e')}²/{it('C')}", BLUE, "middle"))
out.append(text(182, Y0 + 38, f"number of electrons {it('N')}", anchor="middle"))
out.append(rotated(20, 150, "addition energy (meV)"))


# --- Right ---
def xr(r):
    return 400 + (r - 1) / 4 * 235


def yr(e):
    return Y0 - (e - 1.7) / 1.5 * (Y0 - Y1)


def fitted(r):
    return 1.40 * (r + 2.34) / (r + 0.60)


def estimate(r):
    mu = 1 / (1 / 0.13 + 1 / 0.45)
    return 1.84 + 0.0380998 * pi**2 / (mu * r * r) - 1.786 * 1.439964 / (10 * r)


out.append(path(f"M400 {Y1}V{Y0}H635" + "".join(f"M400 {yr(e / 10):.1f}h-4" for e in range(18, 33, 2))
                + "".join(f"M{xr(r):.1f} {Y0}v4" for r in range(1, 6))))
out.append(path(f"M400 {yr(1.84):.1f}H635", INK, 1.2, "2 3"))
rs = [1.5 + 0.1 * i for i in range(26)]
out.append(curve([(xr(r), yr(fitted(r))) for r in rs], RED, 2.3))
rs = [1.61 + 0.1 * i for i in range(34)]
out.append(curve([(xr(r), yr(estimate(r))) for r in rs], BLUE, 2, "8 4"))
out.append(text(xr(2.2), yr(2.62), "effective-mass estimate", BLUE))
out.append(text(xr(1.12), yr(1.96), "fit to measurements", RED))
out.append(text(630, yr(1.84) + 15, "gap of the bulk crystal", anchor="end"))
for e in range(18, 33, 2):
    out.append(text(392, yr(e / 10) + 4, f"{e / 10:.1f}", anchor="end"))
for r in range(1, 6):
    out.append(text(xr(r), Y0 + 17, str(r), anchor="middle"))
out.append(text(517, Y0 + 38, f"radius of the CdSe sphere {it('R')} (nm)", anchor="middle"))
out.append(rotated(360, 150, "energy of the first transition (eV)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
