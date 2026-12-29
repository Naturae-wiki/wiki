import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, save

# Paris-law crack of the fatigue page (edge crack, 0 to 120 MPa) and a model POD curve.
k = 1.0e-10 * (1.12 * 120 * np.sqrt(np.pi)) ** 3
ac = (35 / (1.12 * 120)) ** 2 / np.pi
length = lambda n: 1e3 * (0.001 ** -0.5 - k * n / 2) ** -2
n_f = 2 * (0.001 ** -0.5 - ac ** -0.5) / k
beta = np.log(9) / np.log(2)
pod = lambda a: 1 / (1 + (2 / a) ** beta)

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2))
x = np.r_[np.linspace(0.05, 5, 26), np.linspace(5.5, 10, 8)]
a.plot(x, pod(x), color=INK)
for size, p, lab in [(2, 0.5, "a₅₀"), (4, 0.9, "a₉₀")]:
    a.plot([size, size, 0], [0, p, p], color=RED, lw=1, ls=":")
    a.plot(size, p, "o", color=RED)
    a.text(size + 0.25, p - 0.07, lab, color=RED)
a.set(xlim=(0, 10), ylim=(0, 1.03), xlabel="crack length a (mm)", ylabel="POD", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 0.9, 1])

n = n_f * (1 - np.linspace(1, 0, 30) ** 2)
b.plot(n / 1e3, length(n), color=INK)
b.plot(n_f / 1e3, ac * 1e3, "x", color=INK, ms=9, mew=2)
b.text(35.8, 21.6, "fracture", ha="right", va="center")
b.axhline(4, color=RED, lw=1, ls=":")
b.text(0.5, 4.4, "a₉₀", color=RED)
for i in (9000, 18000, 27000):
    b.plot(i / 1e3, length(i), "o", color=BLUE)
    b.annotate(f"POD {pod(length(i)):.2f}", (i / 1e3, length(i)), (i / 1e3, length(i) + 4.5), color=BLUE,
               ha="center", arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8, shrinkB=4))
b.set(xlim=(0, 38), ylim=(0, 23), xlabel="cycles (thousands)", ylabel="crack length (mm)", xticks=[0, 9, 18, 27, 36], yticks=[0, 5, 10, 15, 20])
fig.tight_layout()
save(fig)
