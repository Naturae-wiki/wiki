"""Effective radiative coefficient h_rad = e sigma (T + T_env)(T^2 + T_env^2) of a hot surface
(e = 0.9, surroundings at 293 K) compared with two convective coefficients.
Used by content/thermodynamics/temperature-and-heat/heat-transfer.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/radiation-versus-convection.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 320
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def rect(x, y, w, h, fill, color="none", opacity=1):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'fill-opacity="{opacity}" stroke="{color}"/>')


SIGMA, E, T_ENV = 5.670e-8, 0.9, 293.0
X0, X1, Y0, Y1 = 62, 500, 262, 24
T_MIN, T_MAX, H_MAX = 300, 1100, 100


def h_rad(T):
    return E * SIGMA * (T + T_ENV) * (T * T + T_ENV * T_ENV)


def crossing(h):
    """Surface temperature at which h_rad equals h, by bisection."""
    lo, hi = T_ENV, 3000
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if h_rad(mid) < h else (lo, mid)
    return lo


def px(T):
    return X0 + (T - T_MIN) / (T_MAX - T_MIN) * (X1 - X0)


def py(h):
    return Y0 - h / H_MAX * (Y0 - Y1)


path(f"M{X0} {Y1}V{Y0}H{X1}", INK, 1.2)
for T in range(300, 1101, 100):
    path(f"M{px(T):.1f} {Y0}v4", INK, 1.2)
    text(px(T), Y0 + 18, str(T), "middle")
for h in range(0, 101, 20):
    path(f"M{X0} {py(h):.1f}h-4", INK, 1.2)
    text(X0 - 8, py(h) + 4, str(h), "end")
text((X0 + X1) / 2, Y0 + 42, "surface temperature (K)", "middle")
text(0, 0, "coefficient (W/(m² K))", "middle", INK, ' transform="translate(18 143) rotate(-90)"')
pts = [(T, h_rad(T)) for T in range(300, 1101, 25)]
path("M" + "L".join(f"{px(T):.1f} {py(h):.1f}" for T, h in pts), OCHRE, 2.6)
for h, dash in ((10, "7 4"), (50, "2 4")):
    path(f"M{X0} {py(h)}H{X1}", BLUE, 2, dash)
    T = crossing(h)
    path(f"M{px(T):.1f} {py(h):.1f}V{Y0}", INK, 0.9, "1 3")
    out.append(f'<circle cx="{px(T):.1f}" cy="{py(h):.1f}" r="4.5" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
    text(px(T) - 6, py(h) - 9, f"{T:.0f} K", "end")
text(X1 + 8, py(10) + 4, "gentle air, 10", "start", BLUE)
text(X1 + 8, py(50) + 4, "forced air, 50", "start", BLUE)
text(X1 + 8, py(h_rad(1100)) + 4, "radiation", "start", OCHRE)

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
