"""Matsubara frequencies and imaginary-time correlation functions.

Left: the plane of the complex energy z (times beta). Bosonic frequencies 2 pi n and fermionic
frequencies (2n + 1) pi lie on the imaginary axis; the propagator of a mode of energy omega has
poles at z = +omega and z = -omega on the real axis. Right: the free correlation function of a
boson mode, times 2 omega, which repeats with period beta, and that of a fermion level, which
changes sign after beta and jumps by one at each multiple of beta (beta omega = beta xi = 2).
Used by content/quantum-field-theory/finite-temperature-and-statistical-qft/matsubara-formalism.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/finite-temperature-and-statistical-qft/matsubara-frequencies.py
"""
from math import cosh, exp, pi, sinh
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 680, 330
CX, CY, S = 165, 160, 13.0       # left: origin and pixels per unit of beta z
RX0, RX1, RY, RS = 400, 660, 160, 80   # right: columns of tau = -beta, +beta; row of 0; pixels per unit
X = 2.0                          # beta omega = beta xi


def boson(t):
    """2 omega Delta(tau) with t = tau / beta in [-1, 1]."""
    return cosh(X * (0.5 - abs(t))) / sinh(X / 2)


def fermion(t):
    """Correlation function of a fermion level, minus sign included for t < 0."""
    g = lambda u: exp(-X * u) / (1 + exp(-X))
    return g(t) if t > 0 else -g(t + 1)


# Checks: periodicity, antiperiodicity, and the Matsubara sums at tau = 0 (boson) and 1/2 (fermion).
assert abs(boson(-0.3) - boson(0.7)) < 1e-12 and abs(fermion(-0.3) + fermion(0.7)) < 1e-12
s = sum(1 / ((2 * pi * n) ** 2 + X * X) for n in range(-100000, 100001)) * 2 * X
assert abs(s - boson(0)) < 1e-5


def it(s):
    """Symbols stay upright: some renderers misplace tspans in centred text."""
    return s


def tx(t):
    return RX0 + (t + 1) / 2 * (RX1 - RX0)


def line(f, a, b, n=40):
    pts = " ".join(f"{tx(a + (b - a) * i / n):.1f},{RY - RS * f(a + (b - a) * i / n):.1f}" for i in range(n + 1))
    return f'<polyline points="{pts}"'


o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<g fill="none" stroke="{INK}">',
     f'<path d="M25 {CY}H310M{CX} 24V296"/>']
for sg in (1, -1):               # contour on both sides of the imaginary axis, counterclockwise
    x = CX + sg * 13
    y0, y1 = (292, 36) if sg > 0 else (36, 292)
    o.append(f'<path d="M{x} {y0}V{y1}" stroke-dasharray="6 4"/>')
    for ya in (118, 232):
        o.append(f'<path d="M{x - 4} {ya + 4 * sg}L{x} {ya - 4 * sg}L{x + 4} {ya + 4 * sg}"/>')
o.append("</g>")
for n in range(-9, 10):
    y = CY - S * pi * n
    if not 34 < y < 294:
        continue
    if n % 2 == 0:
        o.append(f'<circle cx="{CX}" cy="{y:.1f}" r="5" fill="{BLUE}"/>')
    else:
        o.append(f'<rect x="{CX - 4.5}" y="{y - 4.5:.1f}" width="9" height="9" fill="white" stroke="{RED}" stroke-width="2"/>')
for sg in (1, -1):
    x = CX + sg * 6.2 * S
    o.append(f'<path d="M{x - 5:.1f} {CY - 5}l10 10m0 -10l-10 10" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<text x="{x:.1f}" y="{CY + 22}" text-anchor="middle">{"" if sg > 0 else "−"}{it("ω")}</text>')
for n, lab in ((1, "iπ/β"), (2, "2iπ/β"), (3, "3iπ/β"), (0, "0")):
    o.append(f'<text x="{CX - 20}" y="{CY - S * pi * n + (4 if n else 18):.1f}" text-anchor="end">{lab}</text>')
o.append(f'<text x="308" y="{CY - 8}" text-anchor="end">Re {it("z")}</text>')
o.append(f'<text x="{CX}" y="17" text-anchor="middle">Im {it("z")}</text>')
o.append(f'<circle cx="212" cy="50" r="5" fill="{BLUE}"/><text x="223" y="54">bosons</text>')
o.append(f'<rect x="207.5" y="65.5" width="9" height="9" fill="white" stroke="{RED}" stroke-width="2"/><text x="223" y="74">fermions</text>')
o.append(f'<path d="M207 89l10 10m0 -10l-10 10" stroke="{INK}" stroke-width="2.5"/><text x="223" y="98">poles of the</text><text x="223" y="112">propagator</text>')
o.append(f'<text x="{CX}" y="318" text-anchor="middle">plane of the complex energy {it("z")}</text>')

# right panel
o.append(f'<g fill="none" stroke="{INK}"><path d="M{RX0} 30V282M{RX0} {RY}H{RX1}"/>')
o.append('<path d="' + "".join(f"M{RX0} {RY - RS * v}h-4" for v in (-1, 0, 1)) + '"/>')
o.append(f'<path d="M{tx(0)} 30V282M{tx(1)} 30V282" stroke-dasharray="1 4"/></g>')
for a, b in ((-1, 0), (0, 1)):
    o.append(line(boson, a, b) + f' fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    e = 1e-9
    o.append(line(fermion, a + e, b - e if b == 0 else b) + f' fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 4"/>')
o.append(f'<path d="M{tx(0)} {RY - RS * fermion(1e-9):.1f}V{RY - RS * fermion(-1e-9):.1f}" stroke="{RED}" stroke-dasharray="2 3"/>')
for v in (-1, 0, 1):
    o.append(f'<text x="{RX0 - 8}" y="{RY - RS * v + 4}" text-anchor="end">{str(v).replace("-", "−")}</text>')
for t, lab in ((-1, "−β"), (0, "0"), (1, "β")):
    o.append(f'<text x="{tx(t):.0f}" y="299" text-anchor="middle">{lab}</text>')
o.append(f'<text x="{(RX0 + RX1) / 2}" y="318" text-anchor="middle">imaginary time {it("τ")}</text>')
o.append(f'<text x="{tx(-.5):.0f}" y="66" text-anchor="middle" fill="{BLUE}">boson, periodic</text>')
o.append(f'<text x="{tx(-.5):.0f}" y="262" text-anchor="middle" font-size="11" fill="{RED}">fermion, changes sign</text>')
o.append(f'<text transform="translate(362 {RY}) rotate(-90)" text-anchor="middle">correlation function</text>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
