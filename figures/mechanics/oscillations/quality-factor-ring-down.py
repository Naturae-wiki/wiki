"""Free decay of oscillators with different Q, counted in cycles.

Left: x(t) for Q = 5 and Q = 25, released from rest; the dashed envelopes reach 1/e of the
initial amplitude after about Q/pi cycles. Right: energy on a logarithmic scale against the
number of cycles, straight lines whose slope gives Q; dots, 1/535 after Q cycles.
Used by content/mechanics/oscillations/quality-factor.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/mechanics/oscillations/quality-factor-ring-down.py
"""
from math import cos, exp, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1, dash="", fill="none"):
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{style}/>')


def poly(points, color=INK, width=2, dash=""):
    path("M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points), color, width, dash)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

CASES = [(5, RED, "6 3"), (25, BLUE, "")]
X0, X1, NMAX = 52, 330, 12


def tx(n):
    return X0 + n / NMAX * (X1 - X0)


# --- Left: x against omega_0 t / 2 pi ---
for yc, (q, c, _) in zip((76, 194), CASES):
    b, wd = 1 / (2 * q), sqrt(1 - 1 / (4 * q * q))   # in units of omega_0
    path(f"M{X0} {yc - 52}V{yc + 52}M{X0 - 4} {yc - 46}h4M{X0 - 4} {yc}h4M{X0 - 4} {yc + 46}h4")
    path(f"M{X0} {yc}H{X1}", INK, 0.6)
    m = 200
    poly([(tx(NMAX * i / m), yc - 46 * exp(-b * u) * (cos(wd * u) + b / wd * sin(wd * u)))
          for i in range(m + 1) for u in [2 * pi * NMAX * i / m]], c, 1.6)
    for s in (1, -1):
        poly([(tx(NMAX * i / 30), yc - s * 46 * exp(-b * 2 * pi * NMAX * i / 30)) for i in range(31)], INK, 1, "5 3")
    e = q / pi
    out.append(f'<circle cx="{tx(e):.1f}" cy="{yc - 46 / exp(1):.1f}" r="4" fill="{INK}"/>')
    text(tx(min(e + 2.8, 8.7)), yc - 46 / exp(1) - 12, f"1/e after {e:.1f} cycles", "middle")
    text(X1, yc - 42, f'{it("Q")} = {q}', "end", c, ' font-size="14"')
    for v, s in ((1, "1"), (0, "0"), (-1, "−1")):
        text(X0 - 8, yc - 46 * v + 4, s, "end")
YB = 254
path(f"M{X0} {YB}H{X1}" + "".join(f"M{tx(n):.1f} {YB}v4" for n in range(0, 13, 2)))
for n in range(0, 13, 2):
    text(tx(n), YB + 18, str(n), "middle")
text((X0 + X1) / 2, YB + 38, "number of cycles", "middle")
text(0, 0, f'displacement {it("x")} / {it("x")}(0)', "middle", INK, ' transform="translate(16 135) rotate(-90)"')

# --- Right: energy ---
U0, U1, Y1 = 424, 640, 24


def ux(n):
    return U0 + n / 30 * (U1 - U0)


def uy(d):
    """d = number of decades below the initial energy."""
    return Y1 + d / 4 * (YB - Y1)


path(f"M{U0} {Y1}V{YB}H{U1}" + "".join(f"M{ux(n):.1f} {YB}v4" for n in range(0, 31, 5))
     + "".join(f"M{U0} {uy(d):.1f}h-4" for d in range(5)))
D535 = 2 * pi * 0.4342944819
path(f"M{U0} {uy(D535):.1f}H{U1}", INK, 0.8, "2 3")
text(ux(14), uy(D535) + 16, "1/535")
for q, c, dash in CASES + [(10, OCHRE, "2 3")]:
    n = min(30, 4 * q / D535)
    poly([(ux(0), uy(0)), (ux(n), uy(n * D535 / q))], c, 2, dash)
    out.append(f'<circle cx="{ux(q):.1f}" cy="{uy(D535):.1f}" r="4" fill="{c}"/>')
text(ux(7.7), uy(3.85), f'{it("Q")} = 5', "start", RED)
text(ux(14.8), uy(3.85), f'{it("Q")} = 10', "start", OCHRE)
text(ux(14), uy(1.15), f'{it("Q")} = 25', "start", BLUE)
for n in range(0, 31, 5):
    text(ux(n), YB + 18, str(n), "middle")
for d, s in enumerate(("1", "10⁻¹", "10⁻²", "10⁻³", "10⁻⁴")):
    text(U0 - 8, uy(d) + 4, s, "end")
text((U0 + U1) / 2, YB + 38, "number of cycles", "middle")
text(0, 0, f'energy {it("E")} / {it("E")}(0)', "middle", INK, f' transform="translate(374 {(YB + Y1) / 2}) rotate(-90)"')

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
