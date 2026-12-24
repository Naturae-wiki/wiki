"""Direct and head (Moho-refracted) waves for a one-layer crust over a faster mantle.

Model: crust of thickness h = 35 km with P speed v1 = 6.5 km/s over mantle with v2 = 8.0 km/s,
source at the surface; the crustal S speed is v1 / sqrt(3) (a Poisson solid).
Left: ray paths of the direct wave and of the head wave, which leaves at the critical angle,
runs along the Moho and returns to the surface (vertical scale exaggerated).
Right: travel time against distance for direct P, head wave and direct S, with the crossover
distance where the head wave starts to arrive first.
Used by content/geophysics/solid-earth/seismic-waves.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/geophysics/solid-earth/seismic-head-wave-travel-times.py
"""
from math import asin, cos, sqrt, tan
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
H_KM, V1, V2 = 35.0, 6.5, 8.0
VS = V1 / sqrt(3)
IC = asin(V1 / V2)                                   # critical angle
X_CRIT = 2 * H_KM * tan(IC)                          # first distance with a head wave
T0 = 2 * H_KM * cos(IC) / V1                         # intercept time of the head wave
X_CROSS = 2 * H_KM * sqrt((V2 + V1) / (V2 - V1))     # crossover distance
X_MAX, T_MAX = 300.0, 80.0
W, HGT = 680, 300


def t_direct(x):
    return x / V1


def t_head(x):
    return x / V2 + T0


# --- left panel: geometry, x 0..300 km -> 40..320 px, depth 0..60 km -> 70..250 px ---
def gx(x):
    return round(40 + x / X_MAX * 280)


def gz(z):
    return round(70 + z / 60 * 180)


# --- right panel: x 0..300 km -> 400..650 px, t 0..80 s -> 250..30 px ---
def tx(x):
    return round(400 + x / X_MAX * 250)


def ty(t):
    return round(250 - t / T_MAX * 220)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HGT}" width="{W}" '
       f'height="{HGT}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
       f'fill="{INK}">', f'<g fill="none" stroke="{INK}" stroke-linejoin="round">']

# Left: surface, Moho (dashed) and a light fill for the mantle
out.append(f'<rect x="{gx(0)}" y="{gz(H_KM)}" width="{gx(X_MAX) - gx(0)}" '
           f'height="{gz(60) - gz(H_KM)}" fill="#efe9df" stroke="none"/>')
out.append(f'<path d="M{gx(0)} {gz(0)}H{gx(X_MAX)}" stroke-width="1.5"/>')
out.append(f'<path d="M{gx(0)} {gz(H_KM)}H{gx(X_MAX)}" stroke-dasharray="6 3"/>')
# direct ray (along the surface, drawn just below it)
out.append(f'<path d="M{gx(0)} {gz(0) + 4}H{gx(260)}" stroke="{RED}" stroke-width="2"/>')
# head wave: down at ic, along Moho, up at ic to station at 260 km
xd = H_KM * tan(IC)
out.append(f'<path d="M{gx(0)} {gz(0)}L{gx(xd)} {gz(H_KM)}H{gx(260 - xd)}L{gx(260)} {gz(0)}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="8 4"/>')
# extra emerging head-wave rays
for xs in (150, 205):
    out.append(f'<path d="M{gx(xs - xd)} {gz(H_KM)}L{gx(xs)} {gz(0)}" stroke="{BLUE}" '
               f'stroke-dasharray="3 3"/>')
out.append("</g>")
# source star and station triangle
out.append(f'<circle cx="{gx(0)}" cy="{gz(0)}" r="5" fill="{OCHRE}"/>')
out.append(f'<polygon points="{gx(260)},{gz(0) - 2} {gx(260) - 6},{gz(0) - 12} '
           f'{gx(260) + 6},{gz(0) - 12}" fill="{INK}"/>')
out.append(f'<text x="{gx(0) + 8}" y="{gz(0) - 8}">source</text>')
out.append(f'<text x="{gx(260)}" y="{gz(0) - 18}" text-anchor="middle">station</text>')
out.append(f'<text x="{gx(150)}" y="{gz(H_KM / 2) + 4}" text-anchor="middle">crust, '
           f'{V1:g} km/s</text>')
out.append(f'<text x="{gx(150)}" y="{gz(50) + 4}" text-anchor="middle">mantle, '
           f'{V2:g} km/s</text>')
out.append(f'<text x="{gx(X_MAX) - 4}" y="{gz(H_KM) + 16}" text-anchor="end">Moho, '
           f'{H_KM:g} km</text>')
out.append(f'<text x="{gx(0)}" y="{gz(60) + 20}">critical angle {IC * 57.29578:.1f}°;'
           f' depth exaggerated</text>')
out.append(f'<text x="{gx(0)}" y="40" font-weight="bold">ray paths</text>')

# Right: axes, ticks, curves
out.append(f'<g fill="none" stroke="{INK}">')
out.append(f'<path d="M{tx(0)} {ty(T_MAX)}V{ty(0)}H{tx(X_MAX)}"/>')
ticks = "".join(f"M{tx(x)} {ty(0)}v4" for x in range(0, 301, 100))
ticks += "".join(f"M{tx(0)} {ty(t)}h-4" for t in range(0, 81, 20))
out.append(f'<path d="{ticks}"/>')
out.append(f'<path d="M{tx(0)} {ty(0)}L{tx(X_MAX)} {ty(t_direct(X_MAX))}" stroke="{RED}" '
           f'stroke-width="2"/>')
out.append(f'<path d="M{tx(X_CRIT)} {ty(t_head(X_CRIT))}L{tx(X_MAX)} {ty(t_head(X_MAX))}" '
           f'stroke="{BLUE}" stroke-width="2" stroke-dasharray="8 4"/>')
out.append(f'<path d="M{tx(0)} {ty(T0)}L{tx(X_CRIT)} {ty(t_head(X_CRIT))}" stroke="{BLUE}" '
           f'stroke-dasharray="2 4"/>')
xs_end = min(X_MAX, T_MAX * VS)
out.append(f'<path d="M{tx(0)} {ty(0)}L{tx(xs_end)} {ty(xs_end / VS)}" stroke="{GREEN}" '
           f'stroke-width="2" stroke-dasharray="2 3"/>')
out.append(f'<path d="M{tx(X_CROSS)} {ty(t_head(X_CROSS))}V{ty(0)}" stroke-dasharray="3 3"/>')
out.append("</g>")
out.append(f'<circle cx="{tx(X_CROSS)}" cy="{ty(t_head(X_CROSS))}" r="4" fill="{INK}"/>')
out.append('<g text-anchor="middle">')
for x in range(0, 301, 100):
    out.append(f'<text x="{tx(x)}" y="{ty(0) + 17}">{x}</text>')
out.append(f'<text x="{tx(150)}" y="{ty(0) + 36}">distance (km)</text>')
out.append(f'<text transform="translate(366 {ty(40)}) rotate(-90)">travel time (s)</text>')
out.append("</g>")
out.append('<g text-anchor="end">')
for t in range(0, 81, 20):
    out.append(f'<text x="{tx(0) - 7}" y="{ty(t) + 4}">{t}</text>')
out.append("</g>")
out.append(f'<text x="{tx(X_CROSS) - 6}" y="{ty(4)}" text-anchor="end">crossover '
           f'{X_CROSS:.0f} km</text>')
out.append(f'<text x="{tx(150) - 50}" y="{ty(t_direct(150)) - 26}" fill="{RED}">direct P</text>')
out.append(f'<text x="{tx(X_MAX)}" y="{ty(t_head(X_MAX)) + 48}" fill="{BLUE}" '
           f'text-anchor="end">head wave</text>')
out.append(f'<text x="{tx(70 * VS) - 10}" y="{ty(70)}" fill="{GREEN}" '
           f'text-anchor="end">direct S</text>')
out.append(f'<text x="{tx(0)}" y="22" font-weight="bold">first arrivals</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
