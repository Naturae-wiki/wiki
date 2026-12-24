"""Two velocity distributions that a fluid description cannot tell apart.

A Maxwellian f(v) with zero mean and unit spread, and a symmetric pair of beams at
v = +-sqrt(3)/2 each with spread 1/2. Both have the same density (area), mean velocity and
pressure (second moment about the mean), so the density, flow and pressure of fluid theory are
identical; they differ in the fourth moment, which the script prints in the figure. Velocities
are in units of the thermal speed sqrt(k_B T / m).
Used by content/plasma-physics/magnetohydrodynamics/fluid-description-of-plasmas.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/magnetohydrodynamics/same-moments-different-distributions.py
"""
import math
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 640, 300
X0, X1, Y0, Y1 = 60, 400, 250, 30     # plot frame in pixels
VMAX, FMAX = 4.0, 0.5                 # v from -VMAX to VMAX, f up to FMAX
A_BEAM, W_BEAM = math.sqrt(0.75), 0.5  # beam centre and spread: A^2 + W^2 = 1


def gauss(v, centre, width):
    return math.exp(-(v - centre) ** 2 / (2 * width ** 2)) / (math.sqrt(2 * math.pi) * width)


def maxwellian(v):
    return gauss(v, 0.0, 1.0)


def beams(v):
    return 0.5 * (gauss(v, A_BEAM, W_BEAM) + gauss(v, -A_BEAM, W_BEAM))


def moments(f, n=8000, vmax=8.0):
    """Density, mean, second and fourth central moments by the midpoint rule."""
    dv = 2 * vmax / n
    vs = [-vmax + (k + 0.5) * dv for k in range(n)]
    dens = sum(f(v) for v in vs) * dv
    mean = sum(v * f(v) for v in vs) * dv / dens
    m2 = sum((v - mean) ** 2 * f(v) for v in vs) * dv
    m4 = sum((v - mean) ** 4 * f(v) for v in vs) * dv
    return dens, mean, m2, m4


def px(v):
    return X0 + (v + VMAX) / (2 * VMAX) * (X1 - X0)


def py(f):
    return Y0 - f / FMAX * (Y0 - Y1)


def curve(f, color, dash=""):
    pts = " ".join(f"{px(v):.0f},{py(f(v)):.0f}" for v in (-VMAX + k * 0.1 for k in range(81)))
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"{da}/>'


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
           f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>']
    for v in range(-4, 5):
        out.append(f'<path d="M{px(v):.0f} {Y0}v4" stroke="{INK}"/>'
                   f'<text x="{px(v):.0f}" y="{Y0 + 17}" text-anchor="middle">'
                   f'{str(v).replace("-", "−")}</text>')
    for k in range(6):
        f = k / 10
        out.append(f'<path d="M{X0} {py(f):.0f}h-4" stroke="{INK}"/>'
                   f'<text x="{X0 - 7}" y="{py(f) + 4:.0f}" text-anchor="end">{f:.1f}</text>')
    out.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 40}" text-anchor="middle">'
               'velocity v / thermal speed</text>')
    out.append(f'<text transform="translate(18 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">'
               'f(v) / n</text>')
    out.append(curve(maxwellian, BLUE, "7 4"))
    out.append(curve(beams, RED))

    # Legend and table of moments, computed here.
    lx = 425
    out.append(f'<path d="M{lx} 48h30" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>'
               f'<text x="{lx + 38}" y="52">Maxwellian</text>')
    out.append(f'<path d="M{lx} 70h30" stroke="{RED}" stroke-width="2"/>'
               f'<text x="{lx + 38}" y="74">two beams</text>')
    rows = [("density / n", 0, "{:.3f}"), ("mean velocity u", 1, "{:+.3f}"),
            ("pressure p / (m n)", 2, "{:.3f}"), ("4th moment / n", 3, "{:.3f}")]
    mm, mb = moments(maxwellian), moments(beams)
    y = 120
    out.append(f'<text x="{lx}" y="{y - 20}" font-weight="bold">moment</text>'
               f'<text x="{lx + 150}" y="{y - 20}" text-anchor="end" fill="{BLUE}">Maxw.</text>'
               f'<text x="{lx + 205}" y="{y - 20}" text-anchor="end" fill="{RED}">beams</text>')
    for label, i, fmt in rows:
        a, b = fmt.format(mm[i]).replace("+0.000", "0.000"), fmt.format(mb[i]).replace("+0.000", "0.000")
        a, b = a.replace("-0.000", "0.000"), b.replace("-0.000", "0.000")
        out.append(f'<text x="{lx}" y="{y}">{label}</text>'
                   f'<text x="{lx + 150}" y="{y}" text-anchor="end">{a}</text>'
                   f'<text x="{lx + 205}" y="{y}" text-anchor="end">{b}</text>')
        y += 22
    out.append(f'<path d="M{lx} {y - 37}H{lx + 210}" stroke="{INK}" stroke-width="0.6"/>')
    out.append(f'<text x="{lx}" y="{y + 14}">fluid theory keeps only</text>'
               f'<text x="{lx}" y="{y + 30}">the first three rows</text>')
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
