"""Stability diagram of two-mirror resonators, and longitudinal modes under a gain curve.

Left: the plane of g1 = 1 - L/R1 and g2 = 1 - L/R2, with the stable region 0 < g1 g2 < 1 shaded, the
symmetric cavities marked, and the path followed by a cavity with radii 0.5 m and 1 m as its length L
grows. Right: the resonances of a cavity 30 cm long, c/2L apart, under a Gaussian gain curve 1.5 GHz
wide whose peak is twice the threshold.
Used by content/optics/lasers/optical-resonators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/lasers/resonator-stability-and-modes.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 660, 330
G = 2.0                                  # left plot: g from -G to G
CX, CY, S = 168, 154, 66                 # left plot: centre and pixels per unit
FSR = 299792458 / (2 * 0.30) / 1e9       # GHz
WIDTH = 1.5                              # GHz, full width at half maximum of the gain
FMAX = 1.45                              # right plot: offsets up to FMAX, GHz


def gx(g):
    return CX + S * g


def gy(g):
    return CY - S * g


def fx(f):
    return 500 + f / FMAX * 136


def fy(gain):
    """Gain in units of the threshold -> pixel row."""
    return 286 - gain * 108


def gain(f):
    return 2 * 2 ** (-(2 * f / WIDTH) ** 2)


def it(s, sub=""):
    low = f'<tspan font-size="10" dy="3">{sub}</tspan><tspan dy="-3"> </tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']

# --- Left: stable region, bounded by the axes and by g1 g2 = 1 ---
hyper = [G * (1 / G ** 2) ** (i / 24) for i in range(25)]   # g1 from G down to 1/G
for s in (1, -1):
    pts = [(0, 0), (s * G, 0)] + [(s * g, s / g) for g in hyper] + [(0, s * G)]
    out.append('<polygon points="' + " ".join(f"{gx(a):.1f},{gy(b):.1f}" for a, b in pts)
               + f'" fill="{BLUE}" fill-opacity="0.2"/>')
    curve = " ".join(f"{gx(s * g):.1f},{gy(s / g):.1f}" for g in hyper)
    out.append(f'<polyline points="{curve}" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<path d="M{gx(-G)} {CY}H{gx(G)}M{CX} {gy(-G)}V{gy(G)}'
           + "".join(f"M{gx(t)} {CY - 3}v6M{CX - 3} {gy(t)}h6" for t in (-2, -1, 1, 2))
           + f'" fill="none" stroke="{INK}"/>')
# Path of the cavity with R1 = 0.5 m, R2 = 1 m: g1 = 1 - 2L, g2 = 1 - L, for L from 0 to 1.5 m.
out.append(f'<path d="M{gx(1)} {gy(1)}L{gx(-2)} {gy(-0.5)}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 4"/>')
for length in (0.5, 1.0, 1.5):
    a, b = gx(1 - 2 * length), gy(1 - length)
    out.append(f'<rect x="{a - 4}" y="{b - 4}" width="8" height="8" fill="{RED}"/>')
for g in (1, 0, -1):
    out.append(f'<circle cx="{gx(g)}" cy="{gy(g)}" r="5" fill="{INK}"/>')
out.append(f'<text x="{gx(1) + 9}" y="{gy(1) - 5}">plane</text>'
           f'<text x="{gx(0) + 9}" y="{gy(0) + 19}">confocal</text>'
           f'<text x="{gx(-1) - 4}" y="{gy(-1) + 22}" text-anchor="end">concentric</text>'
           f'<text x="{gx(G) + 5}" y="{CY + 5}">{it("g", "1")}</text>'
           f'<text x="{CX}" y="{gy(G) - 6}" text-anchor="middle">{it("g", "2")}</text>'
           f'<text x="{gx(-1.95)}" y="{gy(1.45)}">unstable</text>'
           f'<text x="{gx(0.75)}" y="{gy(-1.25)}">unstable</text>'
           f'<g fill="{RED}"><text x="{gx(0) - 7}" y="{gy(0.5) - 8}" text-anchor="end">0.5 m</text>'
           f'<text x="{gx(-1) - 4}" y="{gy(0) - 9}" text-anchor="end">1.0 m</text>'
           f'<text x="{gx(-2) + 1}" y="{gy(-0.5) + 31}">1.5 m</text></g>')
out.append(f'<text x="{CX}" y="{H - 8}" text-anchor="middle">shaded: stable cavities</text>')

# --- Right: modes under the gain curve ---
curve = " ".join(f"{fx(i / 40 * FMAX):.1f},{fy(gain(i / 40 * FMAX)):.1f}" for i in range(-40, 41))
out.append(f'<polyline points="{curve}" fill="none" stroke="{GREEN}" stroke-width="2"/>')
out.append(f'<path d="M{fx(-FMAX)} {fy(1)}H{fx(FMAX)}" stroke="{RED}" stroke-width="2" '
           f'stroke-dasharray="6 4"/>')
out.append(f'<path d="M{fx(-FMAX)} {fy(0)}H{fx(FMAX)}" stroke="{INK}"/>')
for q in range(-2, 3):
    x, on = fx(q * FSR), gain(q * FSR) > 1
    out.append(f'<path d="M{x:.1f} {fy(0)}V{fy(gain(q * FSR)):.1f}" stroke="{BLUE if on else INK}" '
               f'stroke-width="{4 if on else 1.3}"/>')
    label = "0" if q == 0 else f"{q * FSR:+.1f}".replace("-", "−")
    out.append(f'<text x="{x:.1f}" y="{fy(0) + 17}" text-anchor="middle">{label}</text>')
out.append(f'<text x="{fx(-FMAX)}" y="{fy(1) - 7}" fill="{RED}">losses</text>'
           f'<text x="{fx(0.5)}" y="{fy(1.72):.1f}" fill="{GREEN}">gain</text>'
           f'<text x="500" y="{H - 8}" text-anchor="middle">frequency offset (GHz)</text>'
           f'<text x="500" y="20" text-anchor="middle">thick: modes above threshold</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
