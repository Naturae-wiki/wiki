"""Angular spectrum: allowed plane waves, and a slit field propagated with the exact transfer function.

Left: a component of transverse spatial frequency fx propagates if fx < 1/lambda (its wave vector then
ends on the circle) and is evanescent otherwise. Right: intensity behind a slit of half-width
b = 0.5 mm in light of 600 nm at three distances, computed by multiplying the spectrum of the slit by
the transfer function exp(2 pi i z sqrt(1/lambda^2 - fx^2)); the far-field formula is dashed.
Used by content/optics/fourier-optics/scalar-diffraction-theory.md.
"""
from math import atan2, cos, pi, sin, sqrt
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def line(pts, color=INK, w=1.6, dash="", fill="none", extra=""):
    """Polyline through pts, in pixels."""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}{extra}/>')


def text(x, y, s, anchor="middle", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def head(a, b, color=INK, t=1.0, size=8):
    """Arrowhead on the segment a-b with its tip at the fraction t of the way."""
    x, y = a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    g = atan2(b[1] - a[1], b[0] - a[0])
    q = [(x, y)] + [(x - size * cos(g + e), y - size * sin(g + e)) for e in (0.42, -0.42)]
    out.append('<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in q) + f'" fill="{color}"/>')


def save(width, height):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
           f'height="{height}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" '
           f'stroke-linejoin="round">\n' + "\n".join(out) + "\n</svg>\n")
    Path(__file__).with_suffix(".svg").write_text(svg, encoding="utf-8")


import numpy as np

W, H = 660, 420


def propagate(u, dx, lam, z):
    """Field at distance z from the sampled field u, by the angular spectrum method."""
    f = np.fft.fftfreq(u.size, dx)
    return np.fft.ifft(np.fft.fft(u) * np.exp(2j * pi * z * np.sqrt(1 / lam**2 - f**2 + 0j)))


if __name__ == "__main__":
    # --- Left: wave vectors divided by 2 pi. fx upwards, fz to the right. ---
    X0, Y0, R = 60, 210, 145
    a = [pi / 2 * (i / 20 - 1) for i in range(41)]
    out.append(f'<rect x="{X0 - 20}" y="{Y0 - R - 38}" width="246" height="38" fill="{RED}" fill-opacity=".14"/>')
    out.append(f'<rect x="{X0 - 20}" y="{Y0 + R}" width="246" height="38" fill="{RED}" fill-opacity=".14"/>')
    line([(X0 + R * cos(t), Y0 + R * sin(t)) for t in a], INK, 1.6)
    line([(X0, Y0 + R + 38), (X0, 22)])
    head((X0, 60), (X0, 22))
    line([(X0, Y0), (X0 + 226, Y0)])
    head((X0, Y0), (X0 + 226, Y0))
    text(X0 + 8, 24, "transverse frequency", "start")
    text(X0 + 226, Y0 + 20, "axis", "end")
    text(X0 + 40, Y0 - R - 14, "above 1/λ: evanescent", "start", RED)
    text(X0 + 40, Y0 + R + 24, "below −1/λ: evanescent", "start", RED)
    text(X0 - 8, Y0 - R + 5, "1/λ", "end")
    text(X0 - 8, Y0 + 5, "0", "end")
    for s, c, d in ((0.35, BLUE, ""), (0.8, BLUE, "")):
        q = (X0 + R * sqrt(1 - s * s), Y0 - R * s)
        line([(X0, Y0), q], c, 2.2, d)
        head((X0, Y0), q, c, 1, 10)
        line([(X0, q[1]), q], c, 1, "3 3")
    text(X0 + 36, Y0 + 62, "allowed", "start", BLUE)
    text(X0 + 36, Y0 + 79, "directions", "start", BLUE)

    # --- Right: slit patterns ---
    lam, b = 600e-9, 0.5e-3
    n, L = 2**17, 160 * b
    dx = L / n
    x = (np.arange(n) - n // 2) * dx
    u0 = (np.abs(x) <= b).astype(complex)
    XX = lambda v: 495 + 36 * v
    for k, N in enumerate((10, 1, 0.1)):
        z = b * b / (lam * N)
        i = np.abs(propagate(u0, dx, lam, z)) ** 2
        base, sc = 112 + 124 * k, 48
        line([(XX(-4), base), (XX(4), base)])
        line([(XX(-1), base), (XX(-1), base - sc), (XX(1), base - sc), (XX(1), base)], INK, 1, "2 3")
        v = np.linspace(-4, 4, 97)
        if N > 5:                          # finer steps where the pattern is rapid
            v = np.concatenate([[-4, -2], np.linspace(-1.5, 1.5, 151), [2, 4]])
        line([(XX(p), base - sc * q) for p, q in zip(v, np.interp(v, x / b, i))], BLUE, 1.8)
        if N < 1:
            line([(XX(p), base - sc * 4 * N * np.sinc(2 * N * p) ** 2) for p in v], RED, 1.8, "6 4")
        text(XX(-4), base - 74, f"z = {z * 1000:.0f} mm" if z < 1 else f"z = {z:.1f} m", "start")
        text(XX(4), base - 74, f"Fresnel number {N:g}", "end")
    for v in range(-4, 5, 2):
        line([(XX(v), base), (XX(v), base + 4)])
        text(XX(v), base + 18, str(v).replace("-", "−"))
    text(XX(0), base + 40, "position / half-width of the slit")
    save(W, H)
