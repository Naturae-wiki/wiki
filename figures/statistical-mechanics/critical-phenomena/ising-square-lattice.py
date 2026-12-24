"""Two-dimensional Ising model on the square lattice without field.

Left: exact spontaneous magnetization m(T) = (1 - sinh(2J/kT)^-4)^(1/8) below the critical
temperature. Right: configurations of a 32 x 32 periodic lattice drawn with the Metropolis
algorithm (fixed seed, start from all spins up) at the three temperatures marked on the left.
Used by content/statistical-mechanics/critical-phenomena/ising-model.md.

Writes a small hand-built SVG (no matplotlib) next to this script; takes a few seconds.
Run: python figures/statistical-mechanics/critical-phenomena/ising-square-lattice.py
"""
from math import exp, log, sinh, sqrt
from pathlib import Path
from random import Random

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 680, 250
TC = 2 / log(1 + sqrt(2))   # k_B T_c / J
L, SWEEPS = 32, 1500
CASES = [("a", 1.8, BLUE), ("b", TC, RED), ("c", 3.5, GREEN)]
X0, X1, Y0, Y1 = 50, 262, 200, 34
T_MAX = 4.0


def m_exact(T):
    return (1 - sinh(2 / T) ** -4) ** 0.125 if T < TC else 0.0


def sample(T, rng):
    """Metropolis sampling at temperature T (in J/k_B), starting from all spins up."""
    s = [[1] * L for _ in range(L)]
    accept = {dE: exp(-dE / T) for dE in (4, 8)}
    for _ in range(SWEEPS * L * L):
        i, j = int(rng.random() * L), int(rng.random() * L)
        dE = 2 * s[i][j] * (s[i - 1][j] + s[(i + 1) % L][j] + s[i][j - 1] + s[i][(j + 1) % L])
        if dE <= 0 or rng.random() < accept[dE]:
            s[i][j] = -s[i][j]
    return s


def px(T):
    return X0 + T / T_MAX * (X1 - X0)


def py(m):
    return Y0 - m / 1.05 * (Y0 - Y1)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">',
       f'<g fill="none" stroke="{INK}">', f'<path d="M{X0} {Y1 - 8}V{Y0}H{X1}"/>']
ticks = "".join(f"M{px(T):.1f} {Y0}v4" for T in range(5))
ticks += "".join(f"M{X0} {py(m):.1f}h-4" for m in (0, 0.5, 1))
out.append(f'<path d="{ticks}"/>')
temps = [0.4 + i * 0.05 for i in range(35)] + [TC * (1 - 10 ** (-k / 4)) for k in range(5, 24)]
temps = sorted(T for T in temps if T < TC)
pts = f"{px(0):.1f},{py(1):.1f} " + " ".join(f"{px(T):.1f},{py(m_exact(T)):.1f}" for T in temps)
out.append(f'<polyline points="{pts} {px(TC):.1f},{py(0):.1f} {px(T_MAX):.1f},{py(0):.1f}" '
           f'stroke-width="2.2"/></g>')

rng = Random(4)
for k, (name, T, color) in enumerate(CASES):
    x, y = px(T), py(m_exact(T))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}"/>')
    dx, dy = {"a": (0, 20), "b": (12, -10), "c": (0, -11)}[name]
    out.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="middle" fill="{color}" '
               f'font-weight="bold">{name}</text>')
    s, left, cell = sample(T, rng), 290 + k * 132, 3.75
    runs = ""
    for r, row in enumerate(s):       # one path command per horizontal run of up spins
        c = 0
        while c < L:
            n = c
            while n < L and row[n] == 1:
                n += 1
            if n > c:
                runs += f"M{c} {r}h{n - c}"
            c = max(n, c + 1)
    out.append(f'<g transform="translate({left} 56) scale({cell})"><path d="{runs}" '
               f'transform="translate(0 .5)" stroke="{color}" stroke-width="1.02"/>'
               f'<rect width="{L}" height="{L}" fill="none" stroke="{INK}" stroke-width=".25"/></g>')
    m = sum(map(sum, s)) / L ** 2
    mtext = f"{m:+.2f}".replace("-", "−")
    cx = left + L * cell / 2
    out.append(f'<text x="{cx}" y="46" text-anchor="middle"><tspan font-weight="bold" '
               f'fill="{color}">{name}</tspan></text>'
               f'<text x="{cx}" y="211" text-anchor="middle">T = {T:.2f} J/k</text>')
    out.append(f'<text x="{cx}" y="194" text-anchor="middle">magnetization {mtext}</text>')
    print(name, T, m)

out.append('<g text-anchor="middle">')
for T in range(5):
    out.append(f'<text x="{px(T):.1f}" y="{Y0 + 17}">{T}</text>')
out.append(f'<text x="{(X0 + X1) / 2}" y="{Y0 + 37}">temperature T, in units of J/k</text>')
out.append(f'<text transform="translate(14 {(Y0 + Y1) / 2}) rotate(-90)">magnetization per spin m</text>')
out.append('<text x="481" y="20">coloured: spin up; white: spin down</text></g>')
out.append('<g text-anchor="end">')
for m in (0, 0.5, 1):
    out.append(f'<text x="{X0 - 7}" y="{py(m) + 4:.1f}">{m:g}</text>')
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
