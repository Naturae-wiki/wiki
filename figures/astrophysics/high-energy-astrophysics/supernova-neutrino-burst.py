"""What a detector sees of a supernova's neutrinos, for SN 1987A.

Left: energy spectrum of the electron antineutrinos emitted (thermal, Fermi-Dirac with kT = 3.2 MeV)
and of those caught by protons, i.e. the same spectrum times the inverse beta decay cross-section;
both scaled to a maximum of 1. Right: delay behind light after 51.4 kpc against energy, for
three values of the neutrino mass, with the 13 s duration of the observed burst.
Used by content/astrophysics/high-energy-astrophysics/astrophysical-neutrinos.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/astrophysics/high-energy-astrophysics/supernova-neutrino-burst.py
"""
from math import exp, log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 680, 330
Y0, Y1 = 272, 34
KT = 3.2                                    # MeV
TRAVEL = 51.4e3 * 3.0857e16 / 2.99792458e8  # light travel time, s


def emitted(e):
    return e * e / (exp(e / KT) + 1)


def caught(e):
    ee = e - 1.293                          # positron energy, MeV
    return emitted(e) * ee * sqrt(ee * ee - 0.511**2) if ee > 0.511 else 0.0


def delay(e, m):
    """Delay in seconds for energy e (MeV) and mass m (eV/c^2)."""
    return 0.5 * TRAVEL * (m / (e * 1e6)) ** 2


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def axes(x0, x1, xticks, yticks, px, py, ylabel, title, shift):
    path = f"M{x0} {Y1}V{Y0}H{x1}" + "".join(f"M{px(v):.1f} {Y0}v5" for v in xticks)
    path += "".join(f"M{x0} {py(v):.1f}h-5" for v, _ in yticks)
    out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
    out.append('<g text-anchor="middle">')
    out.extend(f'<text x="{px(v):.1f}" y="{Y0 + 21}">{v}</text>' for v in xticks)
    out.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{Y0 + 45}">neutrino energy (MeV)</text>')
    out.append(f'<text transform="translate({x0 - shift} {(Y0 + Y1) / 2:.0f}) rotate(-90)">{ylabel}</text></g>')
    out.append('<g text-anchor="end">')
    out.extend(f'<text x="{x0 - 8}" y="{py(v) + 5:.1f}">{s}</text>' for v, s in yticks)
    out.append(f'</g><text x="{x0}" y="16">{title}</text>')


def lx(e):
    return 58 + e / 45 * 255


def ly(v):
    return Y0 - v / 1.08 * (Y0 - Y1)


axes(58, 313, range(0, 50, 10), [(0, "0"), (0.5, "0.5"), (1, "1")], lx, ly,
     "number per MeV (scaled)", "emitted and caught", 40)
es = [0.5 * i for i in range(91)]
for fun, color, dash in ((emitted, BLUE, ' stroke-dasharray="7 4"'), (caught, RED, "")):
    top = max(map(fun, es))
    pts = " ".join(f"{lx(e):.1f},{ly(fun(e) / top):.1f}" for e in es)
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>')
out.append(f'<path d="M180 52h32" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="7 4"/>'
           f'<text x="219" y="57" fill="{BLUE}">emitted</text>'
           f'<path d="M180 74h32" stroke="{RED}" stroke-width="2.5"/>'
           f'<text x="219" y="79" fill="{RED}">caught</text>')


def rx(e):
    return 408 + (e - 5) / 35 * 255


def ry(v):
    return Y0 - (log10(v) + 4) / 6.5 * (Y0 - Y1)


axes(408, 663, range(10, 50, 10),
     [(1e-4, "0.0001"), (1e-2, "0.01"), (1, "1"), (100, "100")], rx, ry,
     "delay behind light (s)", "after 168 000 years of flight", 62)
out.append(f'<path d="M408 {ry(13):.1f}H663" stroke="{INK}" stroke-dasharray="2 4"/>'
           f'<text x="660" y="{ry(13) - 7:.1f}" text-anchor="end">length of the burst, 13 s</text>')
for m, color, dash, name in ((16, RED, "", "16 eV"), (2, GREEN, "10 3 2 3", "2 eV"), (0.45, BLUE, "7 4", "0.45 eV")):
    pts = " ".join(f"{rx(e):.1f},{ry(delay(e, m)):.1f}" for e in range(5, 41))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.5"{d}/>')
    out.append(f'<text x="{rx(31):.0f}" y="{ry(delay(31, m)) - 9:.0f}" fill="{color}">{name}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
