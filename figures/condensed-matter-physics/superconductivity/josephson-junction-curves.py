"""Current-voltage curve of a Josephson junction and its critical current in a magnetic field.

Left: resistively shunted junction without capacitance, dphi/dtau = i - sin(phi), where
tau = 2e Ic R t / hbar. Without radiation the mean voltage is sqrt(i^2 - 1); with a microwave
current i_1 sin(w tau) added it is computed by Runge-Kutta integration and shows Shapiro steps
at multiples of h f / 2e. Right: maximum supercurrent of a single uniform junction, |sin(pi x)/(pi x)|, and
of a loop with two equal small junctions, |cos(pi x)|, against flux in units of Phi_0 = h/2e.
Used by content/condensed-matter-physics/superconductivity/josephson-effect.md.

Needs numpy.
Run: python figures/condensed-matter-physics/superconductivity/josephson-junction-curves.py
"""
from pathlib import Path

import numpy as np

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"
W, H, Y0, Y1 = 700, 320, 260, 46
FREQ, DRIVE = 0.7, 1.0        # microwave: angular frequency in units of 2e Ic R / hbar, amplitude / Ic


def mean_voltage(i, w=FREQ, i1=DRIVE, per=200, skip=60, keep=300):
    """Mean of dphi/dtau, in units of Ic R, over `keep` periods after `skip` periods."""
    h = 2 * np.pi / w / per
    rhs = lambda t, p: i + i1 * np.sin(w * t) - np.sin(p)
    p = np.zeros_like(i)
    for n in range((skip + keep) * per):
        if n == skip * per:
            start = p.copy()
        t = n * h
        a = rhs(t, p)
        b = rhs(t + h / 2, p + h / 2 * a)
        c = rhs(t + h / 2, p + h / 2 * b)
        d = rhs(t + h, p + h * c)
        p = p + h / 6 * (a + 2 * b + 2 * c + d)
    return (p - start) / (keep * per * h)


def text(x, y, s, color=INK, anchor="middle", extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}"{extra}>{s}</text>'


def line(xs, ys, color, dash="", width=2.2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(xs, ys))
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']

# --- Left: current upwards, mean voltage (in units of h f / 2e) to the right ---
vx = lambda v: 50 + v / 3.3 * 280
iy = lambda i: Y0 - i / 2.4 * (Y0 - Y1)
i = np.linspace(0, 2.4, 241)
v = mean_voltage(i) / FREQ
grid = "".join(f"M{vx(n):.1f} {Y0}V{Y1}" for n in (1, 2, 3))
out.append(f'<path d="{grid}" stroke="{INK}" stroke-opacity="0.25" fill="none"/>')
v0 = np.sqrt(np.clip(i * i - 1, 0, None)) / FREQ
ok = v0 <= 3.3
out.append(line(vx(v0[ok]), iy(i[ok]), RED, "7 4"))
ok = v <= 3.3
out.append(line(vx(v[ok]), iy(i[ok]), BLUE))
ticks = "".join(f"M{vx(n):.1f} {Y0}v4" for n in range(4)) + "".join(f"M50 {iy(n):.1f}h-4" for n in range(3))
out.append(f'<path d="M50 {Y1}V{Y0}H{vx(3.3):.1f}{ticks}" stroke="{INK}" fill="none"/>')
out += [text(vx(n), Y0 + 18, str(n)) for n in range(4)] + [text(42, iy(n) + 4, str(n), anchor="end") for n in range(3)]
out += [text(190, 18, "Current against mean voltage"), text(190, Y0 + 40, "mean voltage / (h f / 2e)"),
        text(0, 0, "current I / Ic", extra=' transform="translate(18 153) rotate(-90)"'),
        f'<rect x="{vx(1) - 2:.1f}" y="{iy(1.9) - 12:.1f}" width="22" height="16" fill="white"/>',
        text(vx(0.1), iy(1.9), "no microwaves", RED, "start"),
        f'<rect x="{vx(1.55) - 2:.1f}" y="{iy(0.62) - 12:.1f}" width="108" height="16" fill="white"/>',
        text(vx(1.55), iy(0.62), "with microwaves", BLUE, "start")]

# --- Right: maximum current against flux ---
fx = lambda x: 400 + (x + 3) / 6 * 280
fy = lambda a: Y0 - a / 1.1 * (Y0 - Y1)
x = np.linspace(-3, 3, 241)
out.append(line(fx(x), fy(np.abs(np.cos(np.pi * x))), GREEN, "2 4", 1.8))
out.append(line(fx(x), fy(np.abs(np.sinc(x))), BLUE))
ticks = "".join(f"M{fx(n):.1f} {Y0}v4" for n in range(-3, 4)) + "".join(f"M400 {fy(n):.1f}h-4" for n in (0, 0.5, 1))
out.append(f'<path d="M400 {Y1}V{Y0}H680{ticks}" stroke="{INK}" fill="none"/>')
out += [text(fx(n), Y0 + 18, str(n).replace("-", "−")) for n in range(-3, 4)]
out += [text(392, fy(n) + 4, f"{n:g}", anchor="end") for n in (0, 0.5, 1)]
out += [text(540, 18, "Largest supercurrent / its value at zero flux"),
        text(540, 36, "solid: one junction", BLUE, "end"), text(552, 36, "dotted: two in a loop", GREEN, "start"),
        text(540, Y0 + 40, "magnetic flux / Φ₀")]
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
