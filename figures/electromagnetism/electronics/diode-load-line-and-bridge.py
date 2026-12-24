"""Diode characteristic with a load line, and a bridge rectifier with its output.

Left: I = IS (exp(V/VT) - 1) with IS = 1e-12 A at 300 K, and the line I = (E - V)/R imposed by a
5 V source with 1 kilohm in series; the working point is found by bisection.
Right: four diodes in a bridge, and the output for a 17 V, 50 Hz input with a drop of 0.7 V in each
conducting diode, without and with a 1000 microfarad capacitor across a 156 ohm load.
Used by content/electromagnetism/electronics/diodes.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/electronics/diode-load-line-and-bridge.py
"""
from math import cos, exp, log, pi, sin
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 720, 370
VT, IS = 1.380649e-23 * 300 / 1.602176634e-19, 1e-12
E, RS = 5.0, 1000.0
VIN, FREQ, DROP, CAP, RL = 17.0, 50.0, 1.4, 1e-3, 156.0


def diode(v):
    return IS * (exp(v / VT) - 1)


def working_point():
    a, b = 0.0, 1.0
    for _ in range(80):
        m = (a + b) / 2
        a, b = (a, m) if diode(m) > (E - m) / RS else (m, b)
    return a


def bridge():
    """Output against time over 1.5 periods, without and with the capacitor (after settling)."""
    dt, raw, smooth, v = 1e-5, [], [], 0.0
    for k in range(int(0.07 / dt) + 1):
        t = k * dt
        r = max(abs(VIN * sin(2 * pi * FREQ * t)) - DROP, 0.0)
        v = max(r, v * (1 - dt / (RL * CAP)))
        if t >= 0.04 - 1e-9:
            raw.append((t - 0.04, r))
            smooth.append((t - 0.04, v))
    return raw, smooth


V0 = working_point()
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: characteristic, V from -0.4 to 1 V, I up to 10 mA ---
XA, UX, YZ, UY = 105, 215, 300, 25.0      # pixel of V = 0, pixels per volt; pixels per mA


def p(v, i):
    return f"{XA + UX * v:.1f},{YZ - UY * i * 1e3:.1f}"


out.append(f'<path d="M20 {YZ}H335M{XA} 35V{YZ + 12}" stroke="{INK}"/>')
for v in (0.2, 0.4, 0.6, 0.8, 1.0):
    out.append(f'<path d="M{XA + UX * v:.0f} {YZ}v4" stroke="{INK}"/><text x="{XA + UX * v:.0f}" y="{YZ + 19}" '
               f'text-anchor="middle">{v:g}</text>')
for i in (2, 4, 6, 8, 10):
    out.append(f'<path d="M{XA} {YZ - UY * i:.0f}h-4" stroke="{INK}"/><text x="{XA - 8}" y="{YZ - UY * i + 5:.0f}" '
               f'text-anchor="end">{i}</text>')
vmax = VT * log(10.3e-3 / IS)
vs = [-0.38, 0.3] + [0.3 + (vmax - 0.3) * (1 - (1 - k / 40) ** 2) for k in range(1, 41)]
out.append('<polyline points="' + " ".join(p(v, diode(v)) for v in vs)
           + f'" fill="none" stroke="{RED}" stroke-width="2.6"/>')
a, b = p(0, E / RS).split(","), p(1.06, (E - 1.06) / RS).split(",")
out.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
xw, yw = p(V0, diode(V0)).split(",")
out.append(f'<circle cx="{xw}" cy="{yw}" r="5"/><text x="{float(xw) + 12:.0f}" y="{float(yw) + 24:.0f}">{V0:.2f} V, '
           f'{diode(V0) * 1e3:.1f} mA</text>')
out.append(f'<text x="{XA + 12}" y="{YZ - 137}" fill="{BLUE}">source and</text>'
           f'<text x="{XA + 12}" y="{YZ - 105}" fill="{BLUE}">resistor</text>')
out.append(f'<text x="{XA + UX * vmax + 8:.0f}" y="52" fill="{RED}">diode</text>')
out.append(f'<text x="{XA + 8}" y="35">current, mA</text><text x="335" y="{YZ + 40}" text-anchor="end">voltage, V</text>')
out.append(f'<text x="22" y="{YZ - 10}">reverse</text>')
# --- Right, top: the bridge ---
A, B, P, M = (460, 85), (560, 85), (510, 35), (510, 135)


def d(q, r):
    """Wire with a diode that conducts from q to r."""
    n = ((r[0] - q[0]) ** 2 + (r[1] - q[1]) ** 2) ** 0.5
    ux, uy = (r[0] - q[0]) / n, (r[1] - q[1]) / n
    cx, cy = (q[0] + r[0]) / 2, (q[1] + r[1]) / 2
    tx, ty, bx, by = cx + 8 * ux, cy + 8 * uy, cx - 8 * ux, cy - 8 * uy
    return (f'<path d="M{q[0]} {q[1]}L{r[0]} {r[1]}M{tx - 8 * uy:.1f} {ty + 8 * ux:.1f}L{tx + 8 * uy:.1f} {ty - 8 * ux:.1f}" '
            f'stroke="{INK}" stroke-width="1.8"/><polygon points="{tx:.1f},{ty:.1f} {bx - 8 * uy:.1f},{by + 8 * ux:.1f} '
            f'{bx + 8 * uy:.1f},{by - 8 * ux:.1f}"/>')


out += [d(A, P), d(B, P), d(M, A), d(M, B)]
out.append(f'<path d="M{P[0]} {P[1]}V20H665V60M665 110V150H{M[0]}V{M[1]}M{A[0]} {A[1]}h-28M{B[0]} {B[1]}h28" '
           f'fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<rect x="657" y="60" width="16" height="50" fill="none" stroke="{INK}" stroke-width="1.8"/>')
out.append(f'<circle cx="428" cy="85" r="4" fill="none" stroke="{INK}"/><circle cx="592" cy="85" r="4" fill="none" stroke="{INK}"/>')
out.append('<text x="419" y="90" text-anchor="end">AC</text><text x="601" y="90">AC</text>'
           '<text x="680" y="90">load</text><text x="650" y="50" text-anchor="end">+</text>'
           '<text x="650" y="132" text-anchor="end">−</text>')
# --- Right, bottom: output ---
XL, XR, Y0, US = 435, 700, 325, 7.6
raw, smooth = bridge()


def poly(data, step, color, width, dash=""):
    pts = " ".join(f"{XL + (XR - XL) * t / 0.03:.1f},{Y0 - US * v:.1f}" for t, v in data[::step])
    dd = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{dd}/>'


out.append(f'<path d="M{XL} {Y0 - 140}V{Y0}H{XR + 5}" fill="none" stroke="{INK}"/>')
for v in (0, 5, 10, 15):
    out.append(f'<path d="M{XL} {Y0 - US * v:.0f}h-4" stroke="{INK}"/><text x="{XL - 8}" y="{Y0 - US * v + 5:.0f}" '
               f'text-anchor="end">{v}</text>')
for t in (0, 10, 20, 30):
    x = XL + (XR - XL) * t / 30
    out.append(f'<path d="M{x:.0f} {Y0}v4" stroke="{INK}"/><text x="{x:.0f}" y="{Y0 + 19}" text-anchor="middle">{t}</text>')
out.append(poly(raw, 25, BLUE, 1.8, "6 4"))
out.append(poly(smooth, 25, RED, 2.6))
out.append(f'<text x="{XL + 6}" y="{Y0 - 140}">load voltage, V</text>'
           f'<text x="{XR}" y="{Y0 + 37}" text-anchor="end">time, ms</text>')
out.append(f'<text x="{XR}" y="{Y0 - 140}" text-anchor="end" fill="{RED}">with capacitor</text>')
out.append("</svg>")

if __name__ == "__main__":
    print("working point", V0, diode(V0), "VT", VT)
    vals = [v for _, v in smooth]
    print("smoothed", max(vals), min(vals), "ripple", max(vals) - min(vals), "mean", sum(vals) / len(vals))
    rv = [v for t, v in raw if t < 0.02]
    print("mean without capacitor", sum(rv) / len(rv))
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
