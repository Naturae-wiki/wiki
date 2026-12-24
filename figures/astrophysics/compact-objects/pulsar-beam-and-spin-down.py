"""Pulsars: the lighthouse geometry, and the diagram of period against period derivative.

Left: a neutron star (not to scale) whose magnetic axis is tilted from the rotation axis; the beams along the
magnetic axis sweep a cone. Right: measured period P and slowing rate dP/dt of six pulsars (rounded values),
with lines of equal dipole field, B = 6.4e15 T sqrt(P dP/dt), and of equal characteristic age, P/(2 dP/dt).
Used by content/astrophysics/compact-objects/pulsars.md.

Writes a small hand-built SVG next to this script.
Run: python figures/astrophysics/compact-objects/pulsar-beam-and-spin-down.py
"""
from math import cos, log10, radians, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07D2B"
W, H = 660, 360
YEAR = 3.156e7
B_COEF = 6.4e15     # tesla, for I = 1e38 kg m2, R = 10 km, magnetic axis at right angles
PULSARS = [         # name, P (s), dP/dt, label offset and anchor
    ("Crab", 0.0334, 4.2e-13, 0, -10, "middle"),
    ("Vela", 0.0893, 1.25e-13, 9, 5, "start"),
    ("B1919+21", 1.337, 1.35e-15, 0, -9, "middle"),
    ("Hulse–Taylor", 0.059, 8.6e-18, 8, -10, "middle"),
    ("B1937+21", 0.00156, 1.05e-19, 2, -10, "start"),
    ("SGR 1806−20", 7.55, 5e-10, -9, 5, "end"),
]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


# --- Left: lighthouse ---
CX, CY, TILT, HALF, LONG = 116, 190, 40, 8, 125


def polar(r, deg):
    """Point at distance r from the star, deg clockwise from the rotation axis."""
    return f"{CX + r * sin(radians(deg)):.1f} {CY - r * cos(radians(deg)):.1f}"


for flip in (0, 180):
    a = TILT + flip
    out.append(f'<path d="M{CX} {CY}L{polar(LONG, a - HALF)}L{polar(LONG, a + HALF)}Z" fill="{OCHRE}" opacity="0.45"/>')
for size in (62, 100):          # dipole field lines r = size * sin^2(theta) about the magnetic axis
    for side in (1, -1):
        pts = [polar(size * sin(radians(t)) ** 2, TILT + side * t) for t in range(0, 181, 6)]
        out.append(f'<polyline points="{" ".join(p.replace(" ", ",") for p in pts)}" fill="none" stroke="{BLUE}" stroke-width="1.2"/>')
out.append(f'<path d="M{CX} {CY + 125}V{CY - 128}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="8 4"/>')
out.append(f'<path d="M{polar(LONG + 12, TILT + 180)}L{polar(LONG + 12, TILT)}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="3 3"/>')
out.append(f'<path d="M{CX - 24} {CY - 112}a24 7 0 0 0 48 0m-7 2l7 -3l3 7" fill="none" stroke="{INK}" stroke-width="1.5"/>')
out.append(f'<circle cx="{CX}" cy="{CY}" r="15" fill="{INK}"/>')
text(CX, 40, "rotation axis")
text(CX + 86, CY - 112, "beam", "middle", OCHRE)
text(CX - 60, CY + 128, "magnetic axis", "middle", RED)
text(CX + 62, CY + 84, "field lines", "middle", BLUE)

# --- Right: P - Pdot diagram ---
X0, X1, Y0, Y1 = 312, 646, 296, 30
P_RANGE, D_RANGE = (-3, 1.3), (-21, -9)


def px(lp):
    return X0 + (lp - P_RANGE[0]) / (P_RANGE[1] - P_RANGE[0]) * (X1 - X0)


def py(ld):
    return Y0 - (ld - D_RANGE[0]) / (D_RANGE[1] - D_RANGE[0]) * (Y0 - Y1)


def power(n):
    return "10" + str(n).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))


def guide(slope, c, color, dash):
    """Line ld = slope * lp + c, clipped to the frame."""
    pts = [(lp, slope * lp + c) for lp in [P_RANGE[0] + i * 0.01 for i in range(431)]]
    pts = [p for p in pts if D_RANGE[0] <= p[1] <= D_RANGE[1]]
    (a, b), (e, f) = pts[0], pts[-1]
    out.append(f'<path d="M{px(a):.1f} {py(b):.1f}L{px(e):.1f} {py(f):.1f}" stroke="{color}" stroke-width="1.3" stroke-dasharray="{dash}"/>')
    return pts


out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for lp, lab in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
    out.append(f'<path d="M{px(lp):.1f} {Y0}v5" stroke="{INK}"/>')
    text(px(lp), Y0 + 20, lab)
for ld in range(-21, -8, 3):
    out.append(f'<path d="M{X0} {py(ld):.1f}h-5" stroke="{INK}"/>')
    text(X0 - 8, py(ld) + 5, power(ld), "end")
for b in (4, 6, 8, 10):
    pts = guide(-1, 2 * (b - log10(B_COEF)), BLUE, "7 4")
    lp, ld = pts[0]
    text(px(lp) + 5, py(ld) + (24 if b == 10 else -4), f"{power(b)} T", "start", BLUE)
for t, lab in ((3, "10³ yr"), (6, "10⁶ yr"), (9, "10⁹ yr")):
    pts = guide(1, -log10(2 * YEAR) - t, RED, "2 4")
    lp, ld = pts[-130 if t == 9 else -1]
    text(px(lp) - 4, py(ld) + 24, lab, "end", RED)
for name, p, d, dx, dy, anchor in PULSARS:
    x, y = px(log10(p)), py(log10(d))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>')
    text(x + dx, y + dy, name, anchor)
    print(name, f"B = {B_COEF * (p * d) ** 0.5:.2g} T, age = {p / 2 / d / YEAR:.3g} yr")
text((X0 + X1) / 2, Y0 + 42, "period P (s)")
text(0, 0, "slowing rate dP/dt", extra=f' transform="translate(258 {(Y0 + Y1) / 2:.0f}) rotate(-90)"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
