"""From the Zeeman to the Paschen-Back regime: hydrogen 2p levels and the Lyman-alpha pattern.

Left: exact energies of the six 2p states (spin-orbit coupling plus Zeeman term, nuclear spin
ignored) from 0 to 3 T, relative to the mean 2p energy; dashed lines are the strong-field formula
mu_B B (m_l + 2 m_s) + A m_l m_s. Right: components of 2p -> 1s at four fields, with positions in
units of mu_B B and heights equal to the relative strengths summed over directions.
Used by content/atomic-molecular-optical-physics/one-electron-atoms/paschen-back-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/one-electron-atoms/paschen-back-levels.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
MU_B = 13.996245        # Bohr magneton / h, GHz per tesla
A = 2 * 10.95 / 3       # spin-orbit constant / h, GHz, from the 10.95 GHz fine-structure interval
W, H = 720, 370
BASIS = [(ml, ms) for ml in (1, 0, -1) for ms in (.5, -.5)]


def states(b):
    """Exact 2p energies (GHz) and eigenvectors in the basis |m_l, m_s> at field b (tesla)."""
    m = np.zeros((6, 6))
    for i, (ml, ms) in enumerate(BASIS):
        m[i, i] = A * ml * ms + MU_B * b * (ml + 2 * ms)
        for j, (nl, ns) in enumerate(BASIS):
            if abs(ml - nl) == 1 and ml + ms == nl + ns:
                m[i, j] = A / np.sqrt(2)
    return np.linalg.eigh(m)


def px(b):
    return 62 + b / 3 * 222


def py(en):
    return 310 - (en + 90) / 190 * 280


def qx(x):
    return 555 + x * 40


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M62 30V310H284' + "".join(f"M{px(b):.0f} 310v4" for b in range(4))
       + "".join(f"M62 {py(en):.1f}h-4" for en in (-80, -40, 0, 40, 80)) + f'" fill="none" stroke="{INK}"/>']
bs = np.linspace(0, 3, 41)
lev = np.array([states(b)[0] for b in bs])
for i in range(6):
    pts = " ".join(f"{px(b):.1f},{py(en):.1f}" for b, en in zip(bs, lev[:, i]))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
for ml, ms in BASIS:
    y = [py(A * ml * ms + MU_B * b * (ml + 2 * ms)) for b in (0, 3)]
    out.append(f'<path d="M62 {y[0]:.1f}L284 {y[1]:.1f}" stroke="{RED}" stroke-dasharray="5 4"/>')
end = {2: "1, ↑", 1: "0, ↑", 0: "1, ↓ and −1, ↑", -1: "0, ↓", -2: "−1, ↓"}
for q, lab in end.items():
    out.append(f'<text x="291" y="{py(q * MU_B * 3 + (A / 2 if abs(q) == 2 else 0)) + 4:.1f}">{lab}</text>')
out.append(f'<text x="291" y="24">m<tspan font-size="9" dy="3">ℓ</tspan><tspan dy="-3">, spin</tspan></text>')
out.append(f'<text x="72" y="44" fill="{BLUE}">solid: exact</text>'
           f'<text x="72" y="60" fill="{RED}">dashed: strong field</text>')
out.append('<g text-anchor="middle">' + "".join(f'<text x="{px(b):.0f}" y="328">{b}</text>' for b in range(4))
           + '<text x="173" y="352">magnetic field B (T)</text>'
           + '<text transform="translate(16 170) rotate(-90)">energy / h (GHz)</text></g>')
out.append('<g text-anchor="end">' + "".join(
    f'<text x="54" y="{py(en) + 4:.1f}">{str(en).replace("-", "−")}</text>' for en in (-80, -40, 0, 40, 80)) + "</g>")

# --- Right: line patterns. Strength of 2p state -> |1s, ms> = weight of |m_l, ms> in the state ---
for row, b in enumerate((.3, 1, 3, 10)):
    y0 = 94 + 72 * row
    en, v = states(b)
    out.append(f'<path d="M{qx(-3.5):.0f} {y0}H{qx(3.5):.0f}" stroke="{INK}"/>')
    out.append(f'<text x="402" y="{y0 - 4}" text-anchor="end">{b} T</text>')
    for q, col, dash in ((0, RED, ' stroke-dasharray="3 2"'), (1, BLUE, "")):
        d = ""
        for k in range(6):
            for i, (ml, ms) in enumerate(BASIS):
                s = v[i, k] ** 2
                if abs(ml) == q and s > .02:
                    x = (en[k] - 2 * ms * MU_B * b) / (MU_B * b)
                    d += f"M{qx(x):.1f} {y0}V{y0 - 44 * s:.1f}"
        out.append(f'<path d="{d}" stroke="{col}" stroke-width="2.4"{dash}/>')
out.append(f'<path d="' + "".join(f"M{qx(x)} 310v4" for x in range(-3, 4)) + f'" stroke="{INK}"/>')
out.append('<g text-anchor="middle">' + "".join(
    f'<text x="{qx(x)}" y="328">{str(x).replace("-", "−")}</text>' for x in range(-3, 4))
    + f'<text x="555" y="352">frequency shift, in units of μB B/h</text></g>')
out.append(f'<path d="M430 20h22" stroke="{RED}" stroke-width="2.4" stroke-dasharray="3 2"/>'
           f'<text x="458" y="24" fill="{RED}">Δm<tspan font-size="9" dy="3">ℓ</tspan><tspan dy="-3"> = 0</tspan></text>'
           f'<path d="M560 20h22" stroke="{BLUE}" stroke-width="2.4"/>'
           f'<text x="588" y="24" fill="{BLUE}">Δm<tspan font-size="9" dy="3">ℓ</tspan><tspan dy="-3"> = ±1</tspan></text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
