"""Friedmann equations: how densities dilute, and the scale factors that result.

(a) Density of radiation, matter and vacuum energy in units of today's critical density, against
the scale factor, both logarithmic; the present-day fractions are 8.5e-5, 0.31 and 0.69.
(b) Scale factor against time from today for a flat matter-only universe, an empty one and the
flat universe of (a), all with H0 = 70 km/s/Mpc, so that all have the same slope today.
Used by content/cosmology/homogeneous-universe/friedmann-equations.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/cosmology/homogeneous-universe/densities-and-expansion-histories.py
"""
from math import asinh, log10, sinh, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 340
Y0, Y1 = 278, 44
OR, OM = 8.5e-5, 0.31
OL = 1 - OR - OM
TH = 13.968                 # 1/H0 in billions of years for H0 = 70 km/s/Mpc
SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


def power(n):
    return ("1", "10")[n] if n in (0, 1) else "10" + str(n).translate(SUP)


def line(pts, color, dash="", width=2.4):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       text(8, 20, "(a) Densities in a flat universe", "start"),
       text(352, 20, "(b) Scale factor, same slope today", "start")]

# --- (a) ---
L, R, XA, XB, VA, VB = 62, 316, -5, 1, -6, 16
def px(x): return L + (x - XA) / (XB - XA) * (R - L)
def py(v): return Y0 - (v - VA) / (VB - VA) * (Y0 - Y1)


out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for x in range(-5, 2):
    out.append(f'<path d="M{px(x):.1f} {Y0}v4" stroke="{INK}"/>' + (text(px(x), Y0 + 20, power(x)) if x % 2 or x == 0 else ""))
for v in (-5, 0, 5, 10, 15):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, power(v), "end"))
xeq, xl = log10(OR / OM), log10(OM / OL) / 3
for x in (xeq, xl):
    out.append(f'<path d="M{px(x):.1f} {Y0}V{Y1 + 8}" stroke="{INK}" stroke-width="0.9" stroke-dasharray="1 4"/>')
for om, p, color, dash in ((OR, 4, RED, "2 4"), (OM, 3, BLUE, ""), (OL, 0, GREEN, "8 4")):
    xe = min(XB, (log10(om) - VA) / p if p else XB)
    out.append(line([(px(x), py(log10(om) - p * x)) for x in (XA, xe)], color, dash))
out.append(text(px(-3.35), py(11.2), "radiation", "start", RED))
out.append(text(px(-2.55), py(8), "matter", "start", BLUE))
out.append(text(px(-3.2), py(-1.9), "vacuum energy", "middle", GREEN))
out.append(text((L + R) / 2, Y0 + 44, "scale factor a (1 today)"))
out.append(text(0, 0, "density / critical density today", extra=f' transform="translate(16 {(Y0 + Y1) // 2}) rotate(-90)"'))

# --- (b) ---
L, R, XA, XB, VB = 392, 630, -15, 15, 2.8
def py(v): return Y0 - v / VB * (Y0 - Y1)


S = sqrt(1 - OM)             # radiation is negligible on this scale
age = 2 / (3 * S) * asinh(sqrt((1 - OM) / OM))
MODELS = ((lambda u: (1.5 * u) ** (2 / 3), 2 / 3, RED, "2 4"),
          (lambda u: u, 1.0, INK, "8 4"),
          (lambda u: (OM / (1 - OM)) ** (1 / 3) * sinh(1.5 * S * u) ** (2 / 3), age, BLUE, ""))
out.append(f'<path d="M{L} {Y1}V{Y0}H{R}" fill="none" stroke="{INK}"/>')
for t in (-15, -10, -5, 0, 5, 10, 15):
    out.append(f'<path d="M{px(t):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(t), Y0 + 20, str(t).replace("-", "−")))
for v in (0, 1, 2):
    out.append(f'<path d="M{L} {py(v):.1f}h-4" stroke="{INK}"/>' + text(L - 7, py(v) + 4, v, "end"))
out.append(f'<path d="M{px(0):.1f} {Y0}V{py(1):.1f}H{L}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-dasharray="1 4"/>')
for f, t0, color, dash in MODELS:
    end = XB / TH + t0
    us = [end * (i / 60) ** 2 for i in range(61)]
    out.append(line([(px((u - t0) * TH), py(f(u))) for u in us if f(u) <= VB], color, dash))
    print("age", round(t0 * TH, 2))
out.append(f'<circle cx="{px(0):.1f}" cy="{py(1):.1f}" r="4.5"/>')
out.append(text(px(8.2), py(2.32), "matter and vacuum", "end", BLUE))
out.append(text(px(15) + 4, py(2.07) + 4, "empty", "start"))
out.append(text(px(6.5), py(1.12), "matter only", "start", RED))
out.append(text((L + R) / 2, Y0 + 44, "time from today / billion years"))
out.append(text(0, 0, "scale factor a", extra=f' transform="translate({L - 30} {(Y0 + Y1) // 2}) rotate(-90)"'))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
