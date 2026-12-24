"""Two results of the replica method: the replica-symmetric solution of the Sherrington-Kirkpatrick
(SK) model, and the free energy of the random energy model (REM).

Left: SK model without field. Order parameter q from q = integral of Dz tanh^2(b sqrt(q) z), with
b = J/(k T), and the entropy per spin that follows from it; the entropy becomes negative.
Right: REM. Annealed free energy per spin -kT ln 2 - J^2/(4 kT) (dashed), quenched one, equal to it
above T_c and constant below (solid), and average of -kT ln Z / N over samples of 2^20 random
levels with N = 20 (squares, fixed seed).
Used by content/statistical-mechanics/disordered-and-complex-systems/replica-method.md.

Writes a small hand-built SVG next to this script (a few seconds).
Run: python figures/statistical-mechanics/disordered-and-complex-systems/replica-sk-and-random-energy.py
"""
from math import log, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, YB, YT = 660, 320, 262, 26
z = np.linspace(-9, 9, 6001)
Dz = np.exp(-z * z / 2)
Dz /= Dz.sum()


def order(t):
    if t >= 1:
        return 0.0
    g = lambda q: (Dz * np.tanh(sqrt(q) * z / t) ** 2).sum() - q
    return brentq(g, 1e-9, 1)


def entropy(t):
    """Replica-symmetric entropy per spin / k at temperature t (units J/k)."""
    q, b = order(t), 1 / t
    x = b * sqrt(q) * z
    a = (Dz * (np.abs(x) + np.log1p(np.exp(-2 * np.abs(x))))).sum()
    return a - b * b * (1 - q) ** 2 / 4 - b * b * q * (1 - q)


def stability(t):
    """The replica-symmetric solution is stable only if this is below 1."""
    x = sqrt(order(t)) * z / t
    return (Dz / np.cosh(np.clip(x, -300, 300)) ** 4).sum() / t ** 2


TC = 1 / (2 * sqrt(log(2)))
annealed = lambda t: -t * log(2) - 1 / (4 * t)
quenched = lambda t: annealed(max(t, TC))
if __name__ == "__main__":
    for t in (0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
        print(f"SK T={t}: q={order(t):.4f} S/k={entropy(t):.4f} stability={stability(t):.3f}")
    print("entropy changes sign at", brentq(entropy, 0.1, 0.9))

    rng = np.random.default_rng(1)
    N, RUNS = 20, 40
    temps = np.arange(0.1, 1.21, 0.1)
    mean, same = np.zeros(len(temps)), np.zeros(len(temps))
    for _ in range(RUNS):
        e = np.sort(rng.standard_normal(2 ** N) * sqrt(N / 2))
        for i, t in enumerate(temps):
            w = np.exp(-(e - e[0]) / t)
            mean[i] += (e[0] - t * log(w.sum())) / N / RUNS
            same[i] += (w ** 2).sum() / w.sum() ** 2 / RUNS
    for row in zip(temps, mean, map(quenched, temps), map(annealed, temps), same, 1 - temps / TC):
        print("REM T=%.1f sampled %.3f quenched %.3f annealed %.3f same level %.3f 1-T/Tc %.3f" % row)

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
           f'height="{H}" font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" '
           f'fill="{INK}">']

    def text(x, y, s, color=INK, anchor="start"):
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>')

    def axes(xl, xr, tmax, lo, hi, yticks, title, ylabel, xlabel):
        fx = lambda t: xl + t / tmax * (xr - xl)
        fy = lambda v: YB - (v - lo) / (hi - lo) * (YB - YT)
        out.append(f'<path d="M{xl} {YT}V{YB}H{xr}" fill="none" stroke="{INK}"/>')
        for t in np.arange(0, tmax + 0.01, 0.2):
            out.append(f'<path d="M{fx(t):.1f} {YB}v4" stroke="{INK}"/>')
            text(fx(t), YB + 17, f"{t:.1f}", anchor="middle")
        for v in yticks:
            out.append(f'<path d="M{xl} {fy(v):.1f}h-4" stroke="{INK}"/>')
            text(xl - 7, fy(v) + 4, f"{v:.1f}".replace("-", "−"), anchor="end")
        text((xl + xr) / 2, 14, title, anchor="middle")
        text((xl + xr) / 2, YB + 40, xlabel, anchor="middle")
        out.append(f'<text transform="translate({xl - 43} {(YB + YT) / 2:.0f}) rotate(-90)" '
                   f'text-anchor="middle">{ylabel}</text>')
        return fx, fy

    def curve(fx, fy, ts, f, color, dash="", width=2):
        pts = " ".join(f"{fx(t):.1f},{fy(f(t)):.1f}" for t in ts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" '
                   f'stroke-width="{width}"{d}/>')

    fx, fy = axes(56, 316, 1.2, -0.2, 1.0, (-0.2, 0, 0.2, 0.4, 0.6, 0.8, 1.0),
                  "SK model, replica symmetric", "q, or entropy / k per spin", "temperature, units of J/k")
    ts = np.concatenate([np.linspace(0.02, 1, 50), [1.2]])
    curve(fx, fy, (0, 1.2), lambda t: 0, INK, "1 4", 1)
    curve(fx, fy, ts, order, BLUE, "7 4")
    curve(fx, fy, ts, entropy, RED)
    text(fx(0.42), fy(0.8), "order parameter q", BLUE)
    text(fx(0.92), fy(0.3), "entropy", RED)
    text(fx(0.3), fy(-0.12), "negative: impossible", RED)

    fx, fy = axes(400, 646, 1.2, -1.5, -0.7, (-1.4, -1.2, -1.0, -0.8), "random energy model",
                  "free energy per spin, units of J", "temperature, units of J/k")
    curve(fx, fy, np.linspace(0.187, 1.2, 60), annealed, INK, "6 4", 1.5)
    curve(fx, fy, np.concatenate([[0.01], np.linspace(TC, 1.2, 30)]), quenched, RED)
    out.append(f'<path d="M{fx(TC):.1f} {fy(quenched(0)):.1f}V{YB}" stroke="{INK}" '
               f'stroke-dasharray="1 4"/>')
    for t, v in zip(temps, mean):
        out.append(f'<rect x="{fx(t) - 3.5:.1f}" y="{fy(v) - 3.5:.1f}" width="7" height="7" '
                   f'fill="{BLUE}"/>')
    text(fx(TC) + 5, YB - 8, "critical temperature")
    text(fx(0.29), fy(-1.12), "annealed")
    text(fx(0.02), fy(-0.88), "quenched", RED)
    text(fx(0.38), fy(-0.735), "samples with N = 20", BLUE)
    out.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
