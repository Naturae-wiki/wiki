"""Global electroweak fit: pulls, and the W mass as a function of the top mass.

Left: (fit - measurement) / error for the 22 observables of arXiv:2607.09861, figure 3. Right: the
parametrization of the full calculation, hep-ph/0311148, equations 6 to 8, with current inputs.
Used by content/particle-physics/standard-model/precision-tests.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/particle-physics/standard-model/electroweak-fit-pulls.py
"""
from math import log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 372
PULLS = [("Higgs mass", 0.0), ("W mass", -0.5), ("W width", -1.0), ("Z mass", 0.1), ("Z width", -0.4),
         ("Z peak cross section", 0.3), ("Z hadrons / leptons", -0.7), ("lepton FB asymmetry", -0.9),
         ("A lepton, LEP", 0.2), ("A lepton, SLD", -2.0), ("angle, quark charge", -0.7),
         ("angle, hadron coll.", 0.0), ("c FB asymmetry", 0.9), ("b FB asymmetry", 2.3), ("A strange", 0.4),
         ("A charm", 0.0), ("A bottom", 0.6), ("c fraction", 0.0), ("b fraction", -0.6), ("top mass", 0.2),
         ("Δα, quarks", -0.1), ("strong coupling", -0.1)]
print(len(PULLS), "pulls, sum of squares %.2f" % sum(p * p for _, p in PULLS))


def m_w(mt, mh, d_alpha=0.0314976 + 0.02758, alpha_s=0.1177, mz=91.1879):
    dh_, h2 = log(mh / 100), (mh / 100) ** 2
    dt, dz = (mt / 174.3) ** 2 - 1, mz / 91.1875 - 1
    da, ds = d_alpha / 0.05907 - 1, alpha_s / 0.119 - 1
    return (80.3779 - 0.05427 * dh_ - 0.008931 * dh_ ** 2 + 0.0000882 * dh_ ** 4 + 0.000161 * (h2 - 1) - 1.070 * da
            + 0.5237 * dt - 0.0679 * dt ** 2 - 0.00179 * dh_ * dt + 0.0000664 * h2 * dt - 0.0795 * ds + 114.9 * dz)


print("m_h = 125.13: %.4f; 250: %.4f; m_t + 1 GeV: %.4f" % (m_w(172.52, 125.13), m_w(172.52, 250), m_w(173.52, 125.13)))


def x(p):
    return 240 + p * 34


def u(mt):
    return 432 + (mt - 160) / 25 * 250


def v(m):
    return 322 - (m - 80.15) / 0.35 * 290


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']
out.append(f'<rect x="{x(-1)}" y="14" width="68" height="312" fill="{INK}" fill-opacity=".08"/>')
ticks = "".join(f"M{x(k)} 326v4" for k in range(-3, 4))
out.append(f'<path d="M{x(-3)} 326H{x(3)}M{x(0)} 14V326{ticks}" fill="none" stroke="{INK}"/>')
out.append('<g font-size="10.5" text-anchor="end">')
for i, (name, p) in enumerate(PULLS):
    yy = 24 + 14 * i
    color = RED if abs(p) >= 2 else BLUE
    if p:
        out.append(f'<rect x="{min(x(0), x(p)):.1f}" y="{yy - 4}" width="{abs(p) * 34:.1f}" height="8" fill="{color}"/>')
    else:
        out.append(f'<circle cx="{x(0)}" cy="{yy}" r="2.6" fill="{color}"/>')
    out.append(f'<text x="132" y="{yy + 4}">{name}</text>')
    if abs(p) >= 2:
        out.append(f'<text x="{x(p) + (5 if p > 0 else -5):.1f}" y="{yy + 4}" text-anchor="{"start" if p > 0 else "end"}" fill="{RED}">{str(p).replace("-", "−")}</text>')
out.append("</g>")
out += [f'<text x="{x(k)}" y="343">{str(k).replace("-", "−")}</text>' for k in range(-3, 4)]
out.append(f'<text x="{x(0)}" y="364">pull (standard deviations)</text>')

ticks = "".join(f"M{u(m):.1f} 322v4" for m in range(160, 186, 5)) + "".join(f"M432 {v(80.2 + 0.1 * k):.1f}h-4" for k in range(4))
out.append(f'<path d="M432 28V322H684{ticks}" fill="none" stroke="{INK}"/>')
for mh, color, dash in ((125.13, BLUE, ""), (500, GREEN, ' stroke-dasharray="7 4"')):
    pts = " ".join(f"{u(m):.1f},{v(m_w(m, mh)):.1f}" for m in range(160, 186))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{dash}/>')
a, b = u(172.52), v(80.3625)
dx, dy = u(173.12) - a, b - v(80.3702)
out.append(f'<path d="M{a - dx:.1f} {b:.1f}h{2 * dx:.1f}M{a:.1f} {b - dy:.1f}v{2 * dy:.1f}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3" fill="{RED}"/>')
out.append(f'<text x="{a - 12:.1f}" y="{b - 10:.1f}" text-anchor="end" fill="{RED}">measured</text>')
out.append(f'<text x="{u(178):.1f}" y="{v(80.462):.1f}" fill="{BLUE}">Higgs mass 125 GeV</text>')
out.append(f'<text x="{u(178.5):.1f}" y="{v(80.235):.1f}" fill="{GREEN}">Higgs mass 500 GeV</text>')
out += [f'<text x="{u(m):.1f}" y="340">{m}</text>' for m in range(160, 186, 5)]
out += [f'<text x="424" y="{v(80.2 + 0.1 * k) + 4:.1f}" text-anchor="end">{80.2 + 0.1 * k:.1f}</text>' for k in range(4)]
out.append('<text x="558" y="364">top quark mass (GeV)</text>')
out.append('<text transform="translate(386 175) rotate(-90)">W mass (GeV)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
