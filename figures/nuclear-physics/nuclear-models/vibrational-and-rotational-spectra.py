"""Low-lying levels of a quadrupole vibrator and of a rigid rotor, against two real nuclei.

All energies are divided by that of the first 2+ state. Ideal vibrator: n quanta at E = n, with spins
2; 0, 2, 4; 0, 2, 3, 4, 6. Ideal rotor: E = J(J+1)/6 with J even. Measured energies in keV:
cadmium-114 (558.5; 1134.5, 1209.7, 1283.7) and erbium-166 (80.6, 265.0, 545.5).
Used by content/nuclear-physics/nuclear-models/collective-model.md.

Writes a small hand-built SVG next to this script.
Run: python figures/nuclear-physics/nuclear-models/vibrational-and-rotational-spectra.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1 = 700, 350, 300, 50
COLUMNS = [(125, "ideal vibrator", "", BLUE, "6 3", [(0, "0+"), (1, "2+"), (2, "0+, 2+, 4+")]),
           (290, "cadmium-114", "measured", BLUE, "",
            [(0, "0+"), (1, "2+"), (1134.5 / 558.5, "0+"), (1209.7 / 558.5, "2+"), (1283.7 / 558.5, "4+")]),
           (440, "erbium-166", "measured", RED, "",
            [(0, "0+"), (1, "2+"), (265.0 / 80.6, "4+"), (545.5 / 80.6, "6+")]),
           (590, "ideal rotor", "", RED, "6 3", [(0, "0+"), (1, "2+"), (10 / 3, "4+"), (7, "6+")])]


def py(e):
    return Y0 - e / 7.3 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", colour=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{colour}"{extra}>{s}</text>')


out.append(f'<path d="M50 {Y1}V{Y0}' + "".join(f"M50 {py(e):.1f}h-4" for e in range(8)) + f'" fill="none" stroke="{INK}"/>')
for e in range(8):
    text(42, py(e) + 4, str(e), "end")
text(0, 0, "energy / energy of the first 2+ state",
     extra=f' transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
for x, title, sub, col, dash, levels in COLUMNS:
    text(x, 18, title, extra=' font-weight="bold"')
    if sub:
        text(x, 33, sub)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    previous = 1e9
    for e, spin in levels:
        y = py(e)
        out.append(f'<path d="M{x - 38} {y:.1f}h76" stroke="{col}" stroke-width="2"{d}/>')
        yl = min(y + 4, previous - 12)
        previous = yl
        text(x + 43, yl, spin, "start", col)
text(W / 2, H - 12, "4+ at 2 for a vibrator, 2.30 in cadmium-114, 3.29 in erbium-166, 3.33 for a rotor")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
