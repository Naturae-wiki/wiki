"""Voltage gating of a potassium channel: cartoon (left) and two-state open probability (right).

Right: Po = 1 / (1 + exp(-z e (V - V_half) / kT)) at 298 K for gating charges z = 1, 4, 13.
Used by content/biophysics/biophysics/ion-channels.md.
Writes a small hand-built SVG next to this script.
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
VT = 1.380649e-23 * 298.15 / 1.602177e-19 * 1e3  # mV
MID = 'text-anchor="middle"'
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 340" width="720" height="340" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linecap="round" stroke-linejoin="round">',
     '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
     f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def channel(cx, is_open):
    o.append(f'<rect x="{cx - 95}" y="115" width="190" height="100" fill="{OCHRE}" fill-opacity="0.28"/>')
    w = 13 if is_open else 1                       # half-width of the inner gate
    for s in (-1, 1):                              # two of the four subunits
        p = [(6, 104), (42, 104), (42, 226), (w, 226), (w + 1, 205), (22, 182), (22, 160), (6, 146)]
        d = "L".join(f"{cx + s * x} {y}" for x, y in p)
        o.append(f'<path d="M{d}Z" fill="white" stroke="{BLUE}" stroke-width="2"/>')
        y0 = 118 if is_open else 150               # sensor helix S4
        x = cx + s * 66
        o.append(f'<rect x="{x - 9}" y="{y0}" width="18" height="60" rx="8" fill="white" stroke="{RED}" stroke-width="2"/>')
        for k in range(3):
            text(x, y0 + 17 + 18 * k, "+", MID + f' fill="{RED}" font-weight="bold"')
    ys = (84, 112, 138, 174, 212, 246) if is_open else (112, 138, 174)
    for y in ys:
        o.append(f'<circle cx="{cx}" cy="{y}" r="5" fill="{GREEN}"/>')


text(110, 20, "closed", MID + ' font-weight="bold"')
text(320, 20, "open", MID + ' font-weight="bold"')
channel(110, False)
channel(320, True)
text(110, 60, "outside", MID)
text(320, 60, "K⁺ leaves", MID + f' fill="{GREEN}"')
text(110, 286, "inside strongly negative", MID)
text(320, 286, "inside less negative", MID)
text(215, 140, "filter", MID)
o.append(f'<path d="M196 136L120 128M234 136L310 128" stroke="{INK}" stroke-width="0.9"/>')
text(110, 252, "gate shut", MID)
o.append(f'<path d="M110 240V231" stroke="{INK}" marker-end="url(#a)"/>')
text(215, 252, "S4: charged", MID + f' fill="{RED}"')
text(215, 268, "helix", MID + f' fill="{RED}"')
o.append(f'<path d="M205 238L188 208M225 238L247 182" stroke="{RED}" stroke-width="0.9"/>')
o.append(f'<path d="M402 172V122" stroke="{RED}" stroke-width="2" marker-end="url(#a)"/>')

# --- right plot, V - Vhalf from -80 to 80 mV ---
X0, X1, Y0, Y1 = 480, 700, 265, 45
px = lambda v: round(X0 + (v + 80) / 160 * (X1 - X0))
py = lambda p: round(Y0 - p * (Y0 - Y1))
text(590, 20, "Open probability (two states)", MID + ' font-weight="bold"')
t = "".join(f"M{px(v)} {Y0}v5" for v in (-80, -40, 0, 40, 80)) + "".join(f"M{X0} {py(p)}h-5" for p in (0, .5, 1))
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}" fill="none" stroke="{INK}"/>')
for v in (-80, -40, 0, 40, 80):
    text(px(v), Y0 + 19, str(v).replace("-", "−"), MID)
for p in ("0", "0.5", "1"):
    text(X0 - 9, py(float(p)) + 4, p, 'text-anchor="end"')
text(590, 306, "voltage minus midpoint (mV)", MID)
for z, col, dash in ((1, INK, "2 5"), (4, BLUE, "8 4"), (13, RED, "")):
    pts = " ".join(f"{px(v)},{py(1 / (1 + exp(-z * v / VT)))}" for v in range(-80, 81, 2 if z == 13 else 5))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.3" stroke-dasharray="{dash}"/>')
o.append(f'<path d="M{px(0)} {Y0}V{py(.5)}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>')
text(px(-9), py(.93), "charge 13", f'text-anchor="end" fill="{RED}"')
text(px(-18), py(.70), "charge 4", f'text-anchor="end" ' + f'fill="{BLUE}"')
text(px(28), py(.60), "charge 1")
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
