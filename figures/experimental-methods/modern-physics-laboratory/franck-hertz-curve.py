"""Franck-Hertz experiment with mercury: electron energy in the tube, and a model current curve.

Left: electrodes, and the kinetic energy of an electron between cathode and grid for an
accelerating voltage of 12 V: it grows linearly, falls by 4.9 eV at each excitation, and the
rest must exceed the retarding step of 1.5 eV to reach the collector. Right: a simple model of
the collector current. 1500 electrons (fixed random seed) start with thermal energies (0.15 eV
mean); after passing 4.9 eV each gains a random extra energy (exponential, mean 1 % of the
voltage) before it excites an atom. Elastic collisions turn the motion sideways, so only a
random share (0.5 to 1) of the energy left at the grid counts against the retarding 1.5 eV. The
fraction that passes is multiplied by V^(3/2), a rough allowance for the emission of the
cathode. No contact potential.
Used by content/experimental-methods/modern-physics-laboratory/franck-hertz-experiment.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/modern-physics-laboratory/franck-hertz-curve.py
"""
import random
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 360
E1, VR, V_SHOW = 4.9, 1.5, 12.0
FREE = 0.01                             # mean free path / cathode-grid distance
V_MAX = 25.4
rng = random.Random(1914)
electrons = [(rng.expovariate(1 / 0.15), [rng.expovariate(1.0) for _ in range(6)],
              rng.uniform(0.5, 1.0))
             for _ in range(1500)]


def current(v):
    """Collector current, arbitrary units."""
    passed = 0
    for start, extra, share in electrons:
        left = start + v                # energy still available up to the grid
        for x in extra:
            if left < E1 + x * FREE * v:
                break
            left -= E1
        passed += left * share > VR
    return passed / len(electrons) * v**1.5


def text(x, y, s, anchor="middle", color=INK):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def vtext(x, y, s):
    return f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- Left: electrodes and energy along the tube ---
XC, XG, XA, B0 = 60, 240, 285, 300      # cathode, grid, collector, energy axis


def ex(v):
    """Position where the potential is v."""
    return XC + v / V_SHOW * (XG - XC)


def ey(e):
    return B0 - e / 6 * 150


out.append(text(172, 18, "Inside the tube at 12 V"))
out.append(f'<path d="M{XC} 48V108M{XA} 48V108" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M{XG} 48V108" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/>')
out.append(text(XC, 40, "cathode") + text(XG - 8, 40, "grid") + text(XA + 4, 40, "collector"))
out.append(f'<path d="M{XC + 8} 78H{XG - 14}" stroke="{BLUE}" stroke-width="2"/>'
           f'<polygon points="{XG - 6},78 {XG - 16},74 {XG - 16},82" fill="{BLUE}"/>')
for v in (E1, 2 * E1):
    out.append(f'<circle cx="{ex(v):.1f}" cy="78" r="8" fill="#ffffff" stroke="{RED}" '
               f'stroke-width="2"/>')
out.append(text(ex(7.35), 104, "Hg atoms", color=RED))
out.append(f'<path d="M{XC} 135V{B0}H{XA + 10}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{XC} {ey(E1):.1f}H{XG}" stroke="{RED}" stroke-dasharray="5 4"/>')
rest = V_SHOW - 2 * E1
out.append(f'<polyline points="{XC},{B0} {ex(E1):.1f},{ey(E1):.1f} {ex(E1):.1f},{B0} '
           f'{ex(2 * E1):.1f},{ey(E1):.1f} {ex(2 * E1):.1f},{B0} {XG},{ey(rest):.1f} '
           f'{XA},{ey(rest - VR):.1f}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{XG} 112V{B0}M{XA} 112V{B0}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(text(XC + 6, ey(E1) - 7, "4.9 eV: atom excited", "start", RED))
for e in (0, 2, 4):
    out.append(f'<path d="M{XC} {ey(e):.1f}h-4" stroke="{INK}"/>'
               + text(XC - 8, ey(e) + 5, e, "end"))
out.append(vtext(26, 218, "kinetic energy (eV)") + text((XC + XG) / 2, B0 + 22, "position"))

# --- Right: model current ---
X0, X1, TOP, BOT = 385, 660, 40, 300
vs = [i * 0.2 for i in range(int(V_MAX / 0.2) + 1)]
cur = [current(v) for v in vs]
top = max(cur) * 1.12


def px(v):
    return X0 + v / V_MAX * (X1 - X0)


def py(c):
    return BOT - c / top * (BOT - TOP)


out.append(text((X0 + X1) / 2, 18, "Collector current (model)"))
for n in range(1, 6):
    x = px(n * E1)
    out.append(f'<path d="M{x:.1f} {TOP}V{BOT}" stroke="{RED}" stroke-dasharray="5 4" '
               f'opacity="0.8"/>')
pts = " ".join(f"{px(v):.1f},{py(c):.1f}" for v, c in zip(vs, cur))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
out.append(f'<path d="M{X0} {TOP}V{BOT}H{X1}" fill="none" stroke="{INK}"/>')
for v in range(0, 26, 5):
    out.append(f'<path d="M{px(v):.1f} {BOT}v4" stroke="{INK}"/>' + text(px(v), BOT + 19, v))
out.append(text((X0 + X1) / 2, BOT + 42, "accelerating voltage (V)"))
out.append(vtext(372, (TOP + BOT) / 2, "current (arbitrary units)"))
out.append(text(px(4.9) + 5, 62, "4.9 V", "start", RED)
           + text(px(9.8) + 5, 62, "9.8 V", "start", RED))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
if __name__ == "__main__":
    peaks = [v for a, v, b, c in zip(cur, vs[1:], cur[1:], cur[2:]) if b > a and b >= c]
    print("model peaks (V):", [round(v, 1) for v in peaks])
