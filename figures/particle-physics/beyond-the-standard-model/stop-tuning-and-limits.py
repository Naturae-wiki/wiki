"""Fine tuning against top-squark mass, and masses excluded at the LHC.

Left: leading-logarithm correction 3 y^2 m^2 ln(Lambda/m) / (4 pi^2) from top quarks and two top
squarks of mass m, divided by m_h^2 / 2, for two cutoffs Lambda. Right: exclusion reach at 95 % CL
in simplified models (ATLAS 2403.02455 and 2603.16191); each bar holds only for its model.
Used by content/particle-physics/beyond-the-standard-model/supersymmetry-phenomenology.md.
Run: python figures/particle-physics/beyond-the-standard-model/stop-tuning-and-limits.py
"""

from math import log, log10, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def text(x, y, s, anchor="middle", color=INK, size=12, box=0):
    """Text at (x, y); box > 0 puts a white rectangle of that width behind it."""
    left = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
    rect = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{box + 4}" height="15" fill="#fff"/>'
    return (rect if box else "") + (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                                    f'fill="{color}" font-size="{size}">{s}</text>')


def line(pts, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    """Vertical axis title."""
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


def save(out, w, h):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
            f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
            f'fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text(
        "\n".join([head, *out, "</svg>"]) + "\n", encoding="utf-8")


MH, MT, V = 125.2, 172.5, 246.0
YT2 = 2 * MT**2 / V**2


def tuning(m, cut):
    """|correction to the Higgs mass parameter| / (m_h^2 / 2); m and cut in GeV."""
    return 3 * YT2 / (4 * pi**2) * m**2 * log(cut / m) / (MH**2 / 2)


X0, X1, Y0, Y1 = 62, 312, 250, 34


def px(m):
    return X0 + log10(m / 200) / log10(5000 / 200) * (X1 - X0)


def py(r):
    return Y0 - log10(r) / 4 * (Y0 - Y1)


lim = px(1060)
out = [f'<rect x="{X0}" y="{Y1}" width="{lim - X0:.1f}" height="{Y0 - Y1}" fill="#eee7dc"/>',
       line([(X0, Y1), (X0, Y0), (X1, Y0)], INK, "", 1),
       line([(lim, Y1), (lim, Y0)], INK, "3 3", 1),
       text(lim - 6, Y0 - 24, "excluded for a", "end", size=11),
       text(lim - 6, Y0 - 10, "light neutralino", "end", size=11)]
for m, s in ((200, "0.2"), (500, "0.5"), (1000, "1"), (2000, "2"), (5000, "5")):
    out += [line([(px(m), Y0), (px(m), Y0 + 4)], INK, "", 1), text(px(m), Y0 + 17, s)]
for k in range(5):
    out += [line([(X0 - 4, py(10**k)), (X0, py(10**k))], INK, "", 1),
            text(X0 - 7, py(10**k) + 4, f"{10**k}", "end")]
grid = [200 * 25 ** (i / 30) for i in range(31)]
for cut, color, dash, label, dy in ((1e16, RED, "", "Λ = 10¹⁶ GeV", -14),
                                    (1e5, BLUE, "7 4", "Λ = 10⁵ GeV", 30)):
    out.append(line([(px(m), py(tuning(m, cut))) for m in grid], color, dash))
    m = 620 if dy < 0 else 1950
    out.append(text(px(m), py(tuning(m, cut)) + dy, label, "end" if dy < 0 else "middle", color))
out += [text((X0 + X1) / 2, Y0 + 36, "top-squark mass (TeV)"),
        vtext(14, 142, "correction / (½ mₕ²)")]

BX, SC = 452, 82
BARS = [("gluino", 2.2, RED, ""), ("8 light squarks", 1.85, BLUE, ""),
        ("top squark", 1.06, GREEN, ""), ("chargino", 1.0, INK, "via sleptons"),
        ("stau", 0.475, INK, "")]
out.append(text(540, 18, "excluded up to (TeV), ATLAS"))
for k, (name, m, color, note) in enumerate(BARS):
    y = 46 + 41 * k
    out += [f'<rect x="{BX}" y="{y}" width="{SC * m:.1f}" height="18" fill="{color}" '
            'fill-opacity="0.75"/>', text(BX - 8, y + (9 if note else 13), name, "end"),
            text(BX + SC * m + 5, y + 13, f"{max(f'{m:g}', f'{m:.1f}', key=len)}", "start")]
    if note:
        out.append(text(BX - 8, y + 21, note, "end", size=10))
out.append(line([(BX, Y1), (BX, Y0), (BX + 2.4 * SC, Y0)], INK, "", 1))
for m in (0, 1, 2):
    out += [line([(BX + SC * m, Y0), (BX + SC * m, Y0 + 4)], INK, "", 1), text(BX + SC * m, Y0 + 17, m)]
save(out, 660, 300)
