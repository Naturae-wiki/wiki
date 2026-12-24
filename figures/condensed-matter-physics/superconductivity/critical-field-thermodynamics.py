"""Critical field and thermodynamics of a type-I superconductor, in the parabolic approximation.

Left: the critical field B_c(T) = B_c(0) (1 - (T/T_c)^2) for lead, tin and aluminium, using
T_c = 7.19 K, 3.72 K, 1.20 K and B_c(0) = 80 mT, 30 mT, 10 mT. Below each curve the metal is
superconducting, above it normal. Right: for the same law, the entropy difference s_n - s_s and the
specific-heat difference c_s - c_n against t = T/T_c, both in units of K = 2 B_c(0)^2 / (mu0 T_c).
The specific heat jumps by 2K at T_c and the entropy difference vanishes at t = 0 and t = 1.
Used by content/condensed-matter-physics/superconductivity/superconductivity-phenomenology.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/condensed-matter-physics/superconductivity/critical-field-thermodynamics.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 310
Y0, Y1 = 250, 30
# element, T_c in K, B_c(0) in mT, colour, dash pattern
METALS = [("Pb", 7.19, 80, RED, ""), ("Sn", 3.72, 30, BLUE, "7 4"), ("Al", 1.20, 10, GREEN, "2 4")]
T_MAX, B_MAX = 8.0, 90.0


def lx(T):
    return round(60 + T / T_MAX * 240)


def ly(B):
    return round(Y0 - B / B_MAX * (Y0 - Y1))


def rx(t):
    return round(400 + t / 1.2 * 250)


R_MIN, R_MAX = -0.6, 2.2


def ry(v):
    return round(Y0 - (v - R_MIN) / (R_MAX - R_MIN) * (Y0 - Y1))


def ds(t):
    """(s_n - s_s) / K for the parabolic law."""
    return t * (1 - t * t)


def dc(t):
    """(c_s - c_n) / K for the parabolic law, zero above T_c."""
    return 3 * t ** 3 - t if t <= 1 else 0.0


def it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">', f'<g fill="none" stroke="{INK}">']
# left axes and ticks
out.append(f'<path d="M{lx(0)} {Y1}V{Y0}H{lx(T_MAX)}"/>')
out.append('<path d="' + "".join(f"M{lx(T)} {Y0}v4" for T in range(0, 9, 2))
           + "".join(f"M{lx(0)} {ly(B)}h-4" for B in range(0, 91, 20)) + '"/>')
for name, Tc, B0, col, dash in METALS:
    pts = " ".join(f"{lx(Tc * i / 40)},{ly(B0 * (1 - (i / 40) ** 2))}" for i in range(41))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" stroke="{col}" stroke-width="2"{st}/>')
# right axes
out.append(f'<path d="M{rx(0)} {Y1}V{Y0}H{rx(1.2)}"/>')
out.append(f'<path d="M{rx(0)} {ry(0)}H{rx(1.2)}" stroke-width="0.6" stroke-dasharray="1 3"/>')
out.append('<path d="' + "".join(f"M{rx(t / 5)} {Y0}v4" for t in range(0, 7))
           + "".join(f"M{rx(0)} {ry(v)}h-4" for v in (-0.5, 0, 0.5, 1, 1.5, 2)) + '"/>')
pts = " ".join(f"{rx(i / 50)},{ry(ds(i / 50))}" for i in range(51)) + f" {rx(1.2)},{ry(0)}"
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 4"/>')
pts = " ".join(f"{rx(i / 50)},{ry(dc(i / 50))}" for i in range(51))
out.append(f'<polyline points="{pts}" stroke="{RED}" stroke-width="2"/>')
out.append(f'<path d="M{rx(1)} {ry(dc(1))}V{ry(0)}" stroke="{RED}" stroke-dasharray="2 3"/>')
out.append(f'<path d="M{rx(1)} {ry(0)}H{rx(1.2)}" stroke="{RED}" stroke-width="2"/>')
out.append("</g>")
out.append(f'<circle cx="{rx(1)}" cy="{ry(dc(1))}" r="4" fill="{RED}"/>')
# text
out.append('<g text-anchor="middle">')
for T in range(0, 9, 2):
    out.append(f'<text x="{lx(T)}" y="{Y0 + 17}">{T}</text>')
out.append(f'<text x="{lx(4)}" y="{Y0 + 38}">temperature T (K)</text>')
out.append(f'<text transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'critical field Bc (mT)</text>')
for t in range(0, 7):
    out.append(f'<text x="{rx(t / 5)}" y="{Y0 + 17}">{t / 5:g}</text>')
out.append(f'<text x="{rx(0.6)}" y="{Y0 + 38}">reduced temperature T / Tc</text>')
out.append(f'<text transform="translate(352 {(Y0 + Y1) // 2}) rotate(-90)">'
           f'difference in units of K</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for B in range(0, 91, 20):
    out.append(f'<text x="{lx(0) - 7}" y="{ly(B) + 4}">{B}</text>')
for v in (-0.5, 0, 0.5, 1, 1.5, 2):
    out.append(f'<text x="{rx(0) - 7}" y="{ry(v) + 4}">{str(v).replace("-", "−")}</text>')
out.append("</g>")
out.append(f'<text x="{lx(4.3)}" y="{ly(70)}" fill="{INK}">normal</text>')
out.append(f'<text x="{lx(0.6)}" y="{ly(48)}">superconducting</text>')
out.append(f'<text x="{lx(0.6)}" y="{ly(41)}" font-size="11">(lead, below its curve)</text>')
for name, Tc, B0, col, dash in METALS:
    out.append(f'<text x="{lx(Tc) + 4}" y="{ly(B0) - 4 if name == "Al" else ly(0) - 6}" fill="{col}">{name}</text>')
out.append(f'<text x="{rx(0.45)}" y="{ry(0.55)}" fill="{BLUE}">{it("s")}n − {it("s")}s</text>')
out.append(f'<text x="{rx(0.62)}" y="{ry(1.6)}" fill="{RED}">{it("c")}s − {it("c")}n</text>')
out.append(f'<text x="{rx(1.03)}" y="{ry(2.05)}" fill="{RED}">jump 2{it("K")}</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
