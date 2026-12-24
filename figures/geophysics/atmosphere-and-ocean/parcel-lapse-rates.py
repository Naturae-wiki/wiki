"""Temperature of a rising air parcel compared with its surroundings.

The parcel starts at the ground (1000 hPa) at 25 C with dew point 15 C. It cools at the dry
adiabatic rate g / c_p (9.8 K/km) until its water vapour saturates at the lifting condensation
level (about 1.26 km), then at the saturated adiabatic rate, which is computed step by step
from the latent heat of vaporization and the saturation vapour pressure (Bolton's formula).
The environment cools at the standard-atmosphere rate of 6.5 K/km. The dry adiabat is
continued above the condensation level for comparison.
Used by content/geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/atmosphere-and-ocean/parcel-lapse-rates.py
"""
import math
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
G, CP, RD, RV, LV = 9.81, 1004.0, 287.0, 461.5, 2.501e6
EPS = RD / RV
T0, TD0, P0 = 298.15, 15.0, 1000.0
W, H = 640, 400
X0, X1, Y0, Y1 = 70, 610, 340, 30
T_LO, T_HI, Z_HI = -50.0, 30.0, 10.0


def es(tc):
    """Saturation vapour pressure over water in hPa (Bolton 1980)."""
    return 6.112 * math.exp(17.67 * tc / (tc + 243.5))


def moist_rate(t, p):
    e = es(t - 273.15)
    r = EPS * e / (p - e)
    return G * (1 + LV * r / (RD * t)) / (CP + LV * LV * r / (RV * t * t))


def parcel():
    r0 = EPS * es(TD0) / (P0 - es(TD0))
    z, t, p, dz = 0.0, T0, P0, 10.0
    sat, z_lcl, pts = False, None, []
    while z <= Z_HI * 1000 + 1:
        e = es(t - 273.15)
        if not sat and EPS * e / (p - e) <= r0:
            sat, z_lcl = True, z
        pts.append((z / 1000, t - 273.15))
        t -= (moist_rate(t, p) if sat else G / CP) * dz
        p *= math.exp(-G * dz / (RD * t))
        z += dz
    return pts, z_lcl / 1000


gx = lambda tc: X0 + (X1 - X0) * (tc - T_LO) / (T_HI - T_LO)
gy = lambda zk: Y0 - (Y0 - Y1) * zk / Z_HI


def text(x, y, s, colour=INK, size=12, anchor="middle", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" font-size="{size}" '
            f'text-anchor="{anchor}"{extra}>{s}</text>')


def seg(x0, y0, x1, y1, colour=INK, width=1.2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{colour}" '
            f'stroke-width="{width}"{d}/>')


def poly(pts, colour, width, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s = " ".join(f"{gx(t):.0f},{gy(z):.0f}" for z, t in pts)
    return f'<polyline points="{s}" fill="none" stroke="{colour}" stroke-width="{width}"{d}/>'


pts, z_lcl = parcel()
moist = [q for q in pts if q[0] >= z_lcl][::20]
dry_low = [(0.0, 25.0), (z_lcl, 25.0 - G / CP * z_lcl * 1000)]
dry_high = [(z_lcl, dry_low[1][1]), (7.5, 25.0 - G / CP * 7500)]
env = [(0.0, 25.0), (Z_HI, 25.0 - 6.5 * Z_HI)]

parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif">']
parts += [seg(X0, Y0, X1 + 6, Y0), seg(X0, Y0, X0, Y1 - 6)]
for t in range(-50, 31, 10):
    parts += [seg(gx(t), Y0, gx(t), Y0 + 4), text(gx(t), Y0 + 17, f"{t}".replace("-", "\u2212"), INK, 11)]
for z in range(0, 11, 2):
    parts += [seg(X0 - 4, gy(z), X0, gy(z)), text(X0 - 8, gy(z) + 4, f"{z}", INK, 11, "end")]
parts += [text((X0 + X1) / 2, Y0 + 38, "temperature (\u00b0C)", INK, 12),
          text(X0 - 40, (Y0 + Y1) / 2, "height (km)", INK, 12, "middle",
               f' transform="rotate(-90 {X0 - 40} {(Y0 + Y1) / 2})"')]
parts.append(seg(X0, gy(z_lcl), X1, gy(z_lcl), INK, 1, "2 3"))
parts.append(text(X0 + 8, gy(z_lcl) - 6, f"condensation level, {z_lcl:.2f} km", INK, 11, "start"))
parts.append(poly(env, INK, 1.8, "8 4"))
parts.append(poly(dry_high, RED, 1.4, "3 3"))
parts.append(poly(dry_low, RED, 2.4))
parts.append(poly(moist, BLUE, 2.4))
parts += [text(gx(-38), gy(4.8), "dry adiabat, 9.8 K/km", RED, 12, "middle"),
          text(gx(-30), gy(9.0), "saturated adiabat", BLUE, 12, "start"),
          text(gx(-3), gy(6.3), "environment, 6.5 K/km", INK, 12, "start")]
lx, ly = gx(6), gy(4.4)
parts += [seg(lx, ly, lx + 26, ly, RED, 2.4), text(lx + 32, ly + 4, "parcel, unsaturated", RED, 12, "start"),
          seg(lx, ly + 20, lx + 26, ly + 20, BLUE, 2.4), text(lx + 32, ly + 24, "parcel, saturated", BLUE, 12, "start"),
          seg(lx, ly + 40, lx + 26, ly + 40, INK, 1.8, "8 4"), text(lx + 32, ly + 44, "surrounding air", INK, 12, "start")]
parts.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(parts) + "\n")
