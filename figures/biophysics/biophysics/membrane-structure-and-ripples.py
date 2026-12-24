"""Lipid bilayer cross-section (left) and size of its thermal ripples (right).

Right: rms height of a square patch of side L, from equipartition over bending modes,
<h^2> = kT/(2 pi) * integral of q dq / (kappa q^4 + sigma q^2) from pi/L to pi/a,
with kappa = 20 kT, T = 298 K and a molecular cut-off a = 5 nm.
Used by content/biophysics/biophysics/biological-membranes.md.
Writes a small hand-built SVG next to this script.
"""
from math import log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
KT = 1.380649e-23 * 298.15
KAPPA, CUT = 20 * KT, 5e-9


def rms(size, tension):
    lo, hi = pi / size, pi / CUT
    if tension == 0:
        prim = lambda q: -1 / (2 * KAPPA * q * q)
    else:
        prim = lambda q: log(q * q / (q * q + tension / KAPPA)) / (2 * tension)
    return sqrt(KT / (2 * pi) * (prim(hi) - prim(lo)))


o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 340" width="700" height="340" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linecap="round" stroke-linejoin="round">',
     '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
     f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker>'
     f'<g id="l"><path d="M-3 7C-6 18 0 26 -4 42M3 7C6 18 0 28 4 42" fill="none" stroke="{OCHRE}" '
     f'stroke-width="1.8"/><circle r="7" fill="{BLUE}"/></g></defs>']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


MID = 'text-anchor="middle"'
# --- left: bilayer ---
text(150, 20, "A lipid bilayer", MID + ' font-weight="bold"')
for i in range(13):
    x = 24 + 18 * i
    o.append(f'<use href="#l" x="{x}" y="120"/><use href="#l" transform="translate({x} 212) scale(1 -1)"/>')
text(20, 48, "water")
text(20, 300, "water")
o.append(f'<path d="M262 128V204" stroke="{INK}" marker-start="url(#a)" marker-end="url(#a)"/>')
text(270, 163, "oily core")
text(270, 179, "about 3 nm")
o.append(f'<path d="M70 100H140" stroke="{INK}" stroke-width="1.6" marker-start="url(#a)" marker-end="url(#a)"/>')
text(105, 90, "sideways: fast", MID)
o.append(f'<path d="M123 122V208" stroke="{RED}" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#a)"/>')
text(123, 242, "across (flip-flop): very slow", MID + f' fill="{RED}"')
o.append(f'<circle cx="212" cy="58" r="11" fill="white" stroke="{RED}" stroke-width="2"/>')
text(212, 63, "+", MID + f' fill="{RED}" font-size="16"')
o.append(f'<path d="M208 72C206 104 232 108 238 66" fill="none" stroke="{RED}" stroke-width="1.8" marker-end="url(#a)"/>')
text(212, 40, "ion: turned back", MID + f' fill="{RED}"')

# --- right: log-log plot, L 0.1..10 um, h 1..300 nm ---
X0, X1, Y0, Y1 = 420, 680, 280, 45
px = lambda size: round(X0 + (log10(size) + 7) / 2 * (X1 - X0))
py = lambda h: round(Y0 - log10(h * 1e9) / 2.5 * (Y0 - Y1))
text(550, 20, "Thermal ripples", MID + ' font-weight="bold"')
ticks = "".join(f"M{px(v)} {Y0}v5" for v in (1e-7, 1e-6, 1e-5)) + "".join(f"M{X0} {py(v)}h-5" for v in (1e-9, 1e-8, 1e-7))
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
for v, s in ((1e-7, "0.1"), (1e-6, "1"), (1e-5, "10")):
    text(px(v), Y0 + 19, s, MID)
for v, s in ((1e-9, "1"), (1e-8, "10"), (1e-7, "100")):
    text(X0 - 9, py(v) + 4, s, 'text-anchor="end"')
text(550, 318, "patch size L (µm)", MID)
text(0, 0, "rms height (nm)", f'{MID} transform="translate(382 162) rotate(-90)"')
for s, col, dash in ((0, INK, ""), (1e-6, BLUE, "7 4"), (1e-5, RED, "2 5")):
    pts = " ".join(f"{px(10 ** (-7 + k / 10))},{py(rms(10 ** (-7 + k / 10), s))}" for k in range(21))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2" stroke-dasharray="{dash}"/>')
o.append(f'<circle cx="{px(1e-6)}" cy="{py(rms(1e-6, 0))}" r="4"/>')
text(px(1e-6) - 8, py(rms(1e-6, 0)) - 10, f"{rms(1e-6, 0) * 1e9:.0f} nm", 'text-anchor="end"')
text(622, 66, "no tension", 'text-anchor="end"')
text(684, 157, "0.001 mN/m", f'text-anchor="end" fill="{BLUE}"')
text(682, 192, "0.01 mN/m", f'text-anchor="end" fill="{RED}"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
