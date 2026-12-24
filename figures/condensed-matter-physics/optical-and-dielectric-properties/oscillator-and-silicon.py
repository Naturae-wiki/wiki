"""Dielectric function: one damped oscillator, and measured silicon at 300 K.

Left: eps = 1 + wp^2 / (w0^2 - w^2 - i g w) with wp^2 = 11 w0^2 and g = 0.25 w0.
Right: eps = (n + i kappa)^2 from the optical constants of M. A. Green, Sol. Energ. Mat. Sol. Cells 92,
1305 (2008), as tabulated by refractiveindex.info (CC0).
Used by content/condensed-matter-physics/optical-and-dielectric-properties/dielectric-function.md.

Run: python figures/condensed-matter-physics/optical-and-dielectric-properties/oscillator-and-silicon.py
"""
from pathlib import Path

W, H, Y0, Y1 = 700, 330, 280, 40
# wavelength (um), n, kappa
SILICON = [
    (0.25, 1.665, 3.665), (0.26, 1.757, 4.084), (0.27, 2.068, 4.68), (0.28, 2.959, 5.287),
    (0.29, 4.356, 5.286), (0.30, 4.976, 4.234), (0.31, 5.121, 3.598), (0.32, 5.112, 3.303),
    (0.33, 5.195, 3.1), (0.34, 5.301, 2.977), (0.35, 5.494, 2.938), (0.36, 6.026, 2.966),
    (0.37, 6.891, 2.171), (0.38, 6.616, 0.946), (0.39, 6.039, 0.445), (0.40, 5.613, 0.296),
    (0.41, 5.33, 0.227), (0.42, 5.119, 0.176), (0.43, 4.949, 0.138), (0.44, 4.812, 0.107),
    (0.45, 4.691, 0.0863), (0.46, 4.587, 0.07138), (0.47, 4.497, 0.06209), (0.48, 4.419, 0.055),
    (0.49, 4.35, 0.04913), (0.50, 4.294, 0.04417), (0.55, 4.077, 0.02797), (0.60, 3.94, 0.01993),
    (0.70, 3.772, 0.01053), (0.80, 3.675, 0.005411), (0.90, 3.614, 0.00217), (1.00, 3.572, 0.0005093),
    (1.10, 3.542, 3.064e-05), (1.20, 3.52, 2.101e-07),
]

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(pts, color=INK, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


def vtext(x, y, s):
    return text(0, 0, s, extra=f' transform="translate({x} {y}) rotate(-90)"')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def py(e):
    return Y0 - (e + 22) / 74 * (Y0 - Y1)


def frame(x0, x1, ticks):
    out.append(f'<path d="M{x0} {Y1}V{Y0}H{x1}' + "".join(f"M{x0} {py(v):.1f}h-4" for v in range(-20, 51, 10))
               + "".join(f"M{x:.1f} {Y0}v4" for x, _ in ticks) + f'" fill="none" stroke="{INK}"/>')
    out.append(f'<path d="M{x0} {py(0):.1f}H{x1}" stroke="{INK}" stroke-width="0.6"/>')
    out.extend(text(x0 - 8, py(v) + 4, str(v).replace("-", "−"), anchor="end") for v in range(-20, 51, 10))
    out.extend(text(x, Y0 + 18, s) for x, s in ticks)


def ax(w):
    return 55 + w / 4 * 270


def bx(ev):
    return 400 + (ev - 1) / 4 * 285


frame(55, 325, [(ax(i), str(i)) for i in range(5)])
frame(400, 685, [(bx(i), str(i)) for i in range(1, 6)])
model = [(w, 1 + 11 / complex(1 - w * w, -0.25 * w)) for w in (i / 40 for i in range(161))]
out.append(line([(ax(w), py(z.real)) for w, z in model], BLUE))
out.append(line([(ax(w), py(z.imag)) for w, z in model], RED, 2, "7 3"))
si = [(1.239842 / lam, complex(n, k) ** 2) for lam, n, k in SILICON]
out.append(line([(bx(E), py(z.real)) for E, z in si], BLUE))
out.append(line([(bx(E), py(z.imag)) for E, z in si], RED, 2, "7 3"))
for E, s in ((1.12, "gap"), (3.4, "direct")):
    out.append(line([(bx(E), Y0), (bx(E), Y1 + 4)], INK, 1, "2 3"))
out += [text(bx(1.12) + 5, Y1 + 12, "gap 1.12 eV", anchor="start"), text(bx(3.4) - 5, Y1 + 12, "direct", anchor="end"),
        text(bx(3.4) - 5, Y1 + 27, "transitions", anchor="end"),
        text(bx(2.45), py(24), "ε′", BLUE), text(bx(2.75), py(4), "ε″", RED),
        text(190, 22, "one damped oscillator"), text(542, 22, "silicon at 300 K, from measurements"),
        text(190, 318, "frequency ω / ω₀"), text(542, 318, "photon energy (eV)"),
        vtext(16, 160, "dielectric function")]
for x0 in (ax(1.75),):
    out.append(line([(x0, py(36)), (x0 + 28, py(36))], BLUE))
    out.append(line([(x0, py(30)), (x0 + 28, py(30))], RED, 2, "7 3"))
    out += [text(x0 + 34, py(36) + 4, "real part ε′", BLUE, "start"), text(x0 + 34, py(30) + 4, "imaginary part ε″", RED, "start")]
out += [f'<circle cx="{ax(12 ** 0.5):.1f}" cy="{py(0):.1f}" r="4" fill="#fff" stroke="{BLUE}" stroke-width="2"/>',
        text(ax(12 ** 0.5), py(0) - 10, "ε′ = 0", BLUE)]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
