"""Earth's radiative balance in two pictures.

(a) Blackbody spectra of the Sun (5772 K) and of the Earth's emission (255 K), each drawn as
    lambda * B_lambda and scaled to a peak of 1, against wavelength on a log axis: the two
    hardly overlap, which is why "shortwave in, longwave out" can be treated separately.
(b) Surface temperature of the one-layer model, Ts = Te * (2 / (2 - eps))^(1/4), against the
    infrared absorptivity eps of the atmospheric layer, with Te = 254.8 K from
    S = 1366 W/m^2 and albedo 0.30. Marked: no atmosphere (eps = 0), eps = 0.78 (288 K) and a
    fully absorbing layer (eps = 1, 303 K).
Used by content/geophysics/climate-and-energy/earths-radiative-balance.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/climate-and-energy/radiative-balance-spectra-and-layer-model.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H_C_K = 1.4388e-2  # h c / k_B in m K
SIGMA, S0, ALBEDO = 5.670e-8, 1366.0, 0.30
TE = (S0 * (1 - ALBEDO) / (4 * SIGMA)) ** 0.25
W, H = 720, 340
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       'font-family="sans-serif">']


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
               f'text-anchor="{anchor}"{extra}>{s}</text>')


def path(pts, colour, dash=None):
    d = " ".join(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(pts))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2"{da}/>')


def axes(x0, x1, y0, y1, xlabel, ylabel, title):
    out.append(f'<path d="M {x0} {y0} L {x0} {y1} L {x1} {y1}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    text((x0 + x1) / 2, y1 + 40, xlabel, size=13)
    xm = x0 - 46
    text(xm, (y0 + y1) / 2, ylabel, size=13, extra=f' transform="rotate(-90 {xm} {(y0 + y1) / 2})"')
    text((x0 + x1) / 2, y0 - 10, title, size=13)


def xtick(x, y, label):
    out.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y + 5}" stroke="{INK}"/>')
    text(x, y + 19, label)


def ytick(x, y, label):
    out.append(f'<line x1="{x - 5}" y1="{y:.1f}" x2="{x}" y2="{y:.1f}" stroke="{INK}"/>')
    text(x - 9, y + 4, label, anchor="end")


# (a) spectra
x0, x1, y0, y1 = 80, 330, 40, 260
lmin, lmax = -1.0, 2.0  # log10 of wavelength in micrometres
sx = lambda lg: x0 + (x1 - x0) * (lg - lmin) / (lmax - lmin)
sy = lambda v: y1 - (y1 - y0) * v
axes(x0, x1, y0, y1, "wavelength (\u03bcm)", "\u03bb B\u03bb, scaled", "(a) sunlight in, infrared out")
for lg, lab in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
    xtick(sx(lg), y1, lab)
for v in (0, 0.5, 1):
    ytick(x0, sy(v), f"{v:g}")


def spectrum(T):
    lgs = [lmin + (lmax - lmin) * i / 75 for i in range(76)]
    vals = []
    for lg in lgs:
        lam = 10 ** lg * 1e-6
        x = H_C_K / (lam * T)
        vals.append(lam ** -4 / math.expm1(x) if x < 700 else 0.0)
    peak = max(vals)
    return [(sx(lg), sy(v / peak)) for lg, v in zip(lgs, vals)]


path(spectrum(5772), OCHRE)
path(spectrum(TE), RED, "6 4")
text(sx(-0.95), sy(0.9), "Sun, 5772 K", OCHRE, 12, "start")
text(sx(1.5), sy(0.92), "Earth, 255 K", RED, 12, "start")
out.append(f'<line x1="{sx(math.log10(4)):.1f}" y1="{y0}" x2="{sx(math.log10(4)):.1f}" y2="{y1}" stroke="{INK}" stroke-width="0.8" stroke-dasharray="2 3"/>')
text(sx(math.log10(4)) + 4, sy(0.3), "4 \u03bcm", INK, 11, "start")

# (b) one-layer model
x0, x1, y0, y1 = 460, 690, 40, 260
tmin, tmax = 250.0, 310.0
sx = lambda e: x0 + (x1 - x0) * e
sy = lambda t: y1 - (y1 - y0) * (t - tmin) / (tmax - tmin)
axes(x0, x1, y0, y1, "infrared absorptivity \u03b5 of the layer", "surface temperature (K)", "(b) one-layer greenhouse model")
for e in (0, 0.25, 0.5, 0.75, 1):
    xtick(sx(e), y1, f"{e:g}")
for t in (250, 270, 290, 310):
    ytick(x0, sy(t), f"{t}")
ts = lambda e: TE * (2 / (2 - e)) ** 0.25
path([(sx(i / 40), sy(ts(i / 40))) for i in range(41)], BLUE)
for e, lab, dx, dy, anchor in ((0.0, f"no atmosphere: {TE:.0f} K", 10, 4, "start"),
                               (0.78, f"\u03b5 = 0.78: {ts(0.78):.0f} K", -10, -10, "end"),
                               (1.0, f"{ts(1.0):.0f} K", -8, 20, "end")):
    out.append(f'<circle cx="{sx(e):.1f}" cy="{sy(ts(e)):.1f}" r="4" fill="{RED}"/>')
    text(sx(e) + dx, sy(ts(e)) + dy, lab, RED, 12, anchor)
out.append(f'<line x1="{x0}" y1="{sy(288):.1f}" x2="{x1}" y2="{sy(288):.1f}" stroke="{GREEN}" stroke-width="1" stroke-dasharray="5 4"/>')
text(x0 + 4, sy(288) - 6, "observed", GREEN, 11, "start")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
