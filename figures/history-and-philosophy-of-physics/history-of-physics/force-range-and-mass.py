"""Range hbar/(m c) of the field of a particle of mass m, over the scales of the century.

Points: a photon inside a perfect London superconductor with the electron density of aluminium,
the charged pion and the W boson.
Used by content/history-and-philosophy-of-physics/history-of-physics/twentieth-century-physics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/history-and-philosophy-of-physics/history-of-physics/force-range-and-mass.py
"""
from math import log10, sqrt
from pathlib import Path

from scipy.constants import N_A, c, e, epsilon_0, hbar, m_e

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
n = 3 * 2700 / 26.9815e-3 * N_A                       # three conduction electrons per aluminium atom
photon = hbar * sqrt(n * e * e / (epsilon_0 * m_e)) / e                                  # eV
POINTS = [("photon in a superconductor", photon, BLUE, "square", 1),                     # mc^2 in eV
          ("pion", 139.570e6, GREEN, "diamond", 1), ("W boson", 80.362e9, RED, "circle", -1)]


def reach(mc2):
    """hbar / (m c) in metres for a rest energy in eV."""
    return hbar * c / (mc2 * e)


XA, XB, YA, YB = 90, 560, 30, 250
px = lambda v: XA + log10(v) / 12 * (XB - XA)
py = lambda r: YB - (log10(r) + 19) / 13 * (YB - YA)
sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="640" height="300" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
     f'<path d="M{XA} {YA}V{YB}H{XB}' + "".join(f"M{px(10.0 ** k):.1f} {YB}v4" for k in range(0, 13, 3))
     + "".join(f"M{XA} {py(10.0 ** k):.1f}h-4" for k in range(-18, -5, 3)) + f'" fill="none" stroke="{INK}"/>',
     f'<path d="M{px(1):.1f} {py(reach(1)):.1f}L{px(1e12):.1f} {py(reach(1e12)):.1f}" stroke="{INK}" '
     'stroke-width="1.5" stroke-dasharray="6 4"/>']
o += [f'<text x="{px(10.0 ** k):.1f}" y="{YB + 18}" text-anchor="middle">{s}</text>'
      for k, s in ((0, "1 eV"), (3, "1 keV"), (6, "1 MeV"), (9, "1 GeV"), (12, "1 TeV"))]
o += [f'<text x="{XA - 8}" y="{py(10.0 ** k) + 4:.1f}" text-anchor="end">10{str(k).translate(sup)} m</text>'
      for k in range(-18, -5, 3)]
for name, mc2, col, kind, side in POINTS:
    x, y = px(mc2), py(reach(mc2))
    print(name, mc2, reach(mc2))
    o.append({"circle": f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{col}"/>',
              "square": f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="{col}"/>',
              "diamond": f'<path d="M{x:.1f} {y - 7:.1f}l7 7l-7 7l-7 -7z" fill="{col}"/>'}[kind])
    r = reach(mc2)
    size = f"{r * 1e9:.1f} nm" if r > 1e-10 else f"{r * 1e15:.1f} fm" if r > 1e-16 else f"{r * 1e15:.4f} fm"
    tx, ty, anchor = (x + 12, y - 5, "start") if side > 0 else (x - 14, y + 12, "end")
    o.append(f'<text x="{tx:.1f}" y="{ty:.1f}" fill="{col}" text-anchor="{anchor}">{name}, {size}</text>')
o.append(f'<text x="{(XA + XB) / 2}" y="{YB + 38}" text-anchor="middle">rest energy mc² of the quantum</text>'
         f'<text x="{XA}" y="18" text-anchor="middle">range R</text>'
         f'<text x="{px(3e7):.1f}" y="{YA + 90}" text-anchor="middle">line: R = ħ / mc</text></svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
