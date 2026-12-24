"""Stopping power of protons in liquid water from the Bethe formula, and the Bragg curve.

Left: mass stopping power against the proton's beta*gamma (log-log), with the kinetic energy
marked along the top. It falls as 1/beta^2, reaches a broad minimum near beta*gamma = 3.3 and
then rises slowly (the density-effect correction, which flattens this rise, is left out).
Right: stopping power against depth for a 150 MeV proton in water, in the continuous slowing
down approximation (dashed) and averaged over Bohr's range straggling (solid).
Constants: K = 0.307075 MeV cm^2/mol and the Bethe formula as in the Particle Data Group review;
I = 75 eV and Z/A = 10/18.015 for water, as in the NIST PSTAR tables.
Used by content/nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/radiation-matter-interaction/bethe-stopping-power-and-bragg-peak.py
"""
from math import exp, log, log10, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
K, ME, MP = 0.307075, 0.51099895, 938.27208816   # MeV cm^2/mol, MeV, MeV
ZA, I = 10 / 18.01528, 75e-6                       # water: Z/A in mol/g, I in MeV
T0 = 150.0                                         # MeV, beam energy of the right panel


def stopping(t):
    """Mass stopping power in MeV cm^2/g of a proton of kinetic energy t (MeV), Bethe, no delta."""
    g = 1 + t / MP
    b2 = 1 - 1 / g**2
    w = 2 * ME * b2 * g * g / (1 + 2 * g * ME / MP + (ME / MP) ** 2)
    return K * ZA / b2 * (0.5 * log(2 * ME * b2 * g * g * w / I**2) - b2)


def bohr(t):
    """Bohr energy-straggling variance per unit length, MeV^2 per g/cm^2."""
    g = 1 + t / MP
    b2 = 1 - 1 / g**2
    return K * ME * ZA * (1 - b2 / 2) / (1 - b2)


# --- Slow the proton down in small energy steps: depth x(T) and range straggling ---
steps = 4000
ts = [T0 * (1.0 / T0) ** (k / steps) for k in range(steps + 1)]   # 150 MeV down to 1 MeV
depth, var = [0.0], 0.0
for a, b in zip(ts, ts[1:]):
    tm = sqrt(a * b)
    depth.append(depth[-1] + (a - b) / stopping(tm))
    var += (a - b) * bohr(tm) / stopping(tm) ** 3
RANGE, SIG = depth[-1], sqrt(var)


def ideal(x):
    """CSDA stopping power at depth x (cm), zero beyond the end of the track."""
    if x >= depth[-1]:
        return 0.0
    k = next(i for i, d in enumerate(depth) if d > x)
    return stopping(ts[k])


def straggled(x):
    """Ideal curve averaged over a Gaussian spread of ranges of width SIG."""
    tot = norm = 0.0
    for j in range(-40, 41):
        u = j / 10
        wgt = exp(-u * u / 2)
        tot += wgt * ideal(x + u * SIG)
        norm += wgt
    return tot / norm


W, H = 680, 300
X0, X1, Y0, Y1 = 62, 300, 250, 40        # left panel box
U0, U1 = 400, 650                        # right panel x range (same rows)
BG = (0.05, 100.0)                       # beta*gamma range, left
SL = (1.0, 300.0)                        # stopping power range, left (MeV cm^2/g)
XD, SD = 18.0, 45.0                      # right: depth to 18 cm, stopping power to 45


def lx(bg):
    return round(X0 + (log10(bg) - log10(BG[0])) / (log10(BG[1]) - log10(BG[0])) * (X1 - X0))


def ly(s):
    return round(Y0 - (log10(s) - log10(SL[0])) / (log10(SL[1]) - log10(SL[0])) * (Y0 - Y1))


def rx(x):
    return round(U0 + x / XD * (U1 - U0))


def ry(s):
    return round(Y0 - min(s, SD) / SD * (Y0 - Y1))


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def t_of_bg(bg):
    return (sqrt(1 + bg * bg) - 1) * MP


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
# axes and ticks
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}M{U0} {Y1}V{Y0}H{U1}"/>')
tk = "".join(f"M{lx(v)} {Y0}v4" for v in (0.1, 1, 10, 100))
tk += "".join(f"M{X0} {ly(v)}h-4" for v in (1, 10, 100))
tk += "".join(f"M{rx(v)} {Y0}v4" for v in range(0, 19, 3))
tk += "".join(f"M{U0} {ry(v)}h-4" for v in range(0, 41, 10))
out.append(f'<path d="{tk}"/>')
# minimum of the left curve
bgs = [10 ** (log10(BG[0]) + k / 300 * (log10(BG[1]) - log10(BG[0]))) for k in range(301)]
svals = [stopping(t_of_bg(b)) for b in bgs]
kmin = min(range(len(svals)), key=svals.__getitem__)
BGMIN, SMIN = bgs[kmin], svals[kmin]
pts = " ".join(f"{lx(b)},{ly(s)}" for b, s in zip(bgs, svals) if s <= SL[1])
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M{lx(BGMIN)} {ly(SMIN) - 4}V{Y0}" stroke-dasharray="3 3"/>')
# right: ideal (dashed) and straggled (solid)
xs = [k * 0.5 for k in range(28)] + [14 + k * 0.025 for k in range(161)] + [18.0]
pi_ = " ".join(f"{rx(x)},{ry(ideal(x))}" for x in xs if x < RANGE)
pi_ += f" {rx(RANGE)},{Y1} {rx(RANGE)},{Y0}"
ps = " ".join(f"{rx(x)},{ry(straggled(x))}" for x in xs)
out.append(f'<polyline points="{pi_}" stroke="{OCHRE}" stroke-width="1.5" stroke-dasharray="5 3"/>')
out.append(f'<polyline points="{ps}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{rx(RANGE)} {Y0}V{Y1 + 10}" stroke="{INK}" stroke-dasharray="2 3"/>')
# legend lines
out.append(f'<path d="M{U0 + 12} {Y1 + 4}h26" stroke="{OCHRE}" stroke-width="1.5" '
           f'stroke-dasharray="5 3"/><path d="M{U0 + 12} {Y1 + 22}h26" stroke="{RED}" '
           f'stroke-width="2"/>')
out.append("</g>")
out.append(f'<circle cx="{lx(BGMIN)}" cy="{ly(SMIN)}" r="4" fill="{BLUE}"/>')

out.append('<g text-anchor="middle">')
for v, s in ((0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
    out.append(f'<text x="{lx(v)}" y="{Y0 + 17}">{s}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 38}">βγ of the proton</text>')
for v in range(0, 19, 3):
    out.append(f'<text x="{rx(v)}" y="{Y0 + 17}">{v}</text>')
out.append(f'<text x="{(U0 + U1) // 2}" y="{Y0 + 38}">depth in water (cm)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'stopping power (MeV cm²/g)</text>')
out.append(f'<text transform="translate({U0 - 40} {(Y0 + Y1) // 2}) rotate(-90)">'
           f'stopping power (MeV cm²/g)</text>')
# kinetic energies along the top of the left panel
for t, s in ((1, "1 MeV"), (100, "100 MeV"), (10000, "10 GeV")):
    bg = sqrt((1 + t / MP) ** 2 - 1)
    out.append(f'<text x="{lx(bg)}" y="{Y1 - 8}" font-size="10">{s}</text>')
    out.append(f'<path d="M{lx(bg)} {Y1 - 4}v6" stroke="{INK}"/>')
out.append("</g>")
out.append('<g text-anchor="end">')
for v in (1, 10, 100):
    out.append(f'<text x="{X0 - 7}" y="{ly(v) + 4}">{v}</text>')
for v in range(0, 41, 10):
    out.append(f'<text x="{U0 - 7}" y="{ry(v) + 4}">{v}</text>')
out.append("</g>")
out.append(f'<text x="{lx(0.15)}" y="{ly(60)}" fill="{BLUE}">∝ 1/{it("β")}²</text>')
out.append(f'<text x="{lx(BGMIN) - 50}" y="{ly(SMIN) - 30}" font-size="11">minimum, '
           f'{it("βγ")} ≈ {BGMIN:.1f}</text>')
out.append(f'<text x="{lx(BGMIN) + 6}" y="{ly(SMIN) + 18}" font-size="11">'
           f'{SMIN:.1f} MeV cm²/g</text>')
out.append(f'<text x="{U0 + 44}" y="{Y1 + 8}" font-size="11">no straggling (CSDA)</text>')
out.append(f'<text x="{U0 + 44}" y="{Y1 + 26}" font-size="11">with range straggling</text>')
out.append(f'<text x="{U0 + 44}" y="{Y1 + 44}" font-size="11">150 MeV protons</text>')
out.append(f'<text x="{rx(RANGE) - 4}" y="{Y0 - 6}" font-size="11" text-anchor="end">'
           f'range {RANGE:.1f} cm</text>')
out.append(f'<text x="{rx(1)}" y="{ry(ideal(1.0)) - 8}" font-size="11">plateau</text>')
out.append(f'<text x="{rx(RANGE) + 6}" y="{ry(SD) + 50}" font-size="11" fill="{RED}">Bragg</text>')
out.append(f'<text x="{rx(RANGE) + 6}" y="{ry(SD) + 64}" font-size="11" fill="{RED}">peak</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"range {RANGE:.3f} cm, straggling {SIG:.3f} cm, minimum {SMIN:.3f} at bg {BGMIN:.2f}, "
      f"peak/entrance {max(straggled(x) for x in xs) / stopping(T0):.2f}")
