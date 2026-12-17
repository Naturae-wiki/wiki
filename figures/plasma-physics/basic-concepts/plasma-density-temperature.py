"""Where plasmas live: electron density against temperature, on logarithmic axes.

Grey dashed lines are lines of constant Debye length, lambda_D = 69 sqrt(T/n) m (T in kelvin, n in
m^-3). The solid line is N_D = 1, where a Debye sphere holds one electron; a classical plasma needs
N_D >> 1, so it lies well below and to the right of that line. Points are rounded typical values,
computed for this figure, not measurements of particular plasmas.
Used by content/plasma-physics/basic-concepts/plasma-state.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/basic-concepts/plasma-density-temperature.py
"""
import math
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 570, 360
X0, X1, Y0, Y1 = 70, 470, 320, 20  # frame in pixels
TMIN, TMAX, NMIN, NMAX = 2, 9, -2, 34  # log10 T (K) and log10 n (m^-3)
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
LD_COEF = 69.0  # lambda_D = LD_COEF * sqrt(T / n) in metres
# (name, log10 n, log10 T, label side).
PLASMAS = [("solar core", 32, 7, "end"), ("tokamak", 20, 8, "end"), ("glow discharge", 16, 4.5, "start"),
           ("ionosphere", 12, 3, "start"), ("solar wind", 7, 5, "start"), ("intergalactic gas", 0, 6, "start")]


def px(log_t):
    return X0 + (log_t - TMIN) / (TMAX - TMIN) * (X1 - X0)


def py(log_n):
    return Y0 - (log_n - NMIN) / (NMAX - NMIN) * (Y0 - Y1)


def clip_line(f, label, dash, color, width):
    """Line log n = f(log T), drawn only inside the frame."""
    pts = [(t, f(t)) for t in [TMIN + i * 0.05 for i in range(141)]]
    pts = [(t, n) for t, n in pts if NMIN <= n <= NMAX]
    if not pts:
        return ""
    d = " ".join(f"{px(t):.1f},{py(n):.1f}" for t, n in (pts[0], pts[-1]))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    t, n = pts[-1]
    return (f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>'
            f'<text x="{px(t) + 4:.1f}" y="{py(n) + 4:.1f}" font-size="10.5" fill="{color}">{label}</text>')


def main():
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    for lam, text in [(1e-9, "λ_D = 1 nm"), (1e-6, "1 μm"), (1e-3, "1 mm"), (1.0, "1 m"), (1e3, "1 km")]:
        c = 2 * math.log10(LD_COEF / lam)
        svg.append(clip_line(lambda t, c=c: c + t, text, "4 4", "#8a8580", 1))
    # N_D = (4 pi / 3) n lambda_D^3 = 1  ->  log n = 2 log10(4 pi / 3 * LD_COEF^3) + 3 log T.
    c1 = 2 * math.log10(4 * math.pi / 3 * LD_COEF ** 3)
    svg.append(clip_line(lambda t: c1 + 3 * t, "N_D = 1", "", RED, 2))
    svg.append(f'<text x="{px(2.3):.1f}" y="{py(31):.1f}" font-size="11" fill="{RED}">not a classical plasma</text>'
               f'<text x="{px(2.3):.1f}" y="{py(29):.1f}" font-size="11" fill="{RED}">(N_D &lt; 1)</text>')
    svg.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
    for t in range(TMIN, TMAX + 1):
        svg.append(f'<path d="M{px(t):.1f} {Y0}v4" stroke="{INK}"/><text x="{px(t):.1f}" y="{Y0 + 17}" '
                   f'text-anchor="middle" font-size="11">10{str(t).translate(SUP)}</text>')
    for n in range(0, NMAX + 1, 5):
        svg.append(f'<path d="M{X0} {py(n):.1f}h-4" stroke="{INK}"/><text x="{X0 - 7}" y="{py(n) + 4:.1f}" '
                   f'text-anchor="end" font-size="11">10{str(n).translate(SUP)}</text>')
    svg.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 36}" text-anchor="middle">electron temperature T (K)</text>'
               f'<text transform="translate({X0 - 48} {(Y0 + Y1) / 2}) rotate(-90)" text-anchor="middle">'
               f'electron density n (m⁻³)</text>')
    for name, ln, lt, side in PLASMAS:
        x, y = px(lt), py(ln)
        dx = 8 if side == "start" else -8
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{BLUE}"/>'
                   f'<text x="{x + dx:.1f}" y="{y + 4:.1f}" text-anchor="{side}">{name}</text>')
    svg.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()
