"""Left: A <-> B approaching the same equilibrium from both sides with one time constant.
Right: relaxation of [C] in A + B <-> C after a temperature jump, integrated from the full rate equation.

Used by content/physical-chemistry/chemical-kinetics/reversible-reactions-and-relaxation-methods.md
"""
import sys
from math import exp, sqrt
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE, OCHRE

fig = Svg(660, 345)
Y0, H, W = 275, 210, 245

# left: k_f = 0.030, k_r = 0.010 min^-1, fraction of B
kf, kr = 0.030, 0.010
X = 55
eq, tmax = kf / (kf + kr), 120


def p(t, y):
    return X + W * t / tmax, Y0 - H * y


fig.text(X + W / 2, 20, "Approach from both sides", 15, weight="bold")
fig.text(X + W / 2, 40, "k_f = 0.030, k_r = 0.010 min^{−1}", 13)
fig.line(X, Y0, X + W + 8, Y0)
fig.line(X, Y0, X, Y0 - H - 8)
for t in range(0, 121, 30):
    fig.line(*p(t, 0), p(t, 0)[0], Y0 + 5)
    fig.text(p(t, 0)[0], Y0 + 20, str(t), 13)
for y in (0, 0.25, 0.5, 0.75, 1):
    fig.line(X - 5, p(0, y)[1], X, p(0, y)[1])
    fig.text(X - 9, p(0, y)[1] + 5, f"{y:g}", 13, anchor="end")
fig.line(*p(0, eq), *p(tmax, eq), OCHRE, 1.4, "3 4")
ts = [tmax * n / 60 for n in range(61)]
fig.path([p(t, eq + (0 - eq) * exp(-(kf + kr) * t)) for t in ts], BLUE, 2.4)
fig.path([p(t, eq + (1 - eq) * exp(-(kf + kr) * t)) for t in ts], RED, 2.4, "8 4")
fig.text(*p(27, 0.92), "from pure B", 13, RED, "start")
fig.text(*p(32, 0.42), "from pure A", 13, BLUE, "start")
fig.text(*p(72, 0.62), "K/(1 + K) = 0.75", 13, OCHRE, "start")
fig.text(X + W / 2, Y0 + 42, "time / min", 13)
fig.raw(f'<text transform="translate(14 {Y0 - H / 2:.0f}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">fraction present as B</text>')

# right: A + B <-> C, [A] + [C] = [B] + [C] = 9e-5 mol/L, k_f = 5e8 L/mol/s and
# k_r = 2e4 1/s after the jump; K is 1.39 times larger before it
kf2, kr2, tot = 5e8, 2e4, 9e-5


def ceq(K):  # [C] at equilibrium with [A] = [B] = tot - [C]
    b = 2 * tot + 1 / K
    return (b - sqrt(b * b - 4 * tot * tot)) / 2


K2 = kf2 / kr2
c0, c1 = ceq(K2 * 1.39), ceq(K2)
tau = 1 / (kf2 * 2 * (tot - c1) + kr2)
X2, T0, T1 = 395, -15, 60


def q(t, z):  # t in microseconds, z = fraction of the displacement left
    return X2 + W * (t - T0) / (T1 - T0), Y0 - H * (0.12 + 0.45 * z)


c, dt, pts, out = c0, 5e-8, [], []
for n in range(1201):
    if n % 20 == 0:
        out.append(((c - c1) / (c0 - c1), n * dt * 1e6))
    c += dt * (kr2 * -c + kf2 * (tot - c) ** 2)
fig.text(X2 + W / 2, 20, "Temperature jump, A + B ⇌ C", 15, weight="bold")
fig.text(X2 + W / 2, 40, "exothermic association", 13)
fig.line(X2, Y0, X2 + W + 8, Y0)
fig.line(X2, Y0, X2, Y0 - H - 8)
for t in (0, 20, 40, 60):
    fig.line(q(t, 0)[0], Y0, q(t, 0)[0], Y0 + 5)
    fig.text(q(t, 0)[0], Y0 + 20, str(t), 13)
fig.path([(X2, Y0 - 0.8 * H), (q(0, 0)[0], Y0 - 0.8 * H), (q(0, 0)[0], Y0 - 0.95 * H), (X2 + W, Y0 - 0.95 * H)], RED, 2)
fig.text(X2 + W - 4, Y0 - 0.95 * H + 18, "temperature", 13, RED, "end")
fig.path([q(T0, 1), q(0, 1)] + [q(t, z) for z, t in out], BLUE, 2.4)
fig.line(*q(0, 0), *q(T1, 0), OCHRE, 1.4, "3 4")
tu = tau * 1e6
fig.line(*q(tu, 0), *q(tu, exp(-1)), INK, 1.2)
fig.line(*q(0, 0), *q(0, 1), INK, 1.2)
fig.arrow(*q(0, -0.1), *q(tu, -0.1), INK, 1.2, both=True)
fig.text(q(tu, 0)[0] + 6, q(0, -0.1)[1] + 5, f"τ = {tu:.0f} μs", 13, INK, "start")
fig.text(*q(16, 0.68), "[C] relaxes to the", 13, BLUE, "start")
fig.text(q(16, 0)[0], q(0, 0.68)[1] + 16, "new equilibrium", 13, BLUE, "start")
fig.text(X2 + W / 2, Y0 + 42, "time / μs", 13)
fig.raw(f'<text transform="translate({X2 - 12} {Y0 - H / 2:.0f}) rotate(-90)" font-size="13" text-anchor="middle" '
        f'fill="{INK}">signal (not to scale)</text>')
fig.save(__file__)
