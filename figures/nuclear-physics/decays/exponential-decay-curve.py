"""The radioactive decay law: N(t)/N0 = exp(-t/tau) = 2^(-t/t_half).

The smooth curve is the expected fraction of nuclei left; dots mark each half-life (1/2, 1/4,
1/8, ...). The dashed tangent at t = 0 reaches zero at the mean lifetime tau = t_half/ln 2,
where the curve is at 1/e. The staircase is one simulated sample of 40 nuclei, each surviving
each small time step with probability 1 - lambda dt (fixed random seed), to show that single
decays are random while the average follows the exponential.
Used by content/nuclear-physics/decays/radioactive-decay-law.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/nuclear-physics/decays/exponential-decay-curve.py
"""
import math
import random
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in figures/naturae.py
W, H = 640, 360
X0, X1, Y0, Y1 = 70, 600, 310, 30  # plot box: x from 0 to TMAX half-lives, y from 0 to 1
TMAX = 5.0
LAM = math.log(2)  # time measured in half-lives
TAU = 1 / LAM


def px(t):
    return round(X0 + (X1 - X0) * t / TMAX)


def py(f):
    return round(Y0 - (Y0 - Y1) * f)


def simulate(n=40, dt=0.002, seed=3):
    """Times (in half-lives) at which each of n nuclei decays, step by step."""
    rng = random.Random(seed)
    alive, t, times = n, 0.0, []
    while alive and t < TMAX:
        t += dt
        decays = sum(1 for _ in range(alive) if rng.random() < LAM * dt)
        alive -= decays
        times += [t] * decays
    return n, times


def main():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']
    # Axes, ticks and grid.
    s.append(f'<path d="M{X0} {Y1 - 10}V{Y0}H{X1 + 10}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    for k in range(int(TMAX) + 1):
        s.append(f'<path d="M{px(k)} {Y0}v5" stroke="{INK}"/>'
                 f'<text x="{px(k)}" y="{Y0 + 19}" text-anchor="middle">{k}</text>')
    for f, lab in [(1, "1"), (0.5, "1/2"), (0.25, "1/4"), (0.125, "1/8")]:
        s.append(f'<path d="M{X0 - 5} {py(f)}h5" stroke="{INK}"/>'
                 f'<text x="{X0 - 9}" y="{py(f) + 4}" text-anchor="end">{lab}</text>')
        if f < 1:
            s.append(f'<path d="M{X0} {py(f)}H{px(-math.log2(f))}V{Y0}" fill="none" stroke="{INK}" '
                     f'stroke-opacity="0.35" stroke-dasharray="2 3"/>')
    s.append(f'<text x="{(X0 + X1) // 2}" y="{Y0 + 42}" text-anchor="middle">time t, in half-lives t½</text>'
             f'<text x="22" y="{(Y0 + Y1) // 2}" text-anchor="middle" '
             f'transform="rotate(-90 22 {(Y0 + Y1) // 2})">fraction left N(t)/N₀</text>')
    # Simulated sample: a staircase.
    n, times = simulate()
    pts, alive = [f"M{px(0)} {py(1)}"], n
    for t in times:
        alive -= 1
        pts.append(f"H{px(t)}V{py(alive / n)}")
    pts.append(f"H{px(TMAX)}")
    s.append(f'<path d="{"".join(pts)}" fill="none" stroke="{OCHRE}" stroke-width="1.6"/>')
    # Expected curve.
    curve = " ".join(f"{px(t)},{py(math.exp(-LAM * t))}" for t in [i * TMAX / 200 for i in range(201)])
    s.append(f'<polyline points="{curve}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    for k in range(1, int(TMAX) + 1):
        s.append(f'<circle cx="{px(k)}" cy="{py(0.5 ** k)}" r="4.5" fill="{BLUE}"/>')
    # Tangent at t = 0 hits zero at tau; the curve is 1/e there.
    s.append(f'<path d="M{px(0)} {py(1)}L{px(TAU)} {py(0)}" stroke="{RED}" stroke-width="1.5" '
             f'stroke-dasharray="7 4"/>'
             f'<rect x="{px(TAU) - 4}" y="{py(math.exp(-1)) - 4}" width="8" height="8" fill="{RED}"/>'
             f'<path d="M{px(TAU)} {py(math.exp(-1))}V{Y0}" stroke="{RED}" stroke-dasharray="2 3"/>'
             f'<text x="{px(TAU) + 8}" y="{py(math.exp(-1)) - 8}" fill="{RED}">1/e at t = τ = '
             f'{TAU:.2f} t½</text>'
             f'<text x="{px(TAU)}" y="{Y0 + 19}" text-anchor="middle" fill="{RED}">τ</text>')
    # Legend.
    lx, ly = 360, 70
    s.append(f'<path d="M{lx} {ly}h30" stroke="{BLUE}" stroke-width="2.4"/>'
             f'<circle cx="{lx + 15}" cy="{ly}" r="4.5" fill="{BLUE}"/>'
             f'<text x="{lx + 38}" y="{ly + 4}">expected: exp(−t/τ) = 2^(−t/t½)</text>'
             f'<path d="M{lx} {ly + 22}h10v6h10v6h10" fill="none" stroke="{OCHRE}" stroke-width="1.6"/>'
             f'<text x="{lx + 38}" y="{ly + 30}">one sample of {n} nuclei</text>'
             f'<path d="M{lx} {ly + 50}h30" stroke="{RED}" stroke-width="1.5" stroke-dasharray="7 4"/>'
             f'<text x="{lx + 38}" y="{ly + 54}">initial slope, reaches 0 at τ</text>')
    s.append("</svg>")
    Path(__file__).with_suffix(".svg").write_text("\n".join(s) + "\n")


if __name__ == "__main__":
    main()
