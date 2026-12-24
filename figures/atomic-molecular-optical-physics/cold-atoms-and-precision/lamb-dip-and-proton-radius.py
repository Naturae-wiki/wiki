"""Two results of Doppler-free spectroscopy.

Left: absorption of a weak probe beam in a gas, alone (dashed) and with a strong opposite pump beam
(solid). The velocities have a Gaussian distribution whose Doppler width (FWHM) is 20 natural
widths; the pump, with saturation parameter 1, removes atoms from the lower state.
Right: each hydrogen line gives a relation between the Rydberg constant and the proton radius;
the two measured lines fix both. Only the leading nuclear-size term is needed for the slopes.
Used by content/atomic-molecular-optical-physics/cold-atoms-and-precision/precision-spectroscopy.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/atomic-molecular-optical-physics/cold-atoms-and-precision/lamb-dip-and-proton-radius.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, size=12, box=0):
    """A label; box > 0 puts a white rectangle of that width behind it."""
    if box:
        x0 = {"start": x, "middle": x - box / 2, "end": x - box}[anchor]
        out.append(f'<rect x="{x0 - 2:.1f}" y="{y - size:.1f}" width="{box + 4}" '
                   f'height="{size + 4}" fill="#fff"/>')
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" '
               f'font-size="{size}">{s}</text>')


def path(d, color=INK, width=1.0, dash="", fill="none"):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{extra}/>')


def curve(points, color=INK, width=2.0, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points), color, width, dash)


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


Y0, Y1 = 254, 40
# --- Left: frequencies in units of the natural width (FWHM = 1) ---
SIG = 20 / (8 * log(2)) ** 0.5
S0 = 1.0


def absorption(delta, pump):
    """Probe absorption: sum over Doppler shifts u of the atoms, probe at delta - u, pump at delta + u."""
    total, du = 0.0, 0.05
    for i in range(-900, 901):
        u = i * du
        diff = 1.0
        if pump:                       # population difference left by the pump
            diff = 1 - S0 / (1 + S0 + 4 * (delta + u) ** 2)
        total += exp(-u * u / (2 * SIG * SIG)) * diff / (1 + 4 * (delta - u) ** 2) * du
    return total


NORM = absorption(0, False)


def lx(d):
    return 52 + (d + 24) / 48 * 244


def ly(a):
    return Y0 - a / 1.1 * (Y0 - Y1)


grid = [d / 2 for d in range(-48, -7)] + [d / 8 for d in range(-31, 32)] + [d / 2 for d in range(8, 49)]
curve([(lx(d), ly(absorption(d, False) / NORM)) for d in grid[::3]], INK, 1.3, "5 3")
curve([(lx(d), ly(absorption(d, True) / NORM)) for d in grid], BLUE)
path(f"M52 {Y1 - 8}V{Y0}H296")
path("".join(f"M{lx(t):.1f} {Y0}v4" for t in (-20, -10, 0, 10, 20)) + "".join(f"M52 {ly(a):.1f}h-4" for a in (0, .5, 1)))
for t in (-20, -10, 0, 10, 20):
    text(lx(t), Y0 + 17, str(t).replace("-", "−"), "middle")
for a in (0, .5, 1):
    text(45, ly(a) + 4, f"{a:g}", "end")
text(174, Y0 + 38, "detuning / natural width", "middle")
vtext(14, (Y0 + Y1) / 2, "probe absorption (relative)")
path("M126 217h24", INK, 1.3, "5 3")
text(155, 221, "probe alone")
path("M126 236h24", BLUE, 2)
text(155, 240, "with pump")

# --- Right: Rydberg constant against proton radius ---
F12, F26 = 2466061413187035.0, 730690248610790.0   # measured frequencies, Hz
ERR26 = 480.0                                       # uncertainty of the 2S-6P line, Hz
R0, K0 = 0.8406, 1.105e6                            # radius, fm, and its 1S energy shift, Hz


def rel(r, f, weight):
    """Relative change of the Rydberg constant (ppt) needed to keep the line f at its measured place."""
    return weight * K0 * ((r / R0) ** 2 - 1) / f * 1e12


def rx(r):
    return 400 + (r - 0.825) / 0.06 * 244


def ry(y):
    return Y0 - (y + 12) / 54 * (Y0 - Y1)


rs = [0.829 + i * 0.0056 for i in range(11)]
b = ERR26 / F26 * 1e12
up = [(rx(r), ry(rel(r, F26, 1 / 8) + b)) for r in rs]
lo = [(rx(r), ry(rel(r, F26, 1 / 8) - b)) for r in rs]
path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in up + lo[::-1]) + "Z", "none", 0, fill="#d9b9b2")
curve([(rx(r), ry(rel(r, F26, 1 / 8))) for r in rs], RED, 1.6, "7 4")
curve([(rx(r), ry(rel(r, F12, 7 / 8))) for r in rs], BLUE, 2)
out.append(f'<circle cx="{rx(R0):.1f}" cy="{ry(0):.1f}" r="4.5" fill="{INK}"/>')
path(f"M{rx(0.8751):.1f} {ry(38):.1f}V{Y0}", GREEN, 1.5, "2 4")
path(f"M400 {Y1 - 8}V{Y0}H644")
xt = (0.83, 0.84, 0.85, 0.86, 0.87, 0.88)
path("".join(f"M{rx(t):.1f} {Y0}v4" for t in xt) + "".join(f"M400 {ry(a):.1f}h-4" for a in (-10, 0, 10, 20, 30, 40)))
for t in xt:
    text(rx(t), Y0 + 17, f"{t:.2f}", "middle")
for a in (-10, 0, 10, 20, 30, 40):
    text(393, ry(a) + 4, str(a).replace("-", "−"), "end")
text(522, Y0 + 38, "proton radius (fm)", "middle")
vtext(358, (Y0 + Y1) / 2, "change of Rydberg constant (ppt)")
text(rx(0.853), ry(21), "1S–2S", "end", BLUE)
text(rx(0.853), ry(-4.5), "2S–6P", "start", RED)
text(rx(0.8751) - 6, ry(-8), "2014 value", "end", GREEN)
text(rx(R0) - 4, ry(4), "0.8406", "end")
text(174, 18, "saturated absorption", "middle")
text(522, 18, "two lines fix two constants", "middle")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
