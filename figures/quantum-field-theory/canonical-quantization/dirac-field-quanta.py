"""Modes and quanta of the free Dirac field, in natural units and in units of the mass m.

Left: the two branches of energies of plane-wave solutions of the Dirac equation, +omega and -omega,
with omega = sqrt(p^2 + m^2), and the operator that multiplies each in the field. Right: the 16 states
that the four fermionic modes of one momentum can form (two spins, particle and antiparticle),
sorted by charge number and energy; the number in each circle counts the states.
Used by content/quantum-field-theory/canonical-quantization/dirac-field.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/canonical-quantization/dirac-field-quanta.py
"""
from collections import Counter
from itertools import product
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 320
P_MAX, E_MAX = 3.0, 3.6


def px(p):
    return 52 + (p + P_MAX) / (2 * P_MAX) * 258


def py(e):
    return 150 - e / E_MAX * 118


def branch(sign):
    pts = (i / 10 - 3 for i in range(61))
    return " ".join(f"{px(p):.1f},{py(sign * sqrt(p * p + 1)):.1f}" for p in pts)


def qx(q):
    return 520 + 62 * q


def ey(e):
    return 256 - 55 * e


# Occupation numbers of (b spin 1, b spin 2, d spin 1, d spin 2), each 0 or 1.
states = Counter((b1 + b2 - d1 - d2, b1 + b2 + d1 + d2) for b1, b2, d1, d2 in product((0, 1), repeat=4))
assert sum(states.values()) == 16

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
# --- Left: branches of solutions ---
ticks = "".join(f"M{px(p):.1f} 268v4" for p in range(-3, 4)) + "".join(f"M52 {py(e):.1f}h-4" for e in range(-3, 4))
out.append(f'<g fill="none" stroke="{INK}"><path d="M52 32V268H310{ticks}"/>'
           f'<path d="M52 {py(0):.1f}H310" stroke-width="0.6" stroke-dasharray="2 3"/></g>')
out.append(f'<polyline points="{branch(1)}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<polyline points="{branch(-1)}" fill="none" stroke="{RED}" stroke-width="2.2" stroke-dasharray="7 4"/>')
for p in range(-3, 4):
    out.append(f'<text x="{px(p):.1f}" y="285">{str(p).replace("-", "−")}</text>')
for e in range(-3, 4):
    out.append(f'<text x="44" y="{py(e) + 4:.1f}" text-anchor="end">{str(e).replace("-", "−")}</text>')
out.append(f'<text x="{px(0)}" y="306">momentum p / m</text>')
out.append(f'<text transform="translate(16 150) rotate(-90)">energy of the solution / m</text>')
out.append(f'<text x="{px(0)}" y="50" fill="{BLUE}">+ω: multiplies b</text>')
out.append(f'<text x="{px(0)}" y="66" font-size="11">(removes a particle)</text>')
out.append(f'<text x="{px(0)}" y="238" fill="{RED}">−ω: multiplies d†</text>')
out.append(f'<text x="{px(0)}" y="254" font-size="11">(adds an antiparticle)</text>')
# --- Right: the 16 states of one momentum ---
ticks = "".join(f"M{qx(q)} 282v4" for q in range(-2, 3)) + "".join(f"M372 {ey(e)}h-4" for e in range(5))
out.append(f'<path d="M372 20V282H668{ticks}" fill="none" stroke="{INK}"/>')
links = "".join(f"M{qx(q)} {ey(e)}L{qx(q + d)} {ey(e + 1)}" for q, e in states for d in (1,) if (q + d, e + 1) in states)
out.append(f'<path d="{links}" stroke="{BLUE}" fill="none"/>')
links = "".join(f"M{qx(q)} {ey(e)}L{qx(q - 1)} {ey(e + 1)}" for q, e in states if (q - 1, e + 1) in states)
out.append(f'<path d="{links}" stroke="{RED}" stroke-dasharray="5 3" fill="none"/>')
for (q, e), n in sorted(states.items()):
    out.append(f'<circle cx="{qx(q)}" cy="{ey(e)}" r="13" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
               f'<text x="{qx(q)}" y="{ey(e) + 4.5}">{n}</text>')
for q in range(-2, 3):
    out.append(f'<text x="{qx(q)}" y="299">{str(q).replace("-", "−")}</text>')
for e in range(5):
    out.append(f'<text x="362" y="{ey(e) + 4}" text-anchor="end">{e}</text>')
out.append(f'<text x="520" y="316">charge number (particles − antiparticles)</text>')
out.append(f'<text transform="translate(340 150) rotate(-90)">energy / ω</text>')
out.append(f'<text x="668" y="236" fill="{BLUE}" text-anchor="end">solid: b† acts</text>')
out.append(f'<text x="380" y="236" fill="{RED}" text-anchor="start">dashed: d†</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
