"""Why a perfect channel has a finite conductance, and the resulting staircase.

Left: subbands of a narrow channel. States moving right are filled up to the chemical potential
of the source, states moving left up to that of the drain. Right: conductance of a constriction
modelled as a saddle-shaped potential, T_n = 1 / (1 + exp(-2 pi (E - (n + 1/2) hw_y) / hw_x)) with
hw_x = hw_y / 3, at three temperatures.
Used by content/condensed-matter-physics/nanostructures-and-mesoscopics/landauer-transport.md.

Run: python figures/condensed-matter-physics/nanostructures-and-mesoscopics/channels-and-conductance-steps.py
"""
import re
from math import cosh, exp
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


def transmission(e):
    """Sum of the transmission probabilities; e in units of hw_y from the bottom of the saddle."""
    return sum(1 / (1 + exp(min(700, -6 * 3.14159265 * (e - n - 0.5)))) for n in range(10))


def conductance(mu, t):
    """In units of 2 e^2 / h, at k_B T = t hw_y."""
    if t == 0:
        return transmission(mu)
    xs = [i / 20 for i in range(-400, 401)]
    return sum(transmission(mu + t * v) / (4 * cosh(v / 2) ** 2) for v in xs) / 20


# --- Left ---
MU_S, MU_D = 2.05, 1.8


def x(k):
    return 180 + k * 62


def y(e):
    return Y0 - e / 3.2 * (Y0 - Y1)


out.append(path(f"M55 {Y1}V{Y0}H310"))
for n, e0 in enumerate((0.5, 1.5, 2.5)):
    kmax = min(1.9, ((3.1 - e0) / 0.7) ** 0.5)
    ks = [kmax * i / 24 for i in range(-24, 25)]
    out.append(curve([(x(k), y(e0 + 0.7 * k * k)) for k in ks], INK, 1.2))
    if e0 < MU_D:
        kr, kl = ((MU_S - e0) / 0.7) ** 0.5, ((MU_D - e0) / 0.7) ** 0.5
        out.append(curve([(x(kr * i / 12), y(e0 + 0.7 * (kr * i / 12) ** 2)) for i in range(13)], RED, 4))
        out.append(curve([(x(-kl * i / 12), y(e0 + 0.7 * (kl * i / 12) ** 2)) for i in range(13)], BLUE, 4, "5 3"))
out.append(path(f"M{x(0):.1f} {y(MU_S):.1f}H310", RED, 1.3, "7 4"))
out.append(path(f"M55 {y(MU_D):.1f}H{x(0):.1f}", BLUE, 1.3, "2 3"))
out.append(text(312, y(MU_S) + 4, f"{it('μ')}{sub('S')}", RED))
out.append(text(60, y(MU_D) - 6, f"{it('μ')}{sub('D')}", BLUE))
out.append(text(303, y(0.3), "moving right,", RED, "end"))
out.append(text(303, y(0.3) + 15, "filled by the source", RED, "end"))
out.append(text(60, y(0.3), "moving left,", BLUE))
out.append(text(60, y(0.3) + 15, "filled by the drain", BLUE))
for n, e0 in enumerate((0.5, 1.5, 2.5), 1):
    out.append(text(x(0), y(e0) - 13, f"{it('n')} = {n}", anchor="middle"))
out.append(text(180, Y0 + 20, f"wave number along the channel {it('k')}", anchor="middle"))
out.append(rotated(40, 150, "energy"))


# --- Right ---
def xg(m):
    return 400 + m / 4 * 235


def yg(g):
    return Y0 - g / 4.2 * (Y0 - Y1)


out.append(path(f"M400 {Y1}V{Y0}H635" + "".join(f"M400 {yg(g):.1f}h-4" for g in range(5))
                + "".join(f"M{xg(m):.1f} {Y0}v4" for m in range(5))))
out.append(path("".join(f"M400 {yg(g):.1f}H635" for g in range(1, 5)), "#bbbbbb", 0.7))
for t, color, dash, width in ((0.3, GREEN, "2 3", 2), (0.1, BLUE, "8 4", 2), (0, RED, "", 2.2)):
    out.append(curve([(xg(i / 40), yg(conductance(i / 40, t))) for i in range(161)], color, width, dash))
for i, (t, color, dash) in enumerate(((0, RED, ""), (0.1, BLUE, "8 4"), (0.3, GREEN, "2 3"))):
    yy = 42 + 19 * i
    out.append(f'<rect x="408" y="{yy - 13}" width="112" height="18" fill="white"/>')
    out.append(path(f"M410 {yy - 4}h28", color, 2.2, dash))
    label = f"{it('T')} = 0" if t == 0 else f"{it('k')}{sub('B')}{it('T')} = {t:g} ħ{it('ω')}{sub('y')}"
    out.append(text(444, yy, label, color))
for g in range(5):
    out.append(text(392, yg(g) + 4, str(g), anchor="end"))
for m in range(5):
    out.append(text(xg(m), Y0 + 17, str(m), anchor="middle"))
out.append(text(517, Y0 + 38, f"Fermi energy above the saddle, in ħ{it('ω')}{sub('y')}", anchor="middle"))
out.append(rotated(366, 150, f"conductance {it('G')} (2{it('e')}²/{it('h')})"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
