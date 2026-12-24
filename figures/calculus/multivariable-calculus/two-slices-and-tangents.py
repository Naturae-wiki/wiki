import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

def f(x, y):
    return x**3 * y**2 - 4 * x * y + y


fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3.7), sharey=True)
x = np.linspace(1, 2.6, 90)
y = np.linspace(0.3, 1.6, 90)
d = np.array([-0.45, 0.6])
a.plot(x, f(x, 1), color=BLUE)
a.plot(2 + d, 1 + 8 * d, "--", color=RED)
a.text(2.05, 6.3, "slope 8", color=RED, ha="right")
a.text(1.05, -1.0, "$f(x,1)$", color=BLUE)
a.set(xlabel="$x$", ylabel="$f$")
b.plot(y, f(2, y), color=BLUE)
b.plot(1 + d, 1 + 9 * d, "--", color=RED)
b.text(1.12, 6.3, "slope 9", color=RED, ha="right")
b.text(0.3, -0.7, "$f(2,y)$", color=BLUE)
b.set(xlabel="$y$")
a.plot(2, 1, "o", color=INK)
b.plot(1, 1, "o", color=INK)
fig.tight_layout()
save(fig)
