"""Dispersion relation of Langmuir waves (Bohm-Gross).

Frequency omega / omega_pe against wavenumber k lambda_D for
omega^2 = omega_pe^2 (1 + 3 k^2 lambda_D^2), with the cold-plasma oscillation omega = omega_pe
and the short-wavelength asymptote omega = sqrt(3) k v_th for comparison. The shaded band,
k lambda_D above 0.3, is where kinetic theory predicts strong Landau damping and the fluid
result stops being reliable. The two markers are the worked examples of the page: a glow
discharge with n = 1e16 m^-3 and T_e = 3e4 K, at wavelengths of 1 cm and 2 mm.
Used by content/plasma-physics/waves-and-instabilities/langmuir-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/waves-and-instabilities/bohm-gross-dispersion.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 640, 300
X0, X1, Y0, Y1 = 60, 410, 250, 24   # plot frame in pixels
KMAX, WMAX = 1.0, 2.0               # k lambda_D up to KMAX, omega / omega_pe up to WMAX
K_DAMP = 0.3                        # start of the strongly damped band

# Worked example: glow discharge.
E, ME, EPS0, KB = 1.602176634e-19, 9.1093837015e-31, 8.8541878128e-12, 1.380649e-23
N0, TE = 1e16, 3e4
LAMBDA_D = math.sqrt(EPS0 * KB * TE / (N0 * E * E))
EXAMPLES = [(0.01, "circle", "λ = 1 cm"), (0.002, "square", "λ = 2 mm")]


def bohm_gross(x):
    return math.sqrt(1 + 3 * x * x)


def px(x):
    return X0 + x / KMAX * (X1 - X0)


def py(w):
    return Y0 - w / WMAX * (Y0 - Y1)


def line(f, x0, x1, color, dash="", width=2, n=50):
    pts = " ".join(f"{px(x):.0f},{py(f(x)):.0f}"
                   for x in (x0 + (x1 - x0) * k / n for k in range(n + 1)))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>'


def marker(kind, x, y):
    if kind == "circle":
        return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{INK}"/>'
    return f'<rect x="{x - 5:.0f}" y="{y - 5:.0f}" width="10" height="10" fill="{INK}"/>'


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    out.append(f'<rect x="{px(K_DAMP):.0f}" y="{Y1}" width="{X1 - px(K_DAMP):.0f}" height="{Y0 - Y1}" '
               f'fill="{OCHRE}" fill-opacity="0.15"/>')
    out.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
    for k in range(6):
        x = k / 5
        out.append(f'<path d="M{px(x):.0f} {Y0}v4" stroke="{INK}"/>'
                   f'<text x="{px(x):.0f}" y="{Y0 + 17}" text-anchor="middle">{x:.1f}</text>')
    for k in range(5):
        w = k / 2
        out.append(f'<path d="M{X0} {py(w):.0f}h-4" stroke="{INK}"/>'
                   f'<text x="{X0 - 7}" y="{py(w) + 4:.0f}" text-anchor="end">{w:.1f}</text>')
    out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}" text-anchor="middle">'
               'wavenumber k λ_D</text>')
    out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">'
               'frequency ω / ω_pe</text>')
    out.append(line(lambda x: 1.0, 0, KMAX, BLUE, "7 4"))
    x_top = min(KMAX, WMAX / math.sqrt(3))
    out.append(line(lambda x: math.sqrt(3) * x, 0, x_top, GREEN, "2 4"))
    out.append(line(bohm_gross, 0, KMAX, RED))
    for lam, kind, _ in EXAMPLES:
        x = 2 * math.pi / lam * LAMBDA_D
        out.append(marker(kind, px(x), py(bohm_gross(x))))
    out.append(f'<text x="{px(0.66):.0f}" y="{py(0.5):.0f}" text-anchor="middle" fill="{OCHRE}">'
               'strong Landau damping</text>')
    out.append(f'<text x="{px(0.66):.0f}" y="{py(0.5) + 16:.0f}" text-anchor="middle" fill="{OCHRE}">'
               '(fluid result unreliable)</text>')

    # Legend, with each line style repeated.
    lx, ly = 430, 50
    items = [(RED, "", "Bohm–Gross:"), (BLUE, "7 4", "cold plasma:"), (GREEN, "2 4", "asymptote:")]
    texts = ["ω² = ω_pe²(1 + 3k²λ_D²)", "ω = ω_pe", "ω = √3 k v_th"]
    for i, ((color, dash, name), t) in enumerate(zip(items, texts)):
        y = ly + 44 * i
        da = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<path d="M{lx} {y}h28" stroke="{color}" stroke-width="2"{da}/>'
                   f'<text x="{lx + 36}" y="{y + 4}">{name}</text>'
                   f'<text x="{lx}" y="{y + 21}">{t}</text>')
    y = ly + 44 * 3 + 6
    out.append(f'<text x="{lx}" y="{y}">glow discharge,</text>'
               f'<text x="{lx}" y="{y + 16}">λ_D = {LAMBDA_D * 1e3:.2f} mm:</text>')
    for i, (lam, kind, label) in enumerate(EXAMPLES):
        yy = y + 38 + 22 * i
        x = 2 * math.pi / lam * LAMBDA_D
        out.append(marker(kind, lx + 8, yy - 4))
        out.append(f'<text x="{lx + 22}" y="{yy}">{label}, kλ_D = {x:.3f}</text>')
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
