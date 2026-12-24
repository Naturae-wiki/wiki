"""Chemical potential and heat capacity of an ideal Fermi gas in three dimensions.

Left: mu / eps_F against T / T_F, from the exact condition of fixed particle number, with the
Sommerfeld result 1 - (pi^2/12)(T/T_F)^2. Right: heat capacity per particle in units of k_B, exact,
with the Sommerfeld line (pi^2/2) T/T_F and the classical value 3/2.
Used by content/statistical-mechanics/quantum-statistics/degenerate-fermi-gas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/statistical-mechanics/quantum-statistics/degenerate-fermi-gas-temperature.py
"""
from math import exp, pi, sqrt
from pathlib import Path
from re import sub as replace

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 310
Y0, Y1 = 256, 30                    # pixel rows of the bottom and the top of both plots


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def sub(s):
    """Subscript."""
    return f'<tspan dy="3" font-size="9">{s}</tspan><tspan dy="-3">\u200b</tspan>'


def width(s):
    """Approximate width in pixels of a label at 12 px, without its markup."""
    return 6.9 * len(replace("<[^>]*>|\u200b", "", s))


def text(x, y, s, anchor="start", fill=INK, bg=0):
    """Label at (x, y); bg is the width of a white box drawn behind it."""
    box = ""
    if bg:
        left = {"start": x, "middle": x - bg / 2, "end": x - bg}[anchor]
        box = f'<rect x="{left - 2:.1f}" y="{y - 11:.1f}" width="{bg + 4}" height="15" fill="#fff"/>'
    if "<" in s and anchor != "start":  # some viewers misplace anchored text that contains tspans
        x -= width(s) / (2 if anchor == "middle" else 1)
        anchor = "start"
    return f'{box}<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}">{s}</text>'


def path(points, color=INK, dash="", width=2):
    """Polyline through pixel points."""
    d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{extra}/>'


def axes(xa, xb, fx, fy, xticks, yticks, xlabel, ylabel, yx):
    """Axes of one plot, with ticks, numbers and labels; yx is the column of the vertical label."""
    d = f"M{xa} {Y1 - 8}V{Y0}H{xb}" + "".join(f"M{fx(v):.1f} {Y0}v4" for v in xticks)
    d += "".join(f"M{xa} {fy(v):.1f}h-4" for v in yticks)
    s = [f'<path d="{d}" fill="none" stroke="{INK}"/>']
    s += [text(fx(v), Y0 + 17, f"{v:g}".replace("-", "−"), "middle") for v in xticks]
    s += [text(xa - 8, fy(v) + 4, f"{v:g}".replace("-", "−"), "end") for v in yticks]
    s.append(text((xa + xb) / 2, Y0 + 40, xlabel, "middle"))
    s.append(f'<text transform="translate({yx} {(Y0 + Y1 + width(ylabel)) / 2:.0f}) rotate(-90)">'
             f'{ylabel}</text>')
    return s


def dot(x, y, color, r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


XA, XB, XC, XD = 62, 330, 412, 664  # columns of both plots


def fermi_integral(p, eta):
    """Integral of x^p / (exp(x - eta) + 1) over x > 0, by Simpson's rule in s = sqrt(x)."""
    top, n = sqrt(max(eta, 0) + 40), 800
    h = top / n
    total = 0.0
    for i in range(n + 1):
        s = i * h
        weight = 1 if i in (0, n) else (4 if i % 2 else 2)
        total += weight * 2 * s ** (2 * p + 1) / (exp(s * s - eta) + 1)
    return total * h / 3


def gas(eta):
    """T/T_F, mu/eps_F and C_V/(N k_B) for a given eta = mu / kT."""
    a, b = fermi_integral(0.5, eta), fermi_integral(1.5, eta)
    d = fermi_integral(-0.5, eta) / 2          # derivative of a with respect to eta
    t = (1.5 * a) ** (-2 / 3)
    return t, eta * t, 2.5 * b / a - 2.25 * a / d


def lx(t):
    return XA + t / 1.2 * (XB - XA)


def ly(m):
    return Y0 - (m + 0.4) / 1.6 * (Y0 - Y1)


def rx(t):
    return XC + t / 1.2 * (XD - XC)


def ry(c):
    return Y0 - c / 1.8 * (Y0 - Y1)


etas = [40, 25, 18, 14, 11, 9, 7.5, 6.2, 5.2, 4.4, 3.7, 3.1, 2.6, 2.1, 1.7, 1.3, 1, 0.7, 0.4, 0.2, 0,
        -0.15, -0.3]
rows = [gas(e) for e in etas]
temp = f'temperature {it("T")} / {it("T")}{sub("F")}'
out += axes(XA, XB, lx, ly, (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2), (-0.4, 0, 0.4, 0.8, 1.2), temp,
            f'chemical potential {it("μ")} / {it("ε")}{sub("F")}', 18)
out += axes(XC, XD, rx, ry, (0, 0.2, 0.4, 0.6, 0.8, 1, 1.2), (0, 0.5, 1, 1.5), temp,
            f'{it("C")}{sub("V")} per particle / {it("k")}{sub("B")}', 374)

# --- Left: chemical potential ---
out.append(path([(XA, ly(0)), (XB, ly(0))], INK, "1 3", 1))
out.append(path([(lx(t), ly(1 - pi**2 / 12 * t * t)) for t in (i / 20 for i in range(25))], BLUE, "7 4"))
out.append(path([(lx(0), ly(1))] + [(lx(t), ly(m)) for t, m, _ in rows], RED))
t0 = gas(0)[0]
out.append(dot(lx(t0), ly(0), RED))
out.append(text(lx(t0) - 4, ly(0) + 19, f'{it("μ")} = 0 at {t0:.2f} {it("T")}{sub("F")}', "end", RED))
out.append(text(lx(0.86), ly(0.62), "Sommerfeld", "start", BLUE))
out.append(text(lx(0.30), ly(0.62), "exact", "start", RED))

# --- Right: heat capacity ---
out.append(path([(XC, ry(1.5)), (XD, ry(1.5))], INK, "2 3", 1.5))
out.append(path([(rx(0), ry(0)), (rx(0.34), ry(pi**2 / 2 * 0.34))], BLUE, "7 4"))
out.append(path([(rx(0), ry(0))] + [(rx(t), ry(c)) for t, _, c in rows], RED))
out.append(text(XD - 2, ry(1.5) - 7, "classical 3/2", "end"))
out.append(text(rx(0.25), ry(0.62), "exact", "start", RED))
out.append(text(rx(0.1) + 62, ry(0.25), f"dashed: (π²/2) {it('T')}/{it('T')}{sub('F')}", "start", BLUE))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
