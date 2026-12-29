import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

K, a, B = 20.0, 40.0, 40.0               # m/d, density ratio, m
x = np.linspace(0, 900, 150)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for q, c in ((1.0, BLUE), (0.5, RED)):
    z = a * np.sqrt(2 * q * x / (K * (1 + a)))
    toe = K * (1 + a) * B**2 / (2 * a**2 * q)
    xs = np.append(x[x < toe], toe)
    ax.plot(xs, -np.append(z[x < toe], B), color=c)
    ax.plot([toe], [-B], "o", color=c)
ax.axhline(0, color=INK, lw=0.8)
ax.axhline(-B, color=INK, lw=2)
ax.text(355, -34, "$q' = 1$ m²/d", color=BLUE)
ax.text(520, -26, "$q' = 0.5$ m²/d", color=RED)
ax.text(620, -12, "fresh water")
ax.text(40, -37, "salt water")
ax.set_xlabel("distance from the shore (m)")
ax.set_ylabel("elevation (m, sea level = 0)")
ax.set_xlim(0, 900)
ax.set_ylim(-43, 3)
save(fig)
