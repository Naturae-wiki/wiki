"""Microbe numbers after a small inoculum, with and without innate killing.

Model: dN/dt = (g - k) N, N(0) = 100, growth rate g = ln 2 / 4 per hour (doubling every 4 h).
Killing rate k: none; slowing (net doubling time 24 h) until day 7, then k = 0.30 per hour when
the adaptive response joins; clearing (k = 0.20 per hour). All rates are illustrative.
Below: approximate order in which the layers of defence act.
Used by content/immunology/innate-immunity/innate-immune-system.md.

Writes a small hand-built SVG next to this script.
Run: python figures/immunology/innate-immunity/infection-race.py
"""
from math import log, log10
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 410
X0, X1, Y0, Y1 = 80, 650, 270, 30      # plot area
T, TOP = 12.0, 9.0                     # days, log10 of the largest number shown
G = log(2) / 4                         # growth rate per hour
N0, K_CLEAR, K_BOTH, SWITCH = 100, 0.20, 0.30, 7.0
K_SLOW = G - log(2) / 24


def px(d):
    return round(X0 + d / T * (X1 - X0))


def py(lg):
    return round(Y0 - lg / TOP * (Y0 - Y1))


def days(lg0, lg1, k):
    """Days for log10 N to go from lg0 to lg1 at killing rate k."""
    return (lg1 - lg0) * log(10) / (G - k) / 24


L0 = log10(N0)
t_free = days(L0, TOP, 0)
l_sw = L0 + (G - K_SLOW) * SWITCH * 24 / log(10)
t_end = SWITCH + days(l_sw, 0, K_BOTH)
t_clear = days(L0, 0, K_CLEAR)
print(f"g={G:.4f}/h k_slow={K_SLOW:.4f}/h free: 1e9 at {t_free:.2f} d; slowed: {10**l_sw:.0f} at day 7,"
      f" cleared {t_end:.2f} d; cleared by innate alone {t_clear:.2f} d")

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, extra=""):
    o.append(f'<text x="{x}" y="{y}" {extra}>{s}</text>')


o.append(f'<rect x="{px(7)}" y="{Y1}" width="{X1 - px(7)}" height="{Y0 - Y1}" fill="{BLUE}" fill-opacity="0.08"/>')
o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for lg in (0, 3, 6, 9):
    o.append(f'<path d="M{X0 - 5} {py(lg)}H{X0}" stroke="{INK}"/>')
    text(X0 - 17 if lg else X0 - 9, py(lg) + 5, "10" if lg else "1", 'text-anchor="end"')
    if lg:
        text(X0 - 16, py(lg) - 1, lg, 'font-size="11"')
for d in range(0, 13, 2):
    o.append(f'<path d="M{px(d)} {Y0}v5" stroke="{INK}"/>')
    text(px(d), Y0 + 19, d, 'text-anchor="middle"')
text((X0 + X1) // 2, Y0 + 36, "days after entry", 'text-anchor="middle"')
o.append(f'<text transform="translate(28 {(Y0 + Y1) // 2}) rotate(-90)" text-anchor="middle">number of microbes</text>')
for pts, c, dash in [
    ([(0, L0), (t_free, TOP)], RED, "7 4"),
    ([(0, L0), (SWITCH, l_sw), (t_end, 0)], BLUE, ""),
    ([(0, L0), (t_clear, 0)], GREEN, "2 4"),
]:
    p = " ".join(f"{px(a)},{py(b)}" for a, b in pts)
    o.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="2.4" stroke-dasharray="{dash or "none"}"/>')
text(px(t_free) + 10, Y1 + 16, "no defence: doubles every 4 h", f'fill="{RED}"')
text(px(4.1), py(4.55), "innate killing slows growth", f'fill="{BLUE}"')
text(px(9.0), py(3.1), "adaptive response joins", f'fill="{BLUE}"')
text(px(0.5), py(0.3), "innate killing beats growth", f'fill="{GREEN}"')

# timeline
Y = 335
text(X0, Y, "Order in which the layers act (approximate, not to scale)", 'font-weight="bold"')
for x, w, c, a, b in [(80, 150, OCHRE, "Barriers", "always in place"),
                      (250, 180, GREEN, "Innate response", "minutes to hours"),
                      (450, 200, BLUE, "Adaptive response", "days; then memory")]:
    o.append(f'<rect x="{x}" y="{Y + 14}" width="{w}" height="50" rx="7" fill="{c}" fill-opacity="0.13" stroke="{c}" stroke-width="1.6"/>')
    text(x + w // 2, Y + 35, a, 'text-anchor="middle" font-weight="bold"')
    text(x + w // 2, Y + 53, b, 'text-anchor="middle"')
for x in (232, 432):
    o.append(f'<path d="M{x} {Y + 39}h10m-5 -4l5 4l-5 4" fill="none" stroke="{INK}" stroke-width="1.5"/>')
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
