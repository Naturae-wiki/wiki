"""Hammett plot for the acid dissociation of substituted anilinium ions in water, from measured acid exponents,
with the line fitted to four points and the deviation of the 4-nitro compound.
Used by organic-chemistry/reaction-mechanisms/linear-free-energy-relationships."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from chemistry import Svg, INK, RED, BLUE

# substituent: (sigma, pKa of the anilinium ion)
DATA = {"4-OCH_3": (-0.268, 5.36), "H": (0.0, 4.62), "4-CF_3": (0.54, 2.75), "3-NO_2": (0.710, 2.46), "4-NO_2": (0.778, 1.00)}
Y = {k: (s, DATA["H"][1] - p) for k, (s, p) in DATA.items()}
fit = [Y[k] for k in DATA if k != "4-NO_2"]
mx, my = sum(a for a, _ in fit) / len(fit), sum(b for _, b in fit) / len(fit)
rho = sum((a - mx) * (b - my) for a, b in fit) / sum((a - mx) ** 2 for a, _ in fit)
c = my - rho * mx
print(f"rho = {rho:.2f}, intercept = {c:.2f}, sigma needed for 4-NO2 = {(Y['4-NO_2'][1] - c) / rho:.2f}")

fig = Svg(660, 450)
L, T, W, H = 80, 30, 540, 350
x = lambda s: L + (s + 0.4) / 1.8 * W
y = lambda v: T + H - (v + 1.2) / 5.4 * H
fig.rect(L, T, W, H)
for i in range(-2, 15, 2):
    s = i / 10
    fig.line(x(s), T + H, x(s), T + H + 5)
    fig.text(x(s), T + H + 21, f"{s:.1f}".replace("-", "−"), 13)
for v in range(-1, 5):
    fig.line(L - 5, y(v), L, y(v))
    fig.text(L - 10, y(v) + 5, str(v).replace("-", "−"), 13, anchor="end")
fig.line(L, y(0), L + W, y(0), "#d0c7ba", 1)
fig.line(x(0), T, x(0), T + H, "#d0c7ba", 1)
fig.text(L + W / 2, 440, "substituent constant σ", 14)
fig.raw(f'<text x="24" y="{T + H / 2}" font-size="14" fill="{INK}" text-anchor="middle" '
        f'transform="rotate(-90 24 {T + H / 2})">pKa of anilinium − pKa of X-anilinium</text>')
fig.line(x(-0.36), y(rho * -0.36 + c), x(1.3), y(rho * 1.3 + c), BLUE, 2)
fig.line(x(-0.4), y(-0.4), x(1.4), y(1.4), INK, 1.5, "7 5")
fig.text(x(0.2), y(2.9), f"anilinium ions: ρ = {rho:.1f}", 14, BLUE, weight="bold")
fig.line(x(0.36), y(2.72), x(0.58), y(rho * 0.58 + c) - 3, BLUE, 1)
fig.text(x(0.78), y(0.1), "benzoic acids: ρ = 1 (reference)", 14)
off = {"4-OCH_3": (12, 14, "start"), "H": (12, 16, "start"), "4-CF_3": (12, 14, "start"), "3-NO_2": (13, 14, "start")}
for k, (a, b) in Y.items():
    if k == "4-NO_2":
        continue
    fig.circle(x(a), y(b), 5, BLUE, BLUE)
    dx, dy, an = off[k]
    fig.text(x(a) + dx, y(b) + dy, k, 14, anchor=an)
a, b = Y["4-NO_2"]
s2 = (b - c) / rho
fig.rect(x(a) - 5, y(b) - 5, 10, 10, RED, RED)
fig.text(x(a) - 12, y(b) - 8, "4-NO_2", 14, RED, "end")
fig.arrow(x(a) + 9, y(b), x(s2) - 2, y(b), RED, dash="4 4")
fig.line(x(s2), y(b) + 6, x(s2), T + H, RED, 1.2, "2 4")
fig.text(x(s2) + 8, y(-0.75), f"σ^− ≈ {s2:.2f}", 14, RED, "start")
fig.save(__file__)
