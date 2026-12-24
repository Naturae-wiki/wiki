"""Contributions of order alpha^5 m to the 2s(1/2)-2p(1/2) interval of hydrogen.

Every contribution is P * c with P = 4 alpha^5 m / (3 pi n^3 h), n = 2, and the pure numbers c
derived on the page. Left: how the self-energy integral is split at photon energy K. Right: a
waterfall chart of the terms, in MHz, for an infinitely heavy nucleus.
Used by content/quantum-field-theory/quantum-electrodynamics/qed-lamb-shift.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/quantum-electrodynamics/lamb-shift-contributions.py
"""
from math import log, pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py


def txt(x, y, s, anchor="middle", size=12):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}">{s}</text>'


def svg(w, h, lines, text):
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" '
                      f'height="{h}" font-family="DejaVu Sans, Verdana, sans-serif" fill="{INK}">',
                      '<g fill="none" stroke-width="2" stroke-linejoin="round">', *lines, "</g>",
                      *text, "</svg>"]) + "\n"


W, H = 690, 330
L, T = [], []
ALPHA, M_EV, H_EVS = 7.2973525643e-3, 510998.95069, 4.135667696e-15
LNK_2S, LNK_2P = 2.811769893, -0.030016709        # Bethe logarithms, Eides et al. table I
P = 4 * ALPHA**5 * M_EV / (3 * pi * 8) / H_EVS / 1e6
TERMS = [("2s: electron radius (slope of F1)", log(ALPHA**-2) - LNK_2S + 5 / 6 - 3 / 8),
         ("2s: magnetic moment (F2)", 3 / 8), ("2s: vacuum polarization", -1 / 5),
         ("2p: low-energy part", LNK_2P), ("2p: magnetic moment (F2)", 1 / 8)]

# --- Left: ladder of photon energies ---
X = 62
LEVELS = [(70, "m = 511 keV"), (150, "K (arbitrary)"), (225, "mean 226 eV"), (268, "α²m = 27.2 eV")]
L.append(f'<path d="M{X} 290V44m-5 9l5 -9l5 9" stroke="{INK}" stroke-width="1.3"/>')
for y, name in LEVELS:
    L.append(f'<path d="M{X - 6} {y}h12" stroke="{INK}"/>')
    T.append(txt(X + 12, y + 4, name, "start"))
L.append(f'<path d="M20 150H{X + 8}" stroke="{INK}" stroke-dasharray="4 3"/>')
L.append(f'<rect x="24" y="46" width="16" height="102" fill="{RED}" stroke="none"/>')
L.append(f'<rect x="24" y="153" width="16" height="135" fill="#fff" stroke="{BLUE}" stroke-dasharray="5 3"/>')
T += [txt(14, 24, "Energy of the virtual photon", "start"),
      txt(X + 12, 104, "free electron,", "start", 11), txt(X + 12, 118, "form factors", "start", 11),
      txt(X + 12, 184, "bound electron,", "start", 11), txt(X + 12, 198, "Bethe sum", "start", 11)]

# --- Right: waterfall ---
XL, XR, FMAX = 410, 672, 1130.0


def px(f):
    return XL + f / FMAX * (XR - XL)


T.append(txt(222, 24, "2s − 2p interval, contributions in MHz", "start"))
L.append(f'<path d="M{XL} 40V282H{XR}" stroke="{INK}" stroke-width="1"/>')
for f in range(0, 1101, 500):
    L.append(f'<path d="M{px(f):.1f} 282v5" stroke="{INK}" stroke-width="1"/>')
    T.append(txt(px(f), 301, f))
run = 0.0
for i, (name, c) in enumerate(TERMS):
    y = 50 + 38 * i
    new = run + P * c
    a, b = sorted((run, new))
    neg = c < 0
    style = f'fill="#fff" stroke="{RED}" stroke-dasharray="3 2"' if neg else f'fill="{BLUE}" stroke="{BLUE}"'
    L.append(f'<rect x="{px(a):.1f}" y="{y}" width="{max(px(b) - px(a), 1):.1f}" height="20" {style}/>')
    T.append(txt(XL - 8, y + 14, name, "end", 11))
    T.append(txt(px(a) - 6 if i else px(500), y + 14, f"{P * c:+.1f}".replace("-", "−"), "end" if i else "middle"))
    if i == 0:
        T[-1] = T[-1].replace("<text ", '<text fill="#fff" ')
    run = new
y = 50 + 38 * 5
L.append(f'<rect x="{XL}" y="{y}" width="{px(run) - XL:.1f}" height="20" fill="{GREEN}" stroke="{GREEN}"/>')
T.append(txt(XL - 8, y + 14, "sum", "end", 11))
T.append(txt(px(500), y + 14, f"{run:.1f}").replace("<text ", '<text fill="#fff" '))
Path(__file__).with_suffix(".svg").write_text(svg(W, H, L, T), encoding="utf-8")
