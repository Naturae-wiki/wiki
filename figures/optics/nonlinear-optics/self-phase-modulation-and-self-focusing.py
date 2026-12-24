"""Three effects of an intensity-dependent refractive index.

Left: a Gaussian pulse and the frequency shift it acquires by self-phase modulation. Centre: its
power spectrum before and after a peak nonlinear phase of 3.5 pi, by a numerical Fourier integral.
Right: root-mean-square radius of a Gaussian beam entering a Kerr medium at its waist, against
distance, for several powers in units of the power at which spreading and focusing balance. For
twice that power the curve stops where the intensity on the axis diverges.
Used by content/optics/nonlinear-optics/kerr-effect.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/nonlinear-optics/self-phase-modulation-and-self-focusing.py
"""
from cmath import exp as cexp
from math import exp, pi, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, YT, YB = 660, 300, 40, 240
X = ((30, 190), (250, 410), (482, 642))     # pixel range of each panel
PHI = 3.5 * pi


def poly(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" '
            f'stroke-width="2"{d}/>')


def scale(panel, lo, hi):
    a, b = X[panel]
    return lambda v: a + (v - lo) / (hi - lo) * (b - a)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none">',
       '<path d="' + "".join(f"M{a} {YT}V{YB}H{b}" for a, b in X) + f'" stroke="{INK}"/>']

# --- Pulse and frequency shift, time in units of T0; the shift is zero at mid-height ---
tx, mid = scale(0, -3, 3), (YT + YB) / 2
ts = [-3 + 0.1 * i for i in range(61)]
out.append(f'<path d="M{X[0][0]} {mid}H{X[0][1]}" stroke="{INK}" stroke-width=".7" stroke-dasharray="1 3"/>')
out.append(poly([(tx(t), YB - 170 * exp(-t * t)) for t in ts], INK))
out.append(poly([(tx(t), mid - 80 * 2 * t * exp(-t * t)) for t in ts], RED, "7 4"))

# --- Spectra: |integral of exp(-t^2/2 + i PHI exp(-t^2)) exp(i w t) dt|^2, each scaled to its peak ---
DT = 0.02
grid = [-6 + DT * i for i in range(601)]


def spectrum(phi, w):
    return abs(sum(cexp(-t * t / 2 + 1j * (phi * exp(-t * t) + w * t)) for t in grid) * DT) ** 2


wx = scale(1, -12, 12)
ws = [-12 + 0.25 * i for i in range(97)]
for phi, color, dash in ((0, BLUE, "2 3"), (PHI, RED, "")):
    s = [(w, spectrum(phi, w)) for w in ws]
    top = max(v for _, v in s)
    out.append(poly([(wx(w), YB - 170 * v / top) for w, v in s], color, dash))

# --- Rms beam radius: (w/w0)^2 = 1 + (1 - p) (z/zR)^2, valid up to the collapse of the centre ---
Z_COLLAPSE = 0.581               # for p = 2, from a numerical solution of the radial envelope equation
zx = scale(2, 0, 1.6)


def ry(r):
    return YB - r / 2 * (YB - YT)


for p, color, dash in ((0, INK, ""), (1, BLUE, "2 3"), (2, RED, "7 4")):
    pts = []
    for i in range(65):
        z = 0.025 * i
        q = 1 + (1 - p) * z * z
        if p == 2 and z > Z_COLLAPSE:
            break
        pts.append((zx(z), ry(sqrt(q))))
    if p == 2:
        xc, yc = zx(Z_COLLAPSE), ry(sqrt(1 - Z_COLLAPSE ** 2))
        pts.append((xc, yc))
        out.append(f'<path d="M{xc - 5:.1f} {yc - 5:.1f}l10 10m0 -10l-10 10" stroke="{RED}" stroke-width="2"/>')
    out.append(poly(pts, color, dash))
ticks = "".join(f"M{zx(v)} {YB}v5" for v in (0, 0.5, 1, 1.5)) + "".join(f"M482 {ry(v)}h-5" for v in (0, 1, 2))
ticks += "".join(f"M{wx(v):.1f} {YB}v5" for v in (-10, 0, 10)) + "".join(f"M{tx(v):.1f} {YB}v5" for v in (-2, 0, 2))
out.append(f'<path d="{ticks}" stroke="{INK}"/></g><g text-anchor="middle">')
T = [(110, 20, INK, "pulse"), (330, 20, INK, "spectrum"), (562, 20, INK, "rms radius / initial"),
     (110, 280, INK, "time / T₀"), (330, 280, INK, "frequency shift × T₀"),
     (562, 280, INK, "distance / Rayleigh range"), (140, 62, INK, "intensity"),
     (52, 194, RED, "shift")]
T += [(zx(v), 259, INK, f"{v:g}") for v in (0, 0.5, 1, 1.5)]
T += [(round(wx(v), 1), 259, INK, str(v).replace("-", "−")) for v in (-10, 0, 10)]
T += [(round(tx(v), 1), 259, INK, str(v).replace("-", "−")) for v in (-2, 0, 2)]
T += [(330, 62, BLUE, "before"), (384, 62, RED, "after")]
out += [f'<text x="{x}" y="{y}" fill="{c}">{t}</text>' for x, y, c, t in T]
out.append('</g><g text-anchor="end">')
out += [f'<text x="473" y="{ry(v) + 4}">{v}</text>' for v in (0, 1, 2)]
out.append("</g>")
out += [f'<text x="{x:.0f}" y="{y:.0f}" fill="{c}">{t}</text>' for x, y, c, t in (
    (zx(.25), ry(1.62), INK, "weak beam"), (zx(1.1), ry(1.07), BLUE, "P = P₀"),
    (zx(.06), ry(.4), RED, "P = 2P₀"), (zx(.6), ry(.62), RED, "collapse"))]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
