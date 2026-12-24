"""Two equal counter-streaming electron beams: linear growth and nonlinear vortex.

Left: growth rate of the unstable root of 1 = (wp^2/2)[1/(w - kv0)^2 + 1/(w + kv0)^2] against
kv0/wp. Dots: growth rates measured in small particle simulations. Right: phase space of one such
simulation (one-dimensional, periodic, one wavelength of the fastest mode, fixed ions) when the
field is largest; circles are electrons that began at +v0, crosses at -v0.
Used by content/plasma-physics/waves-and-instabilities/two-stream-instability.md.

Units: 1/wp for time, v0/wp for length. Writes a small hand-built SVG next to this script.
Run it to print the measured growth rates and the amplitude at saturation.
"""
from math import pi, sqrt
from pathlib import Path

import numpy as np

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330
KM = sqrt(3 / 8)
T_SHOWN = 32


def growth(k):
    """Growth rate / wp for k v0 / wp = k."""
    return sqrt(max(0, (sqrt(1 + 8 * k * k) - 1) / 2 - k * k))


def simulate(k, t_end, n=4000, amp=1e-4, dt=0.05):
    """Sheet model: each electron feels the exact 1D field of all the others and of the ions."""
    length = 2 * pi / k
    x0 = (np.arange(n // 2) + 0.5) * length / (n // 2)
    x = np.concatenate([x0 + amp * np.sin(k * x0), x0 - amp * np.sin(k * x0)])
    v = np.concatenate([np.ones(n // 2), -np.ones(n // 2)])

    def accel(x):
        # Gauss: E = (eps0/e n0 units) x - (number of electrons to the left) * L/n, mean removed
        y = np.mod(x, length)
        rank = np.empty(n)
        rank[np.argsort(y, kind="stable")] = np.arange(n) + 0.5
        e = y - rank * length / n
        return -(e - e.mean()), (e - e.mean())

    t, hist = 0.0, []
    a, e = accel(x)
    while t < t_end - 1e-9:
        v += a * dt / 2
        x += v * dt
        a, e = accel(x)
        v += a * dt / 2
        t += dt
        c = 2 * abs(np.mean(e * np.exp(-1j * k * x)))     # amplitude of the seeded wave
        hist.append((t, sqrt(np.mean(e ** 2)), c))
    return np.mod(x, length), v, np.array(hist), length


def measured(k):
    """Slope of ln(amplitude of the seeded wave) while it is between 0.005 and 0.05 m v0 wp / e."""
    h = simulate(k, 45)[2]
    s = slice(np.argmax(h[:, 2] > 5e-3), np.argmax(h[:, 2] > 5e-2))
    return np.polyfit(h[s, 0], np.log(h[s, 2]), 1)[0]


def text(x, y, s, anchor="middle", color=INK, extra=""):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>'


KS = (0.45, KM, 0.85)
dots = [(k, measured(k)) for k in KS]
x, v, hist, length = simulate(KM, T_SHOWN)
x = np.mod(x + 0.27 * length, length)      # moves the vortex to the middle of the plot

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
     f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
# --- left: growth rate ---
X0, X1, Y0, Y1 = 62, 310, 275, 35


def px(k):
    return X0 + k / 1.2 * (X1 - X0)


def py(g):
    return Y0 - g / 0.4 * (Y0 - Y1)


o.append(f'<path d="M{X0} {Y1}V{Y0}H{X1}" fill="none" stroke="{INK}"/>')
for i in range(7):
    o.append(f'<path d="M{px(i / 5):.1f} {Y0}v4" stroke="{INK}"/>' + text(px(i / 5), Y0 + 18, f"{i / 5:g}"))
for i in range(5):
    o.append(f'<path d="M{X0} {py(i / 10):.1f}h-4" stroke="{INK}"/>'
             + text(X0 - 8, py(i / 10) + 5, f"{i / 10:g}", "end"))
ks = [1.0 * (1 - (1 - i / 50) ** 2) for i in range(51)]
o.append('<polyline points="' + " ".join(f"{px(k):.1f},{py(growth(k)):.1f}" for k in ks)
         + f'" fill="none" stroke="{RED}" stroke-width="2.4"/>')
o.append(f'<path d="M{px(KM):.1f} {Y0}V{py(growth(KM)):.1f}" stroke="{INK}" stroke-dasharray="3 4"/>')
o.append(f'<path d="M{px(1):.1f} {Y0}H{X1}" stroke="{BLUE}" stroke-width="4"/>')
o.append(text(px(1.1), Y0 - 12, "stable", color=BLUE))
for k, g in dots:
    o.append(f'<circle cx="{px(k):.1f}" cy="{py(g):.1f}" r="4.5" fill="none" stroke="{INK}" '
             'stroke-width="1.8"/>')
o.append(text((X0 + X1) / 2, 315, "wavenumber, k v₀ / ωp"))
o.append(text(0, 0, "growth rate / ωp", extra=' transform="translate(18 155) rotate(-90)"'))
# --- right: phase space ---
A0, A1, B0, B1, VM = 385, 640, 275, 35, 3.0


def qx(s):
    return A0 + s / length * (A1 - A0)


def qy(u):
    return (B0 + B1) / 2 - u / VM * (B0 - B1) / 2


o.append(f'<path d="M{A0} {B1}V{B0}H{A1}V{B1}z" fill="none" stroke="{INK}"/>')
half = len(x) // 2
for sel, color, mark in ((slice(0, half, 7), RED, None), (slice(half, None, 7), BLUE, "x")):
    d = "".join(f"M{qx(a):.0f} {qy(b):.0f}" + ("h0" if mark is None else "l3 3m-3 0l3-3")
                for a, b in zip(x[sel], v[sel]))
    o.append(f'<path d="{d}" stroke="{color}" fill="none" stroke-width="'
             + ('3.4" stroke-linecap="round"/>' if mark is None else '1"/>'))
for u in (-2, -1, 0, 1, 2):
    o.append(f'<path d="M{A0} {qy(u):.1f}h-4" stroke="{INK}"/>'
             + text(A0 - 8, qy(u) + 5, str(u).replace("-", "−"), "end"))
o.append(text((A0 + A1) / 2, 297, "position, one wavelength"))
o.append(text((A0 + A1) / 2, 315, "dots: began at +v₀, crosses: at −v₀"))
o.append(text(0, 0, "velocity / v₀", extra=' transform="translate(350 155) rotate(-90)"'))
o.append(text((A0 + A1) / 2, 26, f"t = {T_SHOWN}/ωp"))
o.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(o) + "\n", encoding="utf-8")
if __name__ == "__main__":
    for k, g in dots:
        print(f"k v0/wp = {k:.3f}: theory {growth(k):.4f}, simulation {g:.4f}")
    long = simulate(KM, 60)[2]
    i = long[:, 1].argmax()
    print("largest rms field", long[i], "energy fraction", long[i, 1] ** 2, "v range", v.min(), v.max())
    print("t, E:", [(round(a, 1), round(b, 4)) for a, b, _ in long[::80]])
