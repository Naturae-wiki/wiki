"""The s-process path from tin to xenon and the time between neutron captures.

Left: stable nuclides with proton numbers 50 to 54, marked by origin, and the s-process path. The
path captures a neutron on stable nuclides and beta decays on the unstable ones it meets.
Right: mean time between captures, 1/(n sigma v), for a cross section of 0.1 barn at a thermal
energy of 30 keV, against neutron density.
Used by content/nuclear-physics/nuclear-astrophysics/r-and-s-processes.md.

Run: python figures/nuclear-physics/nuclear-astrophysics/s-path-and-capture-times.py
"""
from math import log10, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H = 740, 330
Y0, Y1 = 272, 34
CELL, XL, YL = 25, 42, 248       # left panel: cell size, left edge, bottom edge of the tin row
N0, Z0 = 68, 50
NAMES = {50: "Sn", 51: "Sb", 52: "Te", 53: "I", 54: "Xe"}
STABLE = {50: (118, 119, 120, 122, 124), 51: (121, 123), 52: (120, 122, 123, 124, 125, 126, 128, 130),
          53: (127,), 54: (124, 126, 128, 129, 130, 131, 132, 134, 136)}
S_ONLY = {(52, 122), (52, 123), (52, 124), (54, 128), (54, 130)}
R_ONLY = {(50, 122), (50, 124), (51, 123), (52, 128), (52, 130), (54, 134), (54, 136)}
NEITHER = {(52, 120), (54, 124), (54, 126)}
PATH = [(50, 118), (50, 119), (50, 120), (50, 121), (51, 121), (51, 122), (52, 122), (52, 123), (52, 124),
        (52, 125), (52, 126), (52, 127), (53, 127), (53, 128), (54, 128), (54, 129), (54, 130), (54, 131),
        (54, 132), (54, 133)]
V = sqrt(2 * 30 * 1.602177e-16 / 1.6749e-27) * 100    # cm/s at 30 keV


def cx(z, a): return XL + (a - z - N0 + .5) * CELL
def cy(z): return YL - (z - Z0 + .5) * 41


def px(k): return 478 + (k - 4) / 24 * 242
def py(k): return Y0 - (k + 12) / 26 * (Y0 - Y1)


if __name__ == "__main__":
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
         f'<path d="M478 {Y1 - 4}V{Y0}H730" fill="none" stroke="{INK}"/>']
    for z, masses in STABLE.items():
        o.append(f'<text x="{XL - 8}" y="{cy(z) + 4:.1f}" text-anchor="end">{NAMES[z]}</text>')
        for a in masses:
            k = (z, a)
            c, f, d = ((RED, .16, "") if k in S_ONLY else (BLUE, .16, "5 2") if k in R_ONLY
                       else (INK, 0, "1 2") if k in NEITHER else (INK, .06, ""))
            o.append(f'<rect x="{cx(z, a) - 11.5:.1f}" y="{cy(z) - 18:.1f}" width="23" height="35" stroke="{c}" '
                     f'fill="{c}" fill-opacity="{f}" stroke-width="1.4"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"
                     f'<text x="{cx(z, a):.1f}" y="{cy(z) + 3:.1f}" text-anchor="middle" font-size="10">{a}</text>')
            tag = "s" if k in S_ONLY else "r" if k in R_ONLY else "" if k in NEITHER else "s r"
            if tag:
                o.append(f'<text x="{cx(z, a):.1f}" y="{cy(z) - 8:.1f}" text-anchor="middle" font-size="9" '
                         f'fill="{c}">{tag}</text>')
    pts = " ".join(f"{cx(z, a):.1f},{cy(z) + 10:.1f}" for z, a in PATH)
    x, y = cx(54, 133), cy(54) + 10
    o.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2"/>'
             f'<polygon points="{x + 7:.1f},{y:.1f} {x - 1:.1f},{y - 4:.1f} {x - 1:.1f},{y + 4:.1f}" fill="{RED}"/>')
    for z, a in ((50, 122), (50, 124), (51, 123), (52, 128), (52, 130)):
        x, y = cx(z, a) + 12, cy(z) + 18
        o.append(f'<path d="M{x + 14:.1f} {y + 18:.1f}L{x + 3:.1f} {y + 4:.1f}" stroke="{BLUE}" stroke-width="1.6" '
                 f'stroke-dasharray="4 2"/><polygon points="{x:.1f},{y:.1f} {x + 7.5:.1f},{y + 3.5:.1f} '
                 f'{x + 1.5:.1f},{y + 7.5:.1f}" fill="{BLUE}"/>')
    o.append(f'<text x="8" y="16">stable nuclides, tin to xenon</text>'
             f'<path d="M42 {Y0 + 9}h24" stroke="{RED}" stroke-width="2"/>'
             f'<text x="72" y="{Y0 + 13}" fill="{RED}">s-process path</text>'
             f'<path d="M190 {Y0 + 9}h24" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="4 2"/>'
             f'<text x="220" y="{Y0 + 13}" fill="{BLUE}">beta decays after the r process</text>'
             f'<text x="230" y="{Y0 + 42}" text-anchor="middle">number of neutrons, increasing by one per column →</text>')
    # --- capture time ---
    t = "".join(f"M{px(k):.1f} {Y0}v5" for k in range(4, 29, 4)) + "".join(f"M478 {py(k):.1f}h-5" for k in range(-12, 15, 4))
    o.append(f'<path d="{t}" stroke="{INK}"/>')
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    o += [f'<text x="{px(k):.1f}" y="{Y0 + 18}" text-anchor="middle">10{str(k).translate(sup)}</text>' for k in range(4, 29, 4)]
    o += [f'<text x="470" y="{py(k) + 4:.1f}" text-anchor="end">{"1" if k == 0 else "10" + str(k).translate(sup)}</text>'
          for k in range(-12, 15, 4)]
    def tau(k): return -k - log10(1e-25 * V)
    for a, b, c, n, yy in ((6, 10, RED, "s", 0), (24, 28, BLUE, "r", 0)):
        o.append(f'<rect x="{px(a):.1f}" y="{Y1}" width="{px(b) - px(a):.1f}" height="{Y0 - Y1}" fill="{c}" fill-opacity=".1"/>'
                 f'<text x="{(px(a) + px(b)) / 2:.1f}" y="{Y0 - 10}" text-anchor="middle" fill="{c}">{n}</text>')
    for k, s in ((log10(3.156e7), "1 year"), (-1, "0.1 s")):
        o.append(f'<path d="M478 {py(k):.1f}H728" stroke="{INK}" stroke-dasharray="2 3"/>'
                 f'<text x="{px(17.4):.0f}" y="{py(k) - 5:.1f}">{s}</text>')
    o.append(f'<path d="M{px(4):.1f} {py(tau(4)):.1f}L{px(28):.1f} {py(tau(28)):.1f}" stroke="{INK}" stroke-width="2"/>'
             f'<text x="603" y="{Y0 + 42}" text-anchor="middle">free neutrons per cm³</text>'
             '<text x="424" y="16">time between captures, s (0.1 barn, 30 keV)</text></svg>')
    Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
