"""The Wronskian as an area in the phase plane, for the damped oscillator y'' + 2 gamma y' + omega0^2 y = 0.

Left: the phase-plane vectors (y, y') of the two solutions y1 = exp(-gamma t) cos(omega t) and
y2 = exp(-gamma t) sin(omega t), with omega^2 = omega0^2 - gamma^2, at t = 0, 1 and 2 (in units of
1/omega0); the parallelogram they span has signed area W = y1 y2' - y2 y1'. Right: W(t) worked out as
that determinant (markers) on top of Abel's prediction W(0) exp(-2 gamma t) (curve).
Used by content/differential-equations/ordinary-differential-equations/wronskian.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/differential-equations/ordinary-differential-equations/wronskian-phase-area.py
"""
from math import cos, sin, exp, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
OMEGA0, GAMMA = 1.0, 0.25
OMEGA = sqrt(OMEGA0**2 - GAMMA**2)
TIMES = [(0.0, RED, ""), (1.0, BLUE, "6 3"), (2.0, GREEN, "2 3")]


def sol(t):
    """(y1, y1', y2, y2') at time t."""
    e = exp(-GAMMA * t)
    c, s = cos(OMEGA * t), sin(OMEGA * t)
    return (e * c, e * (-GAMMA * c - OMEGA * s), e * s, e * (-GAMMA * s + OMEGA * c))


def wr(t):
    y1, d1, y2, d2 = sol(t)
    return y1 * d2 - y2 * d1


# left panel: phase plane centred at (165, 150), 100 px per unit
CX, CY, S = 165, 150, 100


def P(u, v):
    return round(CX + S * u), round(CY - S * v)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
out.append(f'<path d="M{CX - 125} {CY}H{CX + 125}M{CX} {CY + 105}V{CY - 125}" stroke="{INK}" fill="none"/>')
for t, col, dash in TIMES:
    y1, d1, y2, d2 = sol(t)
    a, b, c, d = P(0, 0), P(y1, d1), P(y1 + y2, d1 + d2), P(y2, d2)
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polygon points="{a[0]},{a[1]} {b[0]},{b[1]} {c[0]},{c[1]} {d[0]},{d[1]}" '
               f'fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-width="2"{st}/>')
    for q, shape in ((b, "c"), (d, "s")):
        if shape == "c":
            out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="4" fill="{col}"/>')
        else:
            out.append(f'<rect x="{q[0] - 4}" y="{q[1] - 4}" width="8" height="8" fill="{col}"/>')
out.append(f'<text x="{CX + 128}" y="{CY + 4}">y</text>')
out.append(f'<text x="{CX + 6}" y="{CY - 128}">y′</text>')
out.append(f'<text x="20" y="272">● solution 1   ■ solution 2</text>')

# right panel: W(t)
X0, X1, Y0, Y1 = 400, 640, 250, 40
TM = 6.0


def Q(t, w):
    return round(X0 + (X1 - X0) * t / TM), round(Y0 - (Y0 - Y1) * w / 1.0)


out.append(f'<path d="M{X0} {Y1 - 5}V{Y0}H{X1}" stroke="{INK}" fill="none"/>')
ticks = "".join(f"M{Q(t, 0)[0]} {Y0}v4" for t in range(7)) + "".join(f"M{X0} {Q(0, w / 4)[1]}h-4" for w in range(5))
out.append(f'<path d="{ticks}" stroke="{INK}"/>')
pts = " ".join(f"{Q(i * TM / 60, OMEGA * exp(-2 * GAMMA * i * TM / 60))[0]},{Q(i * TM / 60, OMEGA * exp(-2 * GAMMA * i * TM / 60))[1]}" for i in range(61))
out.append(f'<polyline points="{pts}" fill="none" stroke="{OCHRE}" stroke-width="2"/>')
for i in range(13):
    t = i * 0.5
    q = Q(t, wr(t))
    out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="3.5" fill="none" stroke="{INK}" stroke-width="1.5"/>')
for t, col, dash in TIMES:
    q = Q(t, wr(t))
    out.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="6" fill="none" stroke="{col}" stroke-width="2"/>')
for t in range(7):
    out.append(f'<text x="{Q(t, 0)[0]}" y="{Y0 + 17}" text-anchor="middle">{t}</text>')
for w in range(5):
    out.append(f'<text x="{X0 - 8}" y="{Q(0, w / 4)[1] + 4}" text-anchor="end">{w / 4:g}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}" text-anchor="middle">time ω₀t</text>')
out.append(f'<text transform="translate(355 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">Wronskian W / ω₀</text>')
out.append(f'<text x="470" y="70" fill="{OCHRE}">curve: W(0) exp(−2γt)</text>')
out.append(f'<text x="470" y="88">○ y₁y₂′ − y₂y₁′</text>')
out.append(f'<text x="20" y="290">ω₀t = 0 (solid), 1 (dashed), 2 (dotted); γ = ω₀/4</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
