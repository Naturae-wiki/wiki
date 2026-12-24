"""Routes across the plasma membrane (left) and flux against concentration (right).

Right: simple diffusion J = P c and a carrier J = Jmax c / (K + c), inside kept empty, with
K = 5 mmol/L and P = 0.022 Jmax per mmol/L (illustrative values).
Used by content/physiology/cell-physiology/membrane-transport.md.
Writes a small hand-built SVG next to this script.
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
K, P = 5.0, 0.022
MID = 'text-anchor="middle"'
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" width="760" height="340" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linecap="round" stroke-linejoin="round"><defs>']
for name, col in (("k", INK), ("r", RED), ("g", GREEN)):
    o.append(f'<marker id="{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
             f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{col}"/></marker>')
o.append("</defs>")


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def arrow(d, col, m, dash=""):
    o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2" stroke-dasharray="{dash}" '
             f'marker-end="url(#{m})"/>')


# membrane band y 140-190
o.append(f'<rect x="10" y="140" width="480" height="50" fill="{OCHRE}" fill-opacity="0.28" stroke="{OCHRE}"/>')
text(14, 62, "OUTSIDE")
text(14, 252, "INSIDE")
for x, a, b in ((50, "simple", "diffusion"), (140, "channel", ""), (225, "carrier", ""),
                (325, "sodium", "pump"), (440, "symporter", "(SGLT1)")):
    text(x, 18, a, MID + ' font-weight="bold"')
    text(x, 34, b, MID + ' font-weight="bold"')
# simple diffusion
arrow("M50 100V222", GREEN, "g")
text(50, 92, "O₂", MID)
# channel
o.append(f'<path d="M122 134h12v62h-12zM146 134h12v62h-12z" fill="white" stroke="{BLUE}" stroke-width="2"/>')
arrow("M140 100V222", GREEN, "g")
text(140, 92, "ions", MID)
# carrier: open to the outside, closed inside
o.append(f'<path d="M200 134L218 176H232L250 134V196H200Z" fill="white" stroke="{BLUE}" stroke-width="2"/>')
o.append(f'<circle cx="225" cy="165" r="6" fill="{INK}"/>')
arrow("M225 100V152", GREEN, "g")
arrow("M225 200V222", GREEN, "g")
text(225, 92, "glucose", MID)
# pump
o.append(f'<rect x="292" y="132" width="66" height="66" rx="12" fill="white" stroke="{RED}" stroke-width="2"/>')
arrow("M308 222V106", RED, "r")
arrow("M342 106V222", RED, "r")
text(306, 92, "3 Na⁺", MID)
text(346, 242, "2 K⁺", MID)
text(325, 266, "ATP → ADP + phosphate", MID + f' fill="{RED}"')
# symporter
o.append(f'<rect x="407" y="132" width="66" height="66" rx="12" fill="white" stroke="{BLUE}" stroke-width="2"/>')
arrow("M423 106V222", GREEN, "g")
arrow("M457 106V222", RED, "r")
text(418, 92, "2 Na⁺", MID)
text(466, 92, "glucose", MID)
text(440, 242, "both enter", MID)
# legend
arrow("M20 300H52", GREEN, "g")
text(60, 304, "downhill, no energy needed")
arrow("M262 300H294", RED, "r")
text(302, 304, "uphill, energy needed")

# --- right plot: c 0..50, J 0..1.1 ---
X0, X1, Y0, Y1 = 555, 745, 265, 45
px = lambda c: round(X0 + c / 50 * (X1 - X0))
py = lambda j: round(Y0 - j / 1.15 * (Y0 - Y1))
text(650, 20, "Flux into an empty cell", MID + ' font-weight="bold"')
t = "".join(f"M{px(c)} {Y0}v5" for c in (0, 25, 50)) + "".join(f"M{X0} {py(j)}h-5" for j in (0, .5, 1))
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}" fill="none" stroke="{INK}"/>')
for c in (0, 25, 50):
    text(px(c), Y0 + 19, c, MID)
for j in ("0", "0.5", "1"):
    text(X0 - 9, py(float(j)) + 4, j, 'text-anchor="end"')
text(650, 304, "outside concentration (mmol/L)", MID)
text(0, 0, "flux / maximum of carrier", f'{MID} transform="translate(519 155) rotate(-90)"')
o.append(f'<path d="M{X0} {py(1)}H{X1}" stroke="{BLUE}" stroke-dasharray="2 4"/>')
o.append(f'<path d="M{X0} {py(.5)}H{px(K)}V{Y0}" fill="none" stroke="{BLUE}" stroke-dasharray="2 4"/>')
pts = " ".join(f"{px(c / 2)},{py(c / 2 / (K + c / 2))}" for c in range(0, 101, 2))
o.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
o.append(f'<path d="M{px(0)} {py(0)}L{px(50)} {py(P * 50)}" stroke="{GREEN}" stroke-width="2.4" stroke-dasharray="7 4"/>')
text(px(K) + 6, Y0 - 8, "K")
text(px(13), py(.88), "carrier", f'fill="{BLUE}" text-anchor="end"')
text(px(24), py(.37), "simple diffusion", f'fill="{GREEN}"')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
