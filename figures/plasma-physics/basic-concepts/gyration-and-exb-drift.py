"""Motion of an ion and an electron in a uniform magnetic field pointing out of the page.

Left: gyration with no electric field. Both particles have the same perpendicular kinetic
energy, so the radius scales as the square root of the mass; the ion turns clockwise and the
electron anticlockwise, as seen with B towards the viewer. Right: a uniform electric field E is
added in the plane, and both particles start at rest. Each traces a cycloid, and both drift with
the same velocity E x B / B^2. The mass ratio is set to 4 (not 1836) so that both orbits are
visible.
Used by content/plasma-physics/basic-concepts/single-particle-motion-in-fields.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/plasma-physics/basic-concepts/gyration-and-exb-drift.py
"""
import cmath
import math
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 300
MASS_RATIO = 4.0  # ion mass / electron mass, for display only


def path(q_sign, omega, z0, v_drift, w0, t_end, n=400):
    """Exact orbit in the plane, as complex numbers x + iy (lab frame, same units as the plot).

    In the frame moving with v_drift the velocity w = vx + i vy rotates as w0 exp(-i s omega t),
    with s the sign of the charge, so the position is the integral of that plus v_drift t.
    """
    pts = []
    for k in range(n + 1):
        t = t_end * k / n
        if omega * t == 0:
            pts.append(z0)
            continue
        rot = (cmath.exp(-1j * q_sign * omega * t) - 1) / (-1j * q_sign * omega)
        pts.append(z0 + v_drift * t + w0 * rot)
    return pts


def poly(pts, color, dash="", width=2):
    s = " ".join(f"{p.real:.0f},{p.imag:.0f}" for p in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{s}" fill="none" stroke="{color}" stroke-width="{width}"{da}/>'


def arrowhead(tip, direction, color, size=8):
    """Filled triangle at pixel point tip, pointing along complex direction."""
    d = direction / abs(direction)
    b = tip - size * d
    n = 1j * d * size * 0.45
    pts = [tip, b + n, b - n]
    s = " ".join(f"{p.real:.0f},{p.imag:.0f}" for p in pts)
    return f'<polygon points="{s}" fill="{color}"/>'


def b_out(cx, cy):
    """Symbol for a magnetic field pointing out of the page."""
    return (f'<circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{INK}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="2.5"/>')


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

    # ---- Left panel: gyration. Pixel y grows downwards, so a math-anticlockwise turn
    # (counterclockwise on screen) needs the conjugate; draw circles directly instead.
    cx, cy = 150, 150
    r_ion = 90
    r_el = r_ion / math.sqrt(MASS_RATIO)   # same energy: r ~ sqrt(m)
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r_ion:.0f}" fill="none" stroke="{RED}" stroke-width="2"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r_el:.0f}" fill="none" stroke="{BLUE}" '
               f'stroke-width="2" stroke-dasharray="6 4"/>')
    # Ion: clockwise on screen. At the top of the circle it moves to the right.
    out.append(arrowhead(complex(cx + 4, cy - r_ion), 1, RED))
    out.append(arrowhead(complex(cx - 4, cy + r_ion), -1, RED))
    # Electron: anticlockwise on screen. At the top it moves to the left.
    out.append(arrowhead(complex(cx - 4, cy - r_el), -1, BLUE))
    out.append(arrowhead(complex(cx + 4, cy + r_el), 1, BLUE))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="3"/>')
    out.append(f'<path d="M{cx} {cy}L{cx + 64} {cy - 64}" stroke="{RED}" stroke-width="0.8"/>')
    out.append(f'<text x="{cx + 44}" y="{cy - 30}" fill="{RED}">r_L</text>')
    out.append(b_out(36, 40))
    out.append('<text x="50" y="44">B out of the page</text>')
    out.append(f'<text x="{cx + r_ion - 4}" y="{cy + r_ion}" fill="{RED}">ion</text>')
    out.append(f'<text x="{cx - 22}" y="{cy + 22}" fill="{BLUE}">electron</text>')
    out.append(f'<text x="{cx}" y="{H - 14}" text-anchor="middle">no electric field: gyration</text>')

    # ---- Right panel: E x B drift, both start at rest. Model units: omega_ion = 1,
    # drift speed 1, so the ion cycloid has radius 1 and spacing 2 pi.
    x0, y0, scale = 340, 150, 13.0
    omega_i, omega_e = 1.0, MASS_RATIO
    t_end = 2 * math.pi * 3.5
    # Positive charge, E up the page (towards -y in pixels). In screen coordinates
    # (y down) a positive charge with B out of the page turns clockwise on screen,
    # which is the same formula with s = -1 when y is measured downwards.
    v_d = complex(1.0, 0.0)
    ion = path(-1, omega_i, 0, v_d, -v_d, t_end, 140)       # w0 = -v_d: at rest in the lab
    el = path(+1, omega_e, 0, v_d, -v_d, t_end, 300)
    to_px = lambda pts: [complex(x0 + scale * p.real, y0 + scale * p.imag) for p in pts]
    ion_px, el_px = to_px(ion), to_px(el)
    out.append(poly(ion_px, RED))
    out.append(poly(el_px, BLUE, width=1.5))
    out.append(f'<circle cx="{x0}" cy="{y0}" r="4"/>')
    out.append(f'<text x="{x0 - 8}" y="{y0 + 4}" text-anchor="end">start</text>')
    # Drift arrow
    xe = x0 + scale * t_end
    out.append(f'<path d="M{x0} {y0 + 70}H{xe - 8:.0f}" stroke="{INK}" stroke-width="1.5"/>')
    out.append(arrowhead(complex(xe, y0 + 70), 1, INK))
    out.append(f'<text x="{(x0 + xe) / 2:.0f}" y="{y0 + 88}" text-anchor="middle">'
               'drift velocity E × B / B², the same for both</text>')
    # E arrow and B symbol
    out.append(f'<path d="M{W - 30} 92V40" stroke="{INK}" stroke-width="1.5"/>')
    out.append(arrowhead(complex(W - 30, 32), -1j, INK))
    out.append(f'<text x="{W - 42}" y="50" text-anchor="end">E</text>')
    out.append(b_out(x0 + 6, 40))
    out.append(f'<text x="{x0 + 20}" y="44">B</text>')
    out.append(f'<text x="{x0 + 70}" y="{y0 - 34}" fill="{RED}">ion</text>')
    out.append(f'<text x="{x0 + 70}" y="{y0 + 30}" fill="{BLUE}">electron</text>')
    out.append(f'<text x="{(x0 + xe) / 2:.0f}" y="{H - 14}" text-anchor="middle">'
               'with E: both start at rest</text>')
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
