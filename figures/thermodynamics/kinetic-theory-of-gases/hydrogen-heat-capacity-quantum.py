"""Molar heat capacity of hydrogen gas computed from its quantized rotations and vibration.

Rotation: energies k*THETA_R*J(J+1) with degeneracy 2J+1; a quarter of the molecules (para) have
even J only and three quarters (ortho) odd J only, a mixture that does not convert during the
measurement. Vibration: harmonic oscillator with quantum k*THETA_V. Dissociation is left out.
Used by content/thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/kinetic-theory-of-gases/hydrogen-heat-capacity-quantum.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 660, 340
THETA_R, THETA_V = 85.3, 5987.0         # kelvins; from B = 59.3 /cm and the 4161 /cm transition
X0, X1, Y0, Y1 = 62, 560, 282, 30       # the plot
T_MIN, T_MAX, C_MIN, C_MAX = 20.0, 6000.0, 1.0, 4.0


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript, then back to the baseline."""
    return f'<tspan dy="4" font-size="9">{s}</tspan><tspan dy="-4">\u200b</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def path(d, color=INK, width=1.0, dash="", extra=""):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dashes}{extra}/>'


def line(points, *style):
    """Polyline through pixel points, with the style arguments of path()."""
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), *style)


out = []

def rotor(T, js):
    """Heat capacity / R of rotors restricted to the quantum numbers js: energy variance / (kT)^2."""
    levels = [((2 * j + 1) * exp(-THETA_R * j * (j + 1) / T), THETA_R * j * (j + 1) / T) for j in js]
    z = sum(w for w, _ in levels)
    mean = sum(w * e for w, e in levels) / z
    return sum(w * e * e for w, e in levels) / z - mean**2


def rotation(T):
    return 0.25 * rotor(T, range(0, 60, 2)) + 0.75 * rotor(T, range(1, 60, 2))


def vibration(T):
    x = THETA_V / T
    return x * x * exp(-x) / (1 - exp(-x)) ** 2


def at(T, c):
    """Temperature (log scale) and heat capacity / R -> pixels."""
    return (X0 + log(T / T_MIN) / log(T_MAX / T_MIN) * (X1 - X0),
            Y0 - (c - C_MIN) / (C_MAX - C_MIN) * (Y0 - Y1))


ts = [T_MIN * (T_MAX / T_MIN) ** (i / 70) for i in range(71)]
lower = [at(T, 1.5) for T in ts]
middle = [at(T, 1.5 + rotation(T)) for T in ts]
upper = [at(T, 1.5 + rotation(T) + vibration(T)) for T in ts]


def band(top, bottom, color):
    pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in top + bottom[::-1])
    return f'<polygon points="{pts}" fill="{color}" fill-opacity="0.22"/>'


out.append(band(lower, [(X0, Y0), (X1, Y0)], BLUE))
out.append(band(middle, lower, GREEN))
out.append(band(upper, middle, OCHRE))
ticks = "".join(f"M{at(T, 1)[0]:.1f} {Y0}v5" for T in (20, 50, 100, 200, 500, 1000, 2000, 5000))
ticks += "".join(f"M{X0} {at(20, c)[1]:.1f}h-5" for c in (1, 1.5, 2, 2.5, 3, 3.5, 4))
out.append(path(f"M{X0} {Y1}V{Y0}H{X1}" + ticks))
for T in (20, 50, 100, 200, 500, 1000, 2000, 5000):
    out.append(text(at(T, 1)[0], Y0 + 19, T, "middle"))
for c in (1, 1.5, 2, 2.5, 3, 3.5, 4):
    out.append(text(X0 - 9, at(20, c)[1] + 4, c, "end"))
for c, lab in ((1.5, "3/2"), (2.5, "5/2"), (3.5, "7/2")):
    y = at(20, c)[1]
    out.append(line([(X0, y), (X1, y)], INK, 0.9, "6 4"))
    out.append(text(X1 + 8, y + 4, f'{it("f")} / 2 = {lab}'))
out.append(line(upper, INK, 2.4))
out.append(text(X0 + 6, at(20, 3.5)[1] - 8, "classical prediction, all 7 quadratic terms"))
x, y = at(300, 1.5 + rotation(300))
out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{RED}"/>')
out.append(text(x, y - 26, "300 K: 2.46", "middle", RED))
out.append(path(f"M{x:.1f} {y - 21:.1f}V{y - 7:.1f}", RED))
out.append(text(at(330, 1)[0], at(20, 1.2)[1], "translation", "middle", BLUE))
out.append(text(at(520, 1)[0], at(20, 1.95)[1], "rotation", "middle", GREEN))
out.append(text(at(3300, 1)[0], at(20, 2.68)[1], "vibration", "middle", OCHRE))
out.append(text((X0 + X1) / 2, Y0 + 42, "temperature T (K), logarithmic scale", "middle"))
out.append(text(16, 16, f'molar heat capacity {it("C")}{sub("V")} / {it("R")}'))

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")
