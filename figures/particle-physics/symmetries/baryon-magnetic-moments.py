"""Magnetic moments of the baryon octet and the Omega-: quark model against experiment.

The proton, neutron and Lambda moments fix the moments of the u, d and s quarks; the other five
values are then predictions. Units: nuclear magnetons. Measured values: Particle Data Group, rounded.
Used by content/particle-physics/symmetries/quark-model.md.
Run: python figures/particle-physics/symmetries/baryon-magnetic-moments.py
"""
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 640, 330
P, N, L = 2.793, -1.913, -0.613
U, D, S = (4 * P + N) / 5, (4 * N + P) / 5, L


def octet(a, b):
    """Moment of a spin-1/2 baryon with quarks a a b."""
    return (4 * a - b) / 3


ROWS = [("p", "uud", P, octet(U, D), 1), ("n", "udd", N, octet(D, U), 1), ("Λ", "uds", L, S, 1),
        ("Σ⁺", "uus", 2.458, octet(U, S), 0), ("Σ⁻", "dds", -1.160, octet(D, S), 0),
        ("Ξ⁰", "uss", -1.250, octet(S, U), 0), ("Ξ⁻", "dss", -0.651, octet(S, D), 0),
        ("Ω⁻", "sss", -2.02, 3 * S, 0)]
X0, SX, TOP, DY = 330, 78, 56, 27


def x(m):
    return X0 + SX * m


def f(v):
    return f"{v:+.2f}".replace("-", "−")


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
BOT = TOP + DY * len(ROWS) - 8
for m in range(-2, 4):
    dash = "" if m == 0 else ' stroke-dasharray="2 4" stroke-opacity=".5"'
    out.append(f'<path d="M{x(m)} {TOP - 16}V{BOT}" stroke="{INK}"{dash}/>')
    out.append(f'<text x="{x(m)}" y="{BOT + 17}" text-anchor="middle">{str(m).replace("-", "−")}</text>')
out.append(f'<text x="{X0 + 35}" y="{BOT + 37}" text-anchor="middle">magnetic moment (nuclear magnetons)</text>')
sep = TOP + 2.5 * DY
out.append(f'<path d="M12 {sep}H{W - 12}" stroke="{INK}" stroke-opacity=".5" stroke-dasharray="6 3"/>')
for i, (name, q, exp, th, fit) in enumerate(ROWS):
    y = TOP + i * DY
    out.append(f'<text x="14" y="{y + 4}" font-size="14">{name}</text><text x="44" y="{y + 4}">{q}</text>')
    out.append(f'<text x="86" y="{y + 4}" font-size="11">{"input" if fit else "predicted"}</text>')
    out.append(f'<path d="M{x(exp):.1f} {y}H{x(th):.1f}" stroke="{INK}"/>')
    out.append(f'<rect x="{x(th) - 6:.1f}" y="{y - 6}" width="12" height="12" fill="none" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<circle cx="{x(exp):.1f}" cy="{y}" r="3.8" fill="{RED}"/>')
out.append(f'<rect x="150" y="8" width="12" height="12" fill="none" stroke="{BLUE}" stroke-width="2"/>'
           f'<text x="168" y="18">quark model</text><circle cx="290" cy="14" r="3.8" fill="{RED}"/>'
           f'<text x="300" y="18">measured</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n",
                                              encoding="utf-8")
print([(r[0], f(r[2]), f(r[3])) for r in ROWS])
