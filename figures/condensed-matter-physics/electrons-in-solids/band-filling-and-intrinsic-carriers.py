"""Four ways of filling two bands, and the intrinsic carrier density of three semiconductors.

Left: schematic energy bands with occupied states shaded, at T = 0. Right: n_i = N exp(-E_g/2 k_B T)
against 1000/T, with N = 2 (m_e k_B T / 2 pi hbar^2)^(3/2): free-electron masses, constant gaps.
Used by content/condensed-matter-physics/electrons-in-solids/metals-insulators-and-semiconductors.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/band-filling-and-intrinsic-carriers.py
"""
from math import exp, log10, pi
from pathlib import Path

from scipy.constants import e, hbar, k as kB, m_e

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 320, 262, 34


def n_i(gap, T):
    """Intrinsic density in 1/m^3 for a gap in eV."""
    return 2 * (m_e * kB * T / 2 / pi / hbar ** 2) ** 1.5 * exp(-gap * e / 2 / kB / T)


def px(v):
    return 440 + (v - 1) / 3 * 240


def py(n):
    return Y0 - (log10(n) - 10) / 20 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def box(x, lo, hi, fill, w=52):
    """Rectangle between heights lo and hi (0 to 100) in the left panel."""
    return (f'<rect x="{x}" y="{240 - hi * 1.9:.1f}" width="{w}" height="{(hi - lo) * 1.9:.1f}" '
            f'fill="{fill}" stroke="{INK}"/>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
FULL, EMPTY = "#9db4c4", "#ffffff"
# name, lower band (lo, hi), upper band (lo, hi), Fermi level
CASES = (("metal", "half-filled", (8, 48), (72, 100), 28), ("semimetal", "overlap", (8, 54), (46, 95), 50),
         ("semi-", "small gap", (8, 46), (55, 95), 50.5), ("insulator", "large gap", (8, 30), (74, 100), 52))
for i, (name, note, low, up, mu) in enumerate(CASES):
    x = 46 + i * 84
    if up[0] < low[1]:                       # overlapping bands, side by side
        for x2, band in ((x, low), (x + 27, up)):
            out.append(box(x2, *band, EMPTY, 25) + box(x2, band[0], mu, FULL, 25))
    else:
        out.append(box(x, *up, EMPTY) + box(x, *low, EMPTY) + box(x, low[0], min(mu, low[1]), FULL))
    y = 240 - mu * 1.9
    out.append(f'<path d="M{x - 9} {y:.1f}h70" stroke="{RED}" stroke-width="2" stroke-dasharray="6 3"/>')
    out.append(text(x + 26, 258, name))
    if name == "semi-":
        out.append(text(x + 26, 272, "conductor"))
    out.append(text(x + 26, 294, note, extra=' font-size="11"'))
out.append(f'<path d="M22 240V44m-4 8l4 -8l4 8" fill="none" stroke="{INK}"/>')
out.append(text(0, 0, "energy", extra=' transform="translate(14 146) rotate(-90)"'))
out.append(text(195, 20, "shaded: occupied; dashed: Fermi level", extra=' font-size="11"'))

for gap, name, color, dash, at in ((0.66, "Ge 0.66 eV", RED, "7 4", 2.05), (1.12, "Si 1.12 eV", BLUE, "", 2.6),
                                   (1.42, "GaAs 1.42 eV", GREEN, "2 4", 0)):
    vs = [1 + 0.05 * j for j in range(61)]
    pts = " ".join(f"{px(v):.1f},{py(n_i(gap, 1000 / v)):.1f}" for v in vs if n_i(gap, 1000 / v) > 1e10)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"'
               + (f' stroke-dasharray="{dash}"/>' if dash else "/>"))
out.append(f'<path d="M{px(1)} {py(8.49e28):.1f}H{px(4)}" stroke="{INK}" stroke-dasharray="10 3 2 3"/>')
out.append(text(px(4), py(8.49e28) + 15, "electrons in copper", anchor="end"))
out.append(text(px(2.75), py(n_i(0.66, 1000 / 2.75)) - 10, "Ge 0.66 eV", RED, "start"))
out.append(text(px(3.2), py(n_i(1.12, 1000 / 3.2)) - 9, "Si 1.12 eV", BLUE, "start"))
out.append(text(px(2.45), py(3e12), "GaAs 1.42 eV", GREEN, "end"))
ticks = "".join(f"M{px(v)} {Y0}v4" for v in (1, 2, 3, 4))
ticks += "".join(f"M{px(1)} {py(10.0 ** n):.1f}h-4" for n in range(10, 31, 5))
out.append(f'<path d="M{px(1)} {Y1}V{Y0}H{px(4)}{ticks}" fill="none" stroke="{INK}"/>')
for v in (1, 2, 3, 4):
    out.append(text(px(v), Y0 + 17, v))
for n in range(10, 31, 5):
    out.append(f'<text x="{px(1) - 33:.1f}" y="{py(10.0 ** n) + 4:.1f}">10<tspan dy="-4" font-size="9">{n}</tspan></text>')
out.append(text(px(2.5), Y0 + 38, "1000 K / T"))
out.append(text(0, 0, "carrier density (1/m³)", extra=f' transform="translate(398 {(Y0 + Y1) / 2:.0f}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
