"""Mean masses of the light baryon isospin multiplets against hypercharge, with the SU(3) mass rules.

Octet: Gell-Mann-Okubo formula M = M0 + a Y + b [I(I+1) - Y^2/4], least-squares fit to four masses.
Decuplet: straight line through the Delta and the Xi*, continued to the Omega-.
Masses in MeV, Particle Data Group averages, rounded.
Used by content/particle-physics/symmetries/hadron-multiplets.md.
Run: python figures/particle-physics/symmetries/baryon-mass-pattern.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"
W, H = 640, 350
OCT = [("N", 1, .5, 939), ("Λ", 0, 0, 1116), ("Σ", 0, 1, 1193), ("Ξ", -1, .5, 1318)]
DEC = [("Δ", 1, 1232), ("Σ*", 0, 1385), ("Ξ*", -1, 1533), ("Ω⁻", -2, 1672)]
A = np.array([[1, y, i * (i + 1) - y * y / 4] for _, y, i, _ in OCT])
par = np.linalg.lstsq(A, np.array([m for *_, m in OCT]), rcond=None)[0]
fit = A @ par
slope = (1533 - 1232) / 2
print("octet parameters", par.round(1), "fit", fit.round(1), "Omega", 1533 + slope)
TOP, BOT = 26, 300


def x(y):
    return 120 + (1 - y) * 140


def r(m):
    return BOT - (m - 850) / (1750 - 850) * (BOT - TOP)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<path d="M60 {TOP}V{BOT}H{W - 20}" fill="none" stroke="{INK}"/>']
for m in range(900, 1701, 100):
    out.append(f'<path d="M60 {r(m):.1f}h-4" stroke="{INK}"/><text x="52" y="{r(m) + 4:.1f}" '
               f'text-anchor="end" font-size="11">{m}</text>')
for y in (1, 0, -1, -2):
    out.append(f'<path d="M{x(y)} {BOT}v4" stroke="{INK}"/><text x="{x(y)}" y="{BOT + 18}" '
               f'text-anchor="middle">{str(y).replace("-", "−")}</text>')
out.append(f'<text x="{x(-.5)}" y="{BOT + 40}" text-anchor="middle">hypercharge '
           f'<tspan font-style="italic">Y</tspan></text>')
out.append(f'<text transform="translate(13 {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">mass (MeV)</text>')
out.append(f'<path d="M{x(1)} {r(1232):.1f}L{x(-2)} {r(1533 + slope):.1f}" stroke="{RED}" '
           f'stroke-width="1.5" stroke-dasharray="6 4"/>')
for name, y, m in DEC:
    out.append(f'<circle cx="{x(y)}" cy="{r(m):.1f}" r="5" fill="{RED}"/>')
    out.append(f'<text x="{x(y)}" y="{r(m) + (22 if y > -2 else 24):.1f}" text-anchor="middle" fill="{RED}">{name} {m}</text>')
out.append(f'<text x="{x(-1.35)}" y="{r(1690):.1f}" text-anchor="end" fill="{RED}">equal spacing gives Ω⁻ at {1533 + slope:.0f}</text>')
for (name, y, i, m), g in zip(OCT, fit):
    out.append(f'<path d="M{x(y) - 26} {r(g):.1f}h52" stroke="{BLUE}" stroke-width="2"/>')
    out.append(f'<rect x="{x(y) - 4.5}" y="{r(m) - 4.5:.1f}" width="9" height="9" fill="{BLUE}"/>')
    out.append(f'<text x="{x(y) + 32}" y="{r(m) + 4:.1f}" fill="{BLUE}">{name} {m}</text>')
out.append(f'<circle cx="380" cy="258" r="5" fill="{RED}"/><text x="394" y="262">decuplet, spin 3/2, measured</text>')
out.append(f'<rect x="375.5" y="235.5" width="9" height="9" fill="{BLUE}"/><text x="394" y="244">octet, spin 1/2, measured</text>')
out.append(f'<path d="M368 276h22" stroke="{BLUE}" stroke-width="2"/><text x="394" y="280">octet mass formula, fitted</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
