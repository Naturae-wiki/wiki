"""The generating functional in the case of a single integration variable.

Z(J) = integral of exp(-q^2/2 - g q^4/4! + J q) dq, divided by its value at J = 0.
Left: ln Z(J) for g = 0 (the parabola J^2/2) and for g = 1. Right: distance between the exact
second moment of q and the partial sums of its expansion in g, for g = 0.1 and g = 0.4.
Used by content/quantum-field-theory/functional-integral/generating-functional.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/functional-integral/generating-function-one-variable.py
"""
from fractions import Fraction
from math import exp, factorial, log, log10
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 300
STEP = 0.005


def integral(g, J=0.0, n=0):
    """Trapezoidal rule on (-14, 14), accurate to rounding for these smooth, decaying integrands."""
    qs = (i * STEP for i in range(-2800, 2801))
    return STEP * sum(q ** n * exp(-q * q / 2 - g * q ** 4 / 24 + J * q) for q in qs)


def lnz(g, J):
    return log(integral(g, J) / integral(g))


def dfact(n):
    return 1 if n < 2 else n * dfact(n - 2)


def series(n_max):
    """Coefficients of the expansion of the second moment in powers of g."""
    def raw(k):
        return [Fraction((-1) ** n * dfact(4 * n + k - 1), 24 ** n * factorial(n)) for n in range(n_max + 1)]
    num, den, c = raw(2), raw(0), []
    for n in range(n_max + 1):
        c.append(num[n] - sum(c[j] * den[n - j] for j in range(n)))
    return c


C = series(12)
print("series:", *C[:5])


def errors(g):
    exact = integral(g, n=2) / integral(g)
    return [abs(sum(float(c) * g ** k for k, c in enumerate(C[:n + 1])) - exact) for n in range(13)]


def x(J):
    return 52 + (J + 3) / 6 * 256


def y(v):
    return 250 - v / 4.6 * 220


def u(n):
    return 404 + n / 12 * 256


def v(e):
    return 250 - (log10(e) + 6) / 8 * 220


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
sup = {-6: "⁻⁶", -5: "⁻⁵", -4: "⁻⁴", -3: "⁻³", -2: "⁻²", -1: "⁻¹", 0: "⁰", 1: "¹", 2: "²"}
ticks = "".join(f"M{x(J):.1f} 250v4" for J in range(-3, 4)) + "".join(f"M52 {y(k):.1f}h-4" for k in range(5))
ticks += "".join(f"M{u(n):.1f} 250v4" for n in range(0, 13, 2)) + "".join(f"M404 {v(10.0 ** k):.1f}h-4" for k in range(-6, 3))
out.append(f'<path d="M52 30V250H308M404 30V250H660{ticks}" fill="none" stroke="{INK}"/>')
Js = [i / 8 - 3 for i in range(49)]
pts = " ".join(f"{x(J):.1f},{y(J * J / 2):.1f}" for J in Js)
out.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
pts = " ".join(f"{x(J):.1f},{y(lnz(1.0, J)):.1f}" for J in Js)
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
out += [f'<text x="{x(J):.1f}" y="267">{str(J).replace("-", "−")}</text>' for J in range(-3, 4)]
out += [f'<text x="44" y="{y(k) + 4:.1f}" text-anchor="end">{k}</text>' for k in range(5)]
out.append(f'<text x="180" y="288">source J</text>')
out.append(f'<text transform="translate(18 140) rotate(-90)">ln Z(J)</text>')
out.append(f'<path d="M108 52h30" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>'
           f'<path d="M108 72h30" stroke="{BLUE}" stroke-width="2.4"/>')
out.append(f'<g text-anchor="start"><text x="145" y="56">g = 0: J²/2</text>'
           f'<text x="145" y="76" fill="{BLUE}">g = 1</text></g>')
for g, color, dash, kind in ((0.4, RED, "7 4", "square"), (0.1, BLUE, "", "circle")):
    e = errors(g)
    print(f"g = {g}: best order {e.index(min(e))}, error {min(e):.1e}")
    pts = " ".join(f"{u(n):.1f},{v(k):.1f}" for n, k in enumerate(e))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.4"{d}/>')
    for n, k in enumerate(e):
        out.append(f'<circle cx="{u(n):.1f}" cy="{v(k):.1f}" r="3.6" fill="{color}"/>' if kind == "circle" else
                   f'<rect x="{u(n) - 3.4:.1f}" y="{v(k) - 3.4:.1f}" width="6.8" height="6.8" fill="{color}"/>')
out += [f'<text x="{u(n):.1f}" y="267">{n}</text>' for n in range(0, 13, 2)]
out += [f'<text x="396" y="{v(10.0 ** k) + 4:.1f}" text-anchor="end">10{sup[k]}</text>' for k in range(-6, 3)]
out.append('<text x="532" y="288">highest power of the coupling kept</text>')
out.append('<text transform="translate(352 140) rotate(-90)">error of the partial sum</text>')
out.append(f'<text x="{u(4.5):.1f}" y="72" fill="{RED}">g = 0.4 (squares)</text>')
out.append(f'<text x="{u(8.6):.1f}" y="190" fill="{BLUE}">g = 0.1 (circles)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
