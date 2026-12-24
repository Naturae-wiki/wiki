"""Absorption, spontaneous emission and stimulated emission, and when stimulated emission wins.

Top: the three radiative processes between a lower level 1 and an upper level 2. A photon of
energy h nu = E2 - E1 is absorbed; an excited atom emits on its own, in a random direction and
phase; an incoming photon triggers emission of a second photon in the same mode, drawn as an
identical wave in step with the first. Bottom: the ratio of stimulated to spontaneous emission
in thermal radiation, equal to the mean number of photons per mode
nbar = 1 / (exp(h nu / k T) - 1), against wavelength for T = 300 K and T = 5800 K. Above the
line nbar = 1 stimulated emission dominates.
Used by content/optics/lasers/stimulated-emission.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/lasers/stimulated-emission-processes.py
"""
from math import expm1, log, log10, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H_PLANCK, C_LIGHT, K_B = 6.62607015e-34, 299792458.0, 1.380649e-23
C2 = H_PLANCK * C_LIGHT / K_B          # second radiation constant, m K
W, H = 680, 460


def nbar(lam, T):
    """Mean photon number per mode of black-body radiation at wavelength lam (m)."""
    return 1.0 / expm1(C2 / (lam * T))


def wave(x0, y0, length, color, phase=0.0, dash=""):
    """A photon drawn as three wavelengths of a sine wave, ending in an arrowhead."""
    pts = " ".join(f"{round(x0 + t)},{round(y0 - 6 * sin(2 * pi * 3 * t / (length - 8) + phase))}"
                   for t in range(0, length - 7, 2))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    xe = x0 + length
    return (f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{st}/>'
            f'<polygon points="{xe},{y0} {xe - 8},{y0 - 4} {xe - 8},{y0 + 4}" fill="{color}"/>')


def levels(x0, full, empty):
    """Two horizontal levels at rows 60 (E2) and 150 (E1). A filled dot marks where the atom
    ends up, a dashed circle where it started."""
    s = f'<path d="M{x0} 60h120M{x0} 150h120" stroke="{INK}" stroke-width="2"/>'
    row = {2: 60, 1: 150}
    s += f'<circle cx="{x0 + 60}" cy="{row[full]}" r="7" fill="{INK}"/>'
    s += (f'<circle cx="{x0 + 60}" cy="{row[empty]}" r="7" fill="none" stroke="{INK}" '
          f'stroke-dasharray="3 2"/>')
    return s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
# --- top: three processes; each panel has its atom at x0 + 60 ---
panels = [(40, "absorption", BLUE), (270, "spontaneous emission", GREEN),
          (500, "stimulated emission", RED)]
for x0, name, color in panels:
    out.append(f'<text x="{x0 + 60}" y="25" text-anchor="middle">{name}</text>')
    out.append(f'<text x="{x0 - 6}" y="64" text-anchor="end">2</text>')
    out.append(f'<text x="{x0 - 6}" y="154" text-anchor="end">1</text>')
# absorption: atom goes 1 -> 2, photon disappears
x0 = 40
out.append(levels(x0, 2, 1))
out.append(wave(x0 - 30, 105, 62, BLUE))
out.append(f'<path d="M{x0 + 60} 140V72" stroke="{BLUE}" stroke-dasharray="4 3"/>'
           f'<polygon points="{x0 + 60},68 {x0 + 56},76 {x0 + 64},76" fill="{BLUE}"/>')
# spontaneous: 2 -> 1, photon in a random direction (drawn up-right, dotted wave)
x0 = 270
out.append(levels(x0, 1, 2))
out.append(f'<path d="M{x0 + 60} 70V138" stroke="{GREEN}" stroke-dasharray="4 3"/>'
           f'<polygon points="{x0 + 60},142 {x0 + 56},134 {x0 + 64},134" fill="{GREEN}"/>')
out.append(f'<g transform="rotate(-35 {x0 + 70} 105)">{wave(x0 + 72, 105, 62, GREEN, 1.3)}</g>')
out.append(f'<text x="{x0 + 60}" y="180" text-anchor="middle" font-size="11">any direction, any phase</text>')
# stimulated: 2 -> 1, incoming photon plus an identical copy
x0 = 500
out.append(levels(x0, 1, 2))
out.append(wave(x0 - 30, 105, 62, RED))
out.append(f'<path d="M{x0 + 60} 70V138" stroke="{RED}" stroke-dasharray="4 3"/>'
           f'<polygon points="{x0 + 60},142 {x0 + 56},134 {x0 + 64},134" fill="{RED}"/>')
out.append(wave(x0 + 78, 92, 62, RED))
out.append(wave(x0 + 78, 118, 62, RED))
out.append(f'<text x="{x0 + 60}" y="180" text-anchor="middle" font-size="11">same mode: two photons in step</text>')
out.append(f'<text x="{40 + 60}" y="180" text-anchor="middle" font-size="11">photon hν = E₂ − E₁ used up</text>')

# --- bottom: nbar against wavelength ---
X0, X1, Y0, Y1 = 90, 560, 420, 230
L_MIN, L_MAX = -7, 0          # log10 of wavelength in metres
N_MIN, N_MAX = -6, 4          # log10 of nbar


def px(lg):
    return round(X0 + (lg - L_MIN) / (L_MAX - L_MIN) * (X1 - X0))


def py(lg):
    return round(Y0 - (lg - N_MIN) / (N_MAX - N_MIN) * (Y0 - Y1))


ticks = "".join(f"M{px(l)} {Y0}v4" for l in range(L_MIN, L_MAX + 1))
ticks += "".join(f"M{X0} {py(n)}h-4" for n in range(N_MIN, N_MAX + 1, 2))
out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(0)}H{X1}" stroke="{INK}" stroke-dasharray="2 3"/>')
for T, color, dash, mark in ((300, BLUE, "", "circle"), (5800, OCHRE, "7 4", "square")):
    pts = []
    for k in range(0, 141):
        lg = L_MIN + k * (L_MAX - L_MIN) / 140
        n = nbar(10 ** lg, T)
        if n > 0 and N_MIN <= log10(n) <= N_MAX:
            pts.append(f"{px(lg)},{py(log10(n))}")
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="2"{st}/>')
    lam1 = C2 / (T * log(2))          # wavelength where nbar = 1
    x, y = px(log10(lam1)), py(0)
    if mark == "circle":
        out.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{color}"/>')
    else:
        out.append(f'<rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="{color}"/>')
    lab = f"{lam1 * 1e6:.0f} µm" if lam1 > 1e-5 else f"{lam1 * 1e6:.1f} µm"
    out.append(f'<text x="{x + 6}" y="{y + 16}" fill="{color}" font-size="11">{lab}</text>')
# labels
SUP = {-6: "⁻⁶", -4: "⁻⁴", -2: "⁻²", 0: "⁰", 2: "²", 4: "⁴"}
names = {-7: "100 nm", -6: "1 µm", -5: "10 µm", -4: "100 µm", -3: "1 mm", -2: "1 cm",
         -1: "10 cm", 0: "1 m"}
out.append('<g text-anchor="middle" font-size="11">')
for l in range(L_MIN, L_MAX + 1):
    out.append(f'<text x="{px(l)}" y="{Y0 + 16}">{names[l]}</text>')
out.append("</g>")
out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 34}" text-anchor="middle">wavelength</text>')
out.append('<g text-anchor="end" font-size="11">')
for n in range(N_MIN, N_MAX + 1, 2):
    out.append(f'<text x="{X0 - 7}" y="{py(n) + 4}">10{SUP[n]}</text>')
out.append("</g>")
out.append(f'<text transform="translate(28 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">'
           f'stimulated / spontaneous</text>')
out.append(f'<text x="{X1 + 10}" y="{py(3)}" fill="{BLUE}">T = 300 K</text>')
out.append(f'<text x="{X1 + 10}" y="{py(3) + 16}" fill="{BLUE}" font-size="11">(solid)</text>')
out.append(f'<text x="{X1 + 10}" y="{py(-1)}" fill="{OCHRE}">T = 5800 K</text>')
out.append(f'<text x="{X1 + 10}" y="{py(-1) + 16}" fill="{OCHRE}" font-size="11">(dashed)</text>')
out.append(f'<text x="{X1 + 10}" y="{py(0) + 4}" font-size="11">n̄ = 1</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
