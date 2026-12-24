"""From atomic levels to a tight-binding band.

Left: levels E = e0 - 2 t cos(j pi / (N + 1)), j = 1..N, of an open chain of N atoms with hopping t.
Right: the band e0 - 2 t cos(ka) with e0 = 320.0 meV and t = 10.33 meV, computed from the state of one
well (width 0.8 nm, depth 2 eV, distance to the next 0.4 nm), against the exact Kronig-Penney band.
Used by content/condensed-matter-physics/electrons-in-solids/tight-binding-model.md.

Run: python figures/condensed-matter-physics/electrons-in-solids/levels-to-band.py
"""
from math import acos, cos, cosh, pi, sin, sinh, sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H, Y0, Y1 = 700, 320, 262, 34
Q = 0.0380998          # hbar^2 / 2m in eV nm^2
V0, WELL, GAP, E0, T = 2.0, 0.8, 0.4, 320.016, 10.325


def d_function(e):
    """cos(ka) at the energy e (eV), from the Kronig-Penney condition."""
    k, kap = sqrt(e / Q), sqrt((V0 - e) / Q)
    return cosh(kap * GAP) * cos(k * WELL) + (kap ** 2 - k ** 2) / (2 * k * kap) * sinh(kap * GAP) * sin(k * WELL)


def exact(ka):
    lo, hi = 0.2, 0.4
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if d_function(mid) > cos(ka) else (lo, mid)
    return 1e3 * lo


def ly(e):
    """Left plot: (E - e0) / t -> row."""
    return 148 - e * 50


def px(s):
    return 520 + s * 150


def py(e):
    return Y0 - (e - 295) / 50 * (Y0 - Y1)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<rect x="262" y="{ly(2)}" width="36" height="200" fill="{BLUE}" fill-opacity="0.35"/>',
       '<g fill="none">']
NS = (1, 2, 3, 5, 10)
for i, n in enumerate(NS):
    x = 62 + i * 40
    out.append(f'<path d="' + "".join(f"M{x} {ly(-2 * cos(j * pi / (n + 1))):.1f}h30" for j in range(1, n + 1)) +
               f'" stroke="{BLUE}" stroke-width="1.8"/>')
out.append(f'<path d="M50 {ly(2)}H306M50 {ly(-2)}H306" stroke="{INK}" stroke-dasharray="2 3"/>')
out.append(f'<path d="M50 {Y1 - 6}V{Y0}H306' + "".join(f"M50 {ly(e)}h-4" for e in range(-2, 3)) + f'" stroke="{INK}"/>')
pts = " ".join(f"{px(i / 30):.1f},{py(E0 - 2 * T * cos(pi * i / 30)):.1f}" for i in range(-30, 31))
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{px(-1)} {py(E0):.1f}H{px(1)}" stroke="{INK}" stroke-dasharray="5 3"/>')
out.append(f'<path d="M{px(-1)} {Y1 - 6}V{Y0}H{px(1)}' + "".join(f"M{px(-1)} {py(e):.1f}h-4" for e in range(300, 341, 10)) +
           "".join(f"M{px(s)} {Y0}v4" for s in (-1, 0, 1)) + f'" stroke="{INK}"/>')
out += [f'<circle cx="{px(i / 8):.1f}" cy="{py(exact(pi * abs(i) / 8)):.1f}" r="4" stroke="{RED}" stroke-width="1.8"/>' for i in range(-8, 9)]
out.append("</g>")
out += [text(42, ly(e) + 4, str(e).replace("-", "−"), anchor="end") for e in range(-2, 3)]
out += [text(77 + i * 40, Y0 + 18, n) for i, n in enumerate(NS)] + [text(280, Y0 + 18, "∞")]
out += [text(px(-1) - 8, py(e) + 4, e, anchor="end") for e in range(300, 341, 10)]
out += [text(px(s), Y0 + 18, t) for s, t in ((-1, "−π/a"), (0, "0"), (1, "π/a"))]
out += [text(178, Y0 + 40, "number of atoms in the chain"), text(px(0), Y0 + 40, "wave number k"),
        text(0, 0, "(energy − atomic level) / t", extra=' transform="translate(16 148) rotate(-90)"'),
        text(0, 0, "energy (meV)", extra=' transform="translate(328 148) rotate(-90)"'),
        text(178, 14, "levels of a row of atoms"), text(px(0), 14, "a row of wells, 1.2 nm apart"),
        text(px(0), py(E0) - 7, "level of one well"),
        f'<path d="M446 40h24" stroke="{BLUE}" stroke-width="2.2"/><circle cx="458" cy="58" r="4" fill="none" stroke="{RED}" stroke-width="1.8"/>',
        text(476, 44, "tight binding", BLUE, "start"), text(476, 62, "exact", RED, "start"), "</svg>"]
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
