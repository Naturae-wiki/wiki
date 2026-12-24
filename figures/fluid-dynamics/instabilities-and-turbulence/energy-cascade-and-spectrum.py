"""The turbulent energy cascade, and model spectra at two Reynolds numbers.

Left: schematic cascade, with eddies halved in size at each step while the same power passes
through all of them. Right: energy spectrum in Kolmogorov units from the standard model
E = 1.5 eps^(2/3) k^(-5/3) f_L f_eta (Pope's fits: c_L = 6.78, beta = 5.2, c_eta = 0.40), for
two ratios between the largest and the smallest scale.
Used by content/fluid-dynamics/instabilities-and-turbulence/kolmogorov-cascade.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import cos, exp, log10, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def poly(pts, color, w=2.0, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


def down(x, y0, y1, color, w=2):
    return (f'<path d="M{x} {y0}V{y1 - 8}" stroke="{color}" stroke-width="{w}"/>'
            f'<polygon points="{x},{y1} {x - 5},{y1 - 9} {x + 5},{y1 - 9}" fill="{color}"/>')


def eddy(x, y, r, sense):
    """Circle with a gap and an arrowhead: sense +1 clockwise on the page."""
    a0, a1 = -.3 * pi, 1.45 * pi
    if sense < 0:
        a0, a1 = pi - a0, pi - a1
    ax, ay, bx, by = x + r * cos(a0), y + r * sin(a0), x + r * cos(a1), y + r * sin(a1)
    s = f'<path d="M{ax:.1f} {ay:.1f}A{r} {r} 0 1 {1 if sense > 0 else 0} {bx:.1f} {by:.1f}" stroke="{BLUE}" stroke-width="1.6"/>'
    if r > 5:
        tx, ty, h = -sin(a1) * sense, cos(a1) * sense, min(7, r * .4)
        s += (f'<polygon points="{bx + h * tx:.1f},{by + h * ty:.1f} {bx - .5 * h * ty:.1f},{by + .5 * h * tx:.1f} '
              f'{bx + .5 * h * ty:.1f},{by - .5 * h * tx:.1f}" fill="{BLUE}"/>')
    return s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

# --- Left: cascade ---
out.append(text(160, 20, "Energy passed from size to size"))
y, x0, x1 = 62, 24, 224
for n in range(4):
    r = 25 / 2 ** n
    m = 4 * 2 ** n
    for i in range(m):
        out.append(eddy(round(x0 + (i + .5) * (x1 - x0) / m, 1), y, round(r - 1.2, 1), 1 if i % 2 else -1))
    if n < 3:
        out.append(down(124, y + r + 5, y + r + 29, RED))
    y += round(r + 34 + r / 2)
out.append(down(124, y - 28, y - 2, RED))
out.append(text(124, y + 15, "heat", RED))
out.append(text(238, 60, "power fed in", RED, "start") + text(238, 77, "at size L", RED, "start"))
out.append(text(238, 128, "the same", RED, "start") + text(238, 145, "power passes", RED, "start"))
out.append(text(238, 162, "every step", RED, "start"))
out.append(text(238, 218, "viscosity", RED, "start") + text(238, 235, "takes over", RED, "start"))

# --- Right: spectra ---
XL, YB, XR, YT = 410, 262, 646, 40
KMIN, KMAX, EMIN, EMAX = -5, .5, -4, 8


def px(lk):
    return XL + (lk - KMIN) / (KMAX - KMIN) * (XR - XL)


def py(le):
    return YB - (le - EMIN) / (EMAX - EMIN) * (YB - YT)


def spectrum(k, ratio):
    kl = k * ratio
    f_l = (kl / sqrt(kl * kl + 6.78)) ** (5 / 3 + 2)
    f_e = exp(-5.2 * ((k ** 4 + .40 ** 4) ** .25 - .40))
    return 1.5 * k ** (-5 / 3) * f_l * f_e


def power(x, y, n):
    """10 to the n, centred on x."""
    if n == 0:
        return text(x, y, "1")
    e = str(n).replace("-", "−")
    return text(x + 2, y, "10", anchor="end") + f'<text x="{x + 3:.0f}" y="{y - 6:.0f}" fill="{INK}" font-size="10">{e}</text>'


out.append(f'<path d="M{XL} {YT}V{YB}H{XR}" stroke="{INK}"/>')
for n in range(-5, 1):
    out.append(f'<path d="M{px(n):.1f} {YB}v4" stroke="{INK}"/>')
    if n % 2 == 0:
        out.append(power(px(n), YB + 20, n))
for n in range(-4, 9, 4):
    out.append(f'<path d="M{XL - 4} {py(n):.1f}h4" stroke="{INK}"/>' + power(XL - (12 if n == 0 else 21), py(n) + 5, n))
for ratio, color, dash in ((1e4, RED, ""), (1e2, BLUE, "7 4")):
    pts = [(lk, log10(spectrum(10 ** lk, ratio))) for lk in [-5 + 5.5 * i / 70 for i in range(71)]]
    out.append(poly([(px(a), py(b)) for a, b in pts if b > EMIN], color, 2.4, dash))
out.append(poly([(px(a), py(1.1 - 5 / 3 * a)) for a in (-3.2, -1.2)], INK, 1.4, "2 3"))
out.append(text(px(-2.05), py(5.0), "slope −5/3", INK, "start"))
out.append(text(px(-4.1), py(4.1), "large Re", RED, "start") + text(px(-1.85), py(-.8), "smaller Re", BLUE))
out.append(text((XL + XR) / 2, 20, "Energy spectrum (Kolmogorov units)"))
out.append(text((XL + XR) / 2, YB + 44, "wavenumber × Kolmogorov length"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
