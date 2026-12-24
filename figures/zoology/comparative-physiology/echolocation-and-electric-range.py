"""Echo window of a bat in three phases of a hunt, and fall of three sensory signals with distance.

Left: smallest (c d / 2) and largest (c T / 2) distance for calls of length d repeated every T.
Right: amplitude relative to 0.1 m of an echo from a small target in air (1/r^2 and 1.3 dB per metre
of absorption), of the field of an electric dipole (1/r^3) and of the disturbance of a fish's own field (1/r^6).
Used by content/zoology/comparative-physiology/animal-senses.md
"""
import sys
from math import log10
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, GREEN, OCHRE

C = 343.0  # speed of sound in air, m/s
fig = Svg(660, 340, 13)

# left panel
X0, X1, Y0 = 30, 300, 270
def x(r): return X0 + (X1 - X0) * (log10(r) + 1) / log10(200)
fig.text(165, 24, "Distances a bat can judge", weight="bold")
for r in (0.1, 1, 10):
    fig.line(x(r), 50, x(r), Y0, "#cfc7ba", 1, "3 4")
    fig.text(x(r), Y0 + 18, f"{r:g}")
fig.line(X0, Y0, X1, Y0)
fig.text(165, Y0 + 40, "distance to target (m)")
for k, (name, n, d, col) in enumerate((("search: 12 calls per s, 8 ms each", 12, 8e-3, BLUE),
                                       ("approach: 40 per s, 3 ms", 40, 3e-3, OCHRE),
                                       ("final buzz: 160 per s, 1 ms", 160, 1e-3, RED))):
    y = 90 + 70 * k
    a, b = C * d / 2, C / n / 2
    fig.text(X0 + 4, y - 14, name, color=col, anchor="start", box=True)
    fig.rect(x(a), y, x(b) - x(a), 13, fill=col, stroke="none")
    fig.text(x(a) - 4, y + 11, f"{a:.2f}", anchor="end", box=True)
    fig.text(x(b) + 4, y + 11, f"{b:.1f}", anchor="start", box=True)

# right panel
A0, A1, B0, B1 = 395, 640, 270, 50
def u(r): return A0 + (A1 - A0) * (log10(r) + 1) / log10(50)
def v(s): return B0 + (B1 - B0) * (log10(s) + 6) / 6
fig.text(517, 24, "How fast signals fade", weight="bold")
for r in (0.1, 0.3, 1, 3):
    fig.line(u(r), B0, u(r), B0 + 5)
    fig.text(u(r), B0 + 18, f"{r:g}")
for e in (0, -2, -4, -6):
    fig.line(A0 - 5, v(10.0 ** e), A0, v(10.0 ** e))
    fig.text(A0 - 8, v(10.0 ** e) + 4, "1" if e == 0 else "10^{%s}" % str(e).replace("-", "\u2212"), anchor="end")
fig.line(A0, v(1e-3), A1, v(1e-3), "#a79f92", 1, "2 4")
fig.line(A0, B1, A0, B0)
fig.line(A0, B0, A1, B0)
fig.text(517, B0 + 40, "distance (m)")
fig.raw(f'<text transform="translate(352 160) rotate(-90)" font-size="13" fill="{INK}" text-anchor="middle">relative amplitude</text>')
curves = (("echo", lambda r: (0.1 / r) ** 2 * 10 ** (-1.3 * 2 * (r - 0.1) / 20), BLUE, None),
          ("passive", lambda r: (0.1 / r) ** 3, GREEN, "8 4"),
          ("active", lambda r: (0.1 / r) ** 6, RED, "2 4"))
for _, f, col, dash in curves:
    pts = [0.1 * 50 ** (i / 60) for i in range(61)]
    fig.path([(u(r), v(f(r))) for r in pts if f(r) >= 1e-6], col, 2.4, dash)
fig.text(550, 98, "echo in air", color=BLUE, anchor="start")
fig.text(546, 226, "passive", color=GREEN, anchor="start")
fig.text(546, 241, "electric", color=GREEN, anchor="start")
fig.text(402, 206, "active", color=RED, anchor="start")
fig.text(402, 221, "electric", color=RED, anchor="start")
fig.save(__file__)
