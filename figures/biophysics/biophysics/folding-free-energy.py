"""Protein folding: mean-field free energy per residue (left) and stability curve (right).

Left:  f(q)/kT = -J q^2/2 - (1-q) ln g + q ln q + (1-q) ln(1-q) at the folding midpoint ln g = J/2,
       for J = 3 (one minimum) and J = 5 (two minima), each shifted so that f(1/2) = 0.
Right: Gibbs-Helmholtz curve with illustrative Tm = 350 K, dHm = 280 kJ/mol, dCp = 3.30 kJ/(mol K).
Used by content/biophysics/biophysics/protein-folding.md.
Writes a small hand-built SVG next to this script.
"""
from math import log, exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
MID = 'text-anchor="middle"'
END = 'text-anchor="end"'
BOLD = ' font-weight="bold"'
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 340" width="720" height="340" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
     'stroke-linecap="round" stroke-linejoin="round">']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


def line(pts, col, dash=""):
    p = " ".join(f"{x},{y}" for x, y in pts)
    o.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="{dash}"/>')


def f(q, J):
    return -J * q * q / 2 - (1 - q) * J / 2 + q * log(q) + (1 - q) * log(1 - q)


# --- left: f(q) - f(1/2), from -0.08 to 0.24 kT per residue ---
X0, X1, Y0, Y1 = 70, 320, 270, 50
px = lambda q: round(X0 + q * (X1 - X0))
py = lambda v: round(Y0 - (v + 0.08) / 0.32 * (Y0 - Y1))
text(195, 20, "Free energy per residue at the midpoint", MID + BOLD)
t = "".join(f"M{px(q)} {Y0}v5" for q in (0, .5, 1)) + "".join(f"M{X0} {py(v)}h-5" for v in (0, .1, .2))
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{t}" fill="none" stroke="{INK}"/>')
for q in ("0", "0.5", "1"):
    text(px(float(q)), Y0 + 19, q, MID)
for v in ("0", "0.1", "0.2"):
    text(X0 - 9, py(float(v)) + 4, v, END)
text(195, 308, "fraction of native residues", MID)
text(24, 160, "free energy (kT)", MID + ' transform="rotate(-90 24 160)"')
qs = [i / 200 for i in range(1, 200)]
for J, col, dash in ((3, BLUE, "7 4"), (5, RED, "")):
    d = [(q, f(q, J) - f(.5, J)) for q in qs]
    line([(px(q), py(v)) for q, v in d[3::8] if v <= 0.24], col, dash)
    if J == 5:
        qm, vm = min((p for p in d if p[0] > .5), key=lambda p: p[1])
print(f"J=5: minima at q={1 - qm:.3f}, {qm:.3f}; barrier {-vm:.4f} kT per residue; g={exp(2.5):.1f}")
text(195, 90, "weak coupling, J = 3", MID + f' fill="{BLUE}"')
text(195, 106, "one minimum", MID + f' fill="{BLUE}"')
text(px(1 - qm) + 4, 262, "unfolded", MID + f' fill="{RED}"')
text(px(qm) - 2, 262, "native", MID + f' fill="{RED}"')
text(195, 236, "J = 5", MID + f' fill="{RED}"')
text(195, 252, "strong coupling", MID + f' fill="{RED}"')

# --- right: stability curve, 200 to 370 K, -20 to 40 kJ/mol ---
TM, HM, CP = 350.0, 280.0, 3.30
G = lambda T: HM * (1 - T / TM) + CP * (T - TM - T * log(T / TM))
A0, A1, B0, B1 = 440, 700, 270, 50
ax = lambda T: round(A0 + (T - 200) / 170 * (A1 - A0))
ay = lambda g: round(B0 - (g + 20) / 60 * (B0 - B1))
text(570, 20, "Stability of the native state", MID + BOLD)
t = "".join(f"M{ax(T)} {B0}v5" for T in (200, 250, 300, 350)) + "".join(f"M{A0} {ay(g)}h-5" for g in (-20, 0, 20, 40))
o.append(f'<path d="M{A0} {B1}V{B0}H{A1}{t}" fill="none" stroke="{INK}"/>')
o.append(f'<path d="M{A0} {ay(0)}H{A1}" stroke="{INK}" stroke-width="0.9" stroke-dasharray="3 3"/>')
for T in (200, 250, 300, 350):
    text(ax(T), B0 + 19, str(T), MID)
for g in (-20, 0, 20, 40):
    text(A0 - 9, ay(g) + 4, str(g).replace("-", "−"), END)
text(570, 308, "temperature (K)", MID)
text(390, 160, "unfolding free energy (kJ/mol)", MID + ' transform="rotate(-90 390 160)"')
line([(ax(T), ay(G(T))) for T in range(200, 371, 5) if G(T) > -20], GREEN)
lo, hi = 150.0, 250.0
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if G(m) < 0 else (lo, m)
Ts = TM * exp(-HM / (TM * CP))
print(f"cold {lo:.1f} K, max {G(Ts):.1f} at {Ts:.1f} K, G(298.15)={G(298.15):.1f}")
for T in (lo, TM):
    o.append(f'<circle cx="{ax(T)}" cy="{ay(0)}" r="5" fill="white" stroke="{INK}" stroke-width="1.6"/>')
o.append(f'<circle cx="{ax(298.15)}" cy="{ay(G(298.15))}" r="4.5" fill="{INK}"/>')
text(ax(298) + 9, ay(G(298.15)) - 5, "25 °C")
text(ax(280), 150, "native", MID + f' fill="{GREEN}"')
text(ax(280), 166, "favoured", MID + f' fill="{GREEN}"')
text(ax(lo) + 6, ay(0) + 22, "cold unfolding")
text(ax(TM) - 12, ay(0) + 22, "heat unfolding", END)
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
