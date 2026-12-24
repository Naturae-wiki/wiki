"""Mean position of an electron packet against the classical trajectory with the same start.

Left: harmonic potential, where the two coincide. Right: the same potential plus a quartic term,
where the classical orbit keeps its amplitude and the quantum mean does not.
Units: eV, nm, fs. The packet is propagated with the split-step Fourier method (needs numpy).
Used by content/quantum-mechanics/postulates-and-formalism/ehrenfest-theorem.md.

Run: python figures/quantum-mechanics/postulates-and-formalism/ehrenfest-mean-position.py
"""

from math import pi
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 310
C, HBAR = 0.0380998, 0.6582120   # hbar^2 / (2 m_e) in eV nm^2, hbar in eV fs
HW = 0.1                         # hbar * omega_0 in eV
K = HW ** 2 / (2 * C)            # m omega_0^2 in eV / nm^2
START = 2.0                      # nm
LAM = 0.2 * K / START ** 2       # quartic coefficient in eV / nm^4
SIGMA = (C / HW) ** 0.5          # spread of the oscillator ground state, nm
T0 = 2 * pi * HBAR / HW          # period of small oscillations, fs
PERIODS, STEPS, KEEP = 5, 5000, 25


def quantum(lam):
    """Mean position every KEEP steps."""
    n, length = 1024, 30.0
    x = (np.arange(n) - n / 2) * length / n
    k = 2 * pi * np.fft.fftfreq(n, length / n)
    dt = PERIODS * T0 / STEPS
    psi = np.exp(-(x - START) ** 2 / (4 * SIGMA ** 2)).astype(complex)
    psi /= np.sqrt((abs(psi) ** 2).sum())
    half = np.exp(-0.5j * (K * x ** 2 / 2 + lam * x ** 4 / 4) * dt / HBAR)
    kinetic = np.exp(-1j * C * k ** 2 * dt / HBAR)
    means = []
    for j in range(STEPS + 1):
        if j % KEEP == 0:
            means.append(float((abs(psi) ** 2 * x).sum()))
        psi = half * np.fft.ifft(kinetic * np.fft.fft(half * psi))
    return means


def classical(lam):
    """Velocity-Verlet trajectory of a point particle at the same times."""
    mass, dt = HBAR ** 2 / (2 * C), PERIODS * T0 / STEPS
    x, v, xs = START, 0.0, []
    for j in range(STEPS + 1):
        if j % KEEP == 0:
            xs.append(x)
        v -= dt / 2 * (K * x + lam * x ** 3) / mass
        x += dt * v
        v -= dt / 2 * (K * x + lam * x ** 3) / mass
    return xs


def py(x):
    return 146 - x / 2.3 * 106


def text(x, y, s, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{s}</text>'


MID = 'text-anchor="middle"'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">']
for left, lam, title in ((54, 0.0, "harmonic"), (368, LAM, "harmonic + quartic")):
    wide = 276

    def px(t):
        return left + t / PERIODS * wide

    out.append(f'<path d="M{left} 40V252H{left + wide}" fill="none" stroke="{INK}"/>')
    out.append(f'<path d="M{left} {py(0):.1f}H{left + wide}" stroke="{INK}" stroke-dasharray="1 3"/>')
    out.append(text(left + wide / 2, 24, title, MID))
    for t in range(PERIODS + 1):
        out.append(f'<path d="M{px(t):.1f} 252v4" stroke="{INK}"/>' + text(px(t), 270, t, MID))
    for x in (-2, -1, 0, 1, 2):
        out.append(f'<path d="M{left} {py(x):.1f}h-4" stroke="{INK}"/>'
                   + text(left - 7, py(x) + 4, str(x).replace("-", "−"), 'text-anchor="end"'))
    for ys, style in ((quantum(lam), f'stroke="{BLUE}" stroke-width="2.4"'),
                      (classical(lam), f'stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 4"')):
        pts = " ".join(f"{px(j * KEEP / STEPS * PERIODS):.1f},{py(y):.1f}" for j, y in enumerate(ys))
        out.append(f'<polyline points="{pts}" fill="none" {style}/>')
    out.append(text(left + wide / 2, 288, "time / T₀", MID))
out.append(f'<text transform="translate(16 146) rotate(-90)" {MID}>position (nm)</text>')
out.append(f'<path d="M190 302h26" stroke="{BLUE}" stroke-width="2.4"/>' + text(222, 306, "quantum mean"))
out.append(f'<path d="M340 302h26" stroke="{RED}" stroke-width="1.8" stroke-dasharray="5 4"/>' + text(372, 306, "classical path"))
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
