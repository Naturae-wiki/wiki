"""Scales of the chiral expansion and the lowest-order pion-pion amplitudes.

Left: masses (MeV) of the pions, kaons, eta, rho and nucleons and the loop scale 4 pi F. Right: S-wave
amplitudes at lowest order, t00 = (2s - m^2)/(32 pi F^2) and t20 = (2m^2 - s)/(32 pi F^2), against the
centre-of-mass energy, with the limit 1/2 on the size of the real part and, at threshold, the values
0.220 and -0.0444 of Colangelo, Gasser and Leutwyler (hep-ph/0103088).
Used by content/quantum-field-theory/symmetries-and-anomalies/chiral-lagrangians.md.

Writes a small hand-built SVG next to this script.
"""
from math import pi
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 660, 310
M, F = 139.57, 92.1
Y0, Y1 = 262, 22
X0, X1, E0, E1 = 380, 640, 250, 600
T0, T1 = -0.4, 0.9


def ly(m):
    return Y0 - m / 1250 * (Y0 - Y1)


def px(e):
    return X0 + (e - E0) / (E1 - E0) * (X1 - X0)


def py(t):
    return Y0 - (t - T0) / (T1 - T0) * (Y0 - Y1)


def t00(e):
    return (2 * e * e - M * M) / (32 * pi * F * F)


def t20(e):
    return (2 * M * M - e * e) / (32 * pi * F * F)


def it(s):
    return s    # plain: some renderers misplace styled spans inside centred text


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}"><path d="M60 {Y1}V{Y0}H300"/>']
out.append('<path d="' + "".join(f"M60 {ly(m):.1f}h-4" for m in range(0, 1201, 200)) + '"/>')
LEVELS = [(138.0, "pions 138", BLUE, ""), (495.6, "kaons 496", BLUE, ""), (547.9, "eta 548", BLUE, ""),
          (775.3, "rho 775", RED, "7 3"), (938.9, "nucleons 939", RED, "7 3"), (4 * pi * F, f"4π{it('F')} = 1157", GREEN, "2 3")]
for m, _, c, d in LEVELS:
    out.append(f'<path d="M80 {ly(m):.1f}H170" stroke="{c}" stroke-width="2.4"' + (f' stroke-dasharray="{d}"' if d else "") + "/>")
zero = f"{py(0):.1f}"
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}"/><path d="M{X0} {zero}H{X1}" stroke-width=".7"/>')
out.append('<path d="' + "".join(f"M{px(e):.1f} {Y0}v4" for e in range(300, 601, 100))
           + "".join(f"M{X0} {py(k / 5):.1f}h-4" for k in range(-2, 5)) + '"/>')
out.append(f'<path d="M{X0} {py(.5):.1f}H{X1}" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="2 3"/>')
es = [2 * M + (E1 - 2 * M) * i / 30 for i in range(31)]
out.append('<polyline points="' + " ".join(f"{px(e):.1f},{py(t00(e)):.1f}" for e in es) + f'" stroke="{RED}" stroke-width="2.2"/>')
out.append('<polyline points="' + " ".join(f"{px(e):.1f},{py(t20(e)):.1f}" for e in es) + f'" stroke="{BLUE}" stroke-width="2.2" stroke-dasharray="8 4"/>')
out.append("</g>")
out.append(f'<circle cx="{px(2 * M):.1f}" cy="{py(.220):.1f}" r="4" fill="{RED}"/>')
out.append(f'<rect x="{px(2 * M) - 3.6:.1f}" y="{py(-.0444) - 3.6:.1f}" width="7.2" height="7.2" fill="{BLUE}"/>')
for m, t, c, _ in LEVELS:
    dy = 12 if m == 495.6 else (0 if m == 547.9 else 4)
    out.append(f'<text x="178" y="{ly(m) + dy:.1f}" fill="{c}">{t}</text>')
out.append('<g text-anchor="end">' + "".join(f'<text x="52" y="{ly(m) + 4:.1f}">{m}</text>' for m in range(0, 1201, 200)))
out.append("".join(f'<text x="{X0 - 7}" y="{py(k / 5) + 4:.1f}">{f"{k / 5:.1f}".replace("-", "−")}</text>' for k in range(-2, 5)) + "</g>")
out.append(f'<text x="{px(395):.1f}" y="{py(.62):.1f}" fill="{RED}" text-anchor="middle">isospin 0</text>')
out.append(f'<text x="{px(430):.1f}" y="{py(-.27):.1f}" fill="{BLUE}" text-anchor="middle">isospin 2</text>')
out.append(f'<text x="{px(258):.1f}" y="{py(.5) - 6:.1f}" fill="{GREEN}">limit 1/2</text>')
out.append('<g text-anchor="middle">' + "".join(f'<text x="{px(e):.1f}" y="{Y0 + 17}">{e}</text>' for e in range(300, 601, 100)))
out.append(f'<text x="{(X0 + X1) / 2:.0f}" y="{Y0 + 38}">centre-of-mass energy √{it("s")} (MeV)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) / 2:.0f}) rotate(-90)">mass (MeV)</text>')
out.append(f'<text transform="translate(338 {(Y0 + Y1) / 2:.0f}) rotate(-90)">S-wave amplitude</text></g></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
