"""Activities of a parent and its daughter in the three regimes of a two-step decay.

A1 = exp(-l1 t) and A2 = b l2/(l2 - l1) [exp(-l1 t) - exp(-l2 t)], in units of the initial parent
activity, with b the branching ratio to the daughter; the daughter starts at zero.
Used by content/nuclear-physics/decays/decay-chains.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/decays/parent-daughter-activities.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
# title, names, half-lives of parent and daughter, branching, time range, tick step, unit
CASES = [("secular", "²²⁶Ra", "²²²Rn", 1600 * 365.25, 3.8215, 1, 30, 10, "days"),
         ("transient", "⁹⁹Mo", "⁹⁹ᵐTc", 65.94, 6.015, .8773, 100, 25, "hours"),
         ("no equilibrium", "²¹⁸Po", "²¹⁴Pb", 3.097, 27.06, 1, 60, 20, "minutes")]
W, H, Y0, Y1, PW = 700, 290, 235, 40, 180
Y = lambda a: Y0 - a / 1.05 * (Y0 - Y1)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
for i, (title, p, d, t1, t2, b, tm, step, unit) in enumerate(CASES):
    x0 = 52 + i * 222
    l1, l2 = log(2) / t1, log(2) / t2
    a1 = lambda t: exp(-l1 * t)
    a2 = lambda t: b * l2 / (l2 - l1) * (exp(-l1 * t) - exp(-l2 * t))
    X = lambda t: x0 + t / tm * PW
    path = lambda f: " ".join(f"{X(tm * k / 50):.1f},{Y(f(tm * k / 50)):.1f}" for k in range(51))
    o.append(f'<path d="M{x0} {Y1 - 6}V{Y0}H{x0 + PW}' + "".join(f"M{X(t):.1f} {Y0}v4" for t in range(0, tm + 1, step))
             + "".join(f"M{x0} {Y(a):.1f}h-4" for a in (0, .5, 1)) + f'" fill="none" stroke="{INK}"/>'
             f'<polyline points="{path(a1)}" fill="none" stroke="{BLUE}" stroke-width="2"/>'
             f'<polyline points="{path(a2)}" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/>')
    tx = log(l2 / l1) / (l2 - l1)
    if tx < tm:
        o.append(f'<circle cx="{X(tx):.1f}" cy="{Y(a2(tx)):.1f}" r="4" fill="{RED}"/>')
    o.append('<g text-anchor="middle">' + "".join(f'<text x="{X(t):.1f}" y="{Y0 + 18}">{t}</text>' for t in range(0, tm + 1, step))
             + f'<text x="{x0 + PW / 2}" y="{Y0 + 38}">time ({unit})</text><text x="{x0 + PW / 2}" y="16">{title}</text></g>')
    o.append('<g text-anchor="end">' + "".join(f'<text x="{x0 - 7}" y="{Y(a) + 4:.1f}">{a:g}</text>' for a in (0, .5, 1)) + "</g>")
    lx, ly = x0 + 84, (130, 60, 60)[i]
    o.append(f'<path d="M{lx} {ly - 4}h24" stroke="{BLUE}" stroke-width="2"/><text x="{lx + 30}" y="{ly}">{p}</text>'
             f'<path d="M{lx} {ly + 14}h24" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/><text x="{lx + 30}" y="{ly + 18}">{d}</text>')
o.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">activity / initial activity of parent</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
