"""Measuring the time constant of an RC circuit from its discharge.

A 470 uF capacitor charged to 9.00 V discharges through 100 kOhm, so RC = 47.0 s. Voltmeter
readings every 10 s are illustrative: the exact exponential plus small fixed reading offsets of a
few hundredths of a volt.
(a) Voltage against time, readings and the exponential V0 exp(-t/RC).
(b) ln(V/1 V) against time, with the least-squares line; minus the inverse slope is the time constant.
Used by content/experimental-methods/classical-laboratory/electromagnetism-experiments.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/experimental-methods/classical-laboratory/rc-discharge-time-constant.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 300
V0, TAU = 9.00, 100e3 * 470e-6
OFFSETS = [0.00, 0.03, -0.02, 0.02, -0.03, 0.01, 0.02, -0.01, 0.01, -0.02, 0.01, 0.00, -0.01]
TIMES = [10 * i for i in range(len(OFFSETS))]
READ = [round(V0 * exp(-t / TAU) + d, 2) for t, d in zip(TIMES, OFFSETS)]


def fit(xs, ys):
    """Least-squares straight line: slope, intercept, standard error of the slope."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    s2 = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2)
    return b, a, (s2 / sxx) ** 0.5


LN = [log(v) for v in READ]
SLOPE, INTER, SE = fit(TIMES, LN)
TAU_FIT, TAU_ERR = -1 / SLOPE, SE / SLOPE ** 2


def ax(t):
    return round(60 + t / 120 * 260)


def ay(v):
    return round(250 - v / 10 * 220)


def bx(t):
    return round(420 + t / 120 * 210)


def by(v):
    return round(250 - (v + 1.0) / 3.5 * 220)


def text(x, y, s, anchor="middle", size=12, color=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>'


def vlabel(x, y, s):
    return (f'<text x="{x}" y="{y}" font-size="12" text-anchor="middle" fill="{INK}" '
            f'transform="rotate(-90 {x} {y})">{s}</text>')


def circle(x, y, color):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/>'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Helvetica, Arial, sans-serif">']
for x0, x1 in ((60, 320), (420, 630)):
    out.append(f'<path d="M{x0} 30 V250 H{x1}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for t in range(0, 121, 30):
    for f in (ax, bx):
        out.append(f'<line x1="{f(t)}" y1="250" x2="{f(t)}" y2="255" stroke="{INK}"/>')
        out.append(text(f(t), 268, t, size=11))
for v in range(0, 11, 2):
    out.append(f'<line x1="55" y1="{ay(v)}" x2="60" y2="{ay(v)}" stroke="{INK}"/>')
    out.append(text(51, ay(v) + 4, v, "end", 11))
for i in range(8):
    v = -1.0 + 0.5 * i
    out.append(f'<line x1="415" y1="{by(v)}" x2="420" y2="{by(v)}" stroke="{INK}"/>')
    out.append(text(411, by(v) + 4, f"{v:.1f}", "end", 11))
out.append(text(190, 288, "time t (s)"))
out.append(text(525, 288, "time t (s)"))
out.append(vlabel(22, 140, "V (volt)"))
out.append(vlabel(380, 140, "ln(V / 1 V)"))
out.append(text(70, 22, "(a) discharge", "start"))
out.append(text(430, 22, "(b) linearized", "start"))
# (a) exponential and readings
pts = " ".join(f"{ax(t)},{ay(V0 * exp(-t / TAU))}" for t in range(0, 121, 4))
out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="7 4"/>')
for t, v in zip(TIMES, READ):
    out.append(circle(ax(t), ay(v), RED))
# 1/e marker
ve = V0 / exp(1)
out.append(f'<path d="M60 {ay(ve)} H{ax(TAU)} V250" fill="none" stroke="{OCHRE}" stroke-dasharray="2 4"/>')
out.append(text(ax(TAU) + 4, ay(ve) - 6, f"V₀/e at t = RC = {TAU:.0f} s", "start", 11, OCHRE))
out.append(text(300, 60, "readings", "end", 11, RED))
out.append(text(300, 76, "V₀ exp(−t/RC)", "end", 11, BLUE))
# (b) fit line and readings
out.append(f'<line x1="{bx(0)}" y1="{by(INTER)}" x2="{bx(120)}" y2="{by(INTER + 120 * SLOPE)}" '
           f'stroke="{GREEN}" stroke-width="1.8"/>')
for t, v in zip(TIMES, LN):
    out.append(f'<rect x="{bx(t) - 4}" y="{by(v) - 4}" width="8" height="8" fill="{RED}"/>')
out.append(text(625, 60, f"slope −{-SLOPE * 1000:.2f} per 1000 s", "end", 11, GREEN))
out.append(text(625, 76, f"RC = {TAU_FIT:.1f} ± {TAU_ERR:.1f} s", "end", 11, GREEN))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")

if __name__ == "__main__":
    print(READ)
    print(f"slope {SLOPE:.5f} /s, intercept {INTER:.4f}, tau {TAU_FIT:.2f} +- {TAU_ERR:.2f} s, V0 {exp(INTER):.3f}")
