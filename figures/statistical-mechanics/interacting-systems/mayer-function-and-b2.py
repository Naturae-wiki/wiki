"""Mayer function and second virial coefficient of argon in the Lennard-Jones model.

Left: f(r) = exp(-u/kT) - 1 for u = 4 eps [(s/r)^12 - (s/r)^6] at 120 K and 300 K.
Right: B2(T) = -2 pi N_A * integral of f(r) r^2 dr, in cm^3/mol, computed by quadrature.
Model parameters: eps/k = 119.8 K, s = 0.3405 nm.
Used by content/statistical-mechanics/interacting-systems/virial-expansion.md.

Writes a small hand-built SVG next to this script.
Run: python figures/statistical-mechanics/interacting-systems/mayer-function-and-b2.py
"""
from math import exp, inf, pi
from pathlib import Path

from scipy.constants import N_A
from scipy.integrate import quad
from scipy.optimize import brentq

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
EPS, SIGMA = 119.8, 0.3405      # kelvin, nanometres
W, H, Y0, Y1 = 680, 310, 262, 26
L, R, PW = 50, 402, 260         # left edges of the plots and their width


def mayer(r, t):
    """f at distance r (in units of s) and temperature t (in kelvin)."""
    return exp(-4 * (r ** -12 - r ** -6) * EPS / t) - 1 if r > 0.4 else -1.0


def b2(t):
    """Second virial coefficient in cm^3/mol."""
    total = sum(quad(lambda r: mayer(r, t) * r * r, a, b, limit=300)[0]
                for a, b in ((0, 1), (1, 3), (3, inf)))
    return -2 * pi * N_A * (SIGMA * 1e-7) ** 3 * total


def xl(r):
    return L + (r - 0.2) / 0.8 * PW          # r in nm


def yl(f):
    return Y0 - (f + 1.2) / 3.2 * (Y0 - Y1)


def xr(t):
    return R + t / 1000 * PW


def yr(b):
    return Y0 - (b + 200) / 250 * (Y0 - Y1)


def poly(pts, color, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2"{d}/>'


def text(x, y, s, color=INK, anchor="start"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


boyle = brentq(b2, 300, 500)
print(f"B2(300 K) = {b2(300):.2f} cm3/mol, Boyle temperature = {boyle:.1f} K")

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
path = f"M{L} {Y1}V{Y0}h{PW}M{R} {Y1}V{Y0}h{PW}"
path += "".join(f"M{xl(r / 10):.1f} {Y0}v5" for r in range(2, 11, 2))
path += "".join(f"M{L} {yl(f):.1f}h-5" for f in (-1, 0, 1, 2))
path += "".join(f"M{xr(t):.1f} {Y0}v5" for t in range(0, 1001, 200))
path += "".join(f"M{R} {yr(b):.1f}h-5" for b in range(-200, 51, 50))
out.append(f'<path d="{path}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{L} {yl(0):.1f}h{PW}M{R} {yr(0):.1f}h{PW}" stroke="{INK}" stroke-width=".7"/>')

rs = [0.2 + 0.005 * i for i in range(161)]
warm = [(xl(r), yl(mayer(r / SIGMA, 300))) for r in rs]
shade = " ".join(f"{a:.1f},{b:.1f}" for a, b in [(L, yl(0))] + warm + [(xl(1), yl(0))])
out.append(f'<polygon points="{shade}" fill="{RED}" opacity=".15"/>')
out.append(poly([(xl(r), yl(mayer(r / SIGMA, 120))) for r in rs], BLUE, "7 4"))
out.append(poly(warm, RED))
out.append(text(xl(.45), yl(1.45), "120 K", BLUE))
out.append(text(xl(.355), yl(.12), "300 K", RED))
out.append(text(xl(.345), yl(-.55), "repulsive core: f = −1"))
out.append(text(xl(.56), yl(.75), "attractive tail: f &gt; 0"))

out.append(poly([(xr(t), yr(b2(t))) for t in list(range(93, 200, 8)) + list(range(200, 1001, 25))], BLUE))
out.append(f'<circle cx="{xr(boyle):.1f}" cy="{yr(0):.1f}" r="4.5" fill="{INK}"/>')
out.append(f'<rect x="{xr(300) - 4:.1f}" y="{yr(b2(300)) - 4:.1f}" width="8" height="8" fill="{RED}"/>')
out.append(text(xr(boyle) + 6, yr(0) + 18, f"Boyle temperature, {boyle:.0f} K"))
out.append(text(xr(300) + 11, yr(b2(300)) + 24, f"300 K: −{-b2(300):.1f}", RED))
out.append(text(xr(260), yr(-110), "attraction dominates"))
out.append(text(xr(480), yr(32), "repulsion dominates"))

for r in range(2, 11, 2):
    out.append(text(xl(r / 10), Y0 + 18, f"{r / 10:g}", anchor="middle"))
for f in (-1, 0, 1, 2):
    out.append(text(L - 8, yl(f) + 4, str(f).replace("-", "−"), anchor="end"))
for t in range(0, 1001, 200):
    out.append(text(xr(t), Y0 + 18, str(t), anchor="middle"))
for b in range(-200, 51, 50):
    out.append(text(R - 8, yr(b) + 4, str(b).replace("-", "−"), anchor="end"))
out.append(text(L + PW / 2, Y0 + 38, "separation r (nm)", anchor="middle"))
out.append(text(R + PW / 2, Y0 + 38, "temperature (K)", anchor="middle"))
mid = (Y0 + Y1) / 2
out.append(f'<text transform="translate(16 {mid}) rotate(-90)" text-anchor="middle">Mayer function f(r)</text>')
out.append(f'<text transform="translate(354 {mid}) rotate(-90)" text-anchor="middle">second virial coefficient (cm³/mol)</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
