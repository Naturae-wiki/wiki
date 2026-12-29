import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

C = np.array([[1, 3], [1, -3], [-1, 0]], float)
f = lambda x: np.exp(C @ x - 0.1).sum()
grad = lambda x: C.T @ np.exp(C @ x - 0.1)
hess = lambda x: C.T @ np.diag(np.exp(C @ x - 0.1)) @ C
best = f(np.array([-np.log(2) / 2, 0]))


def run(kind, steps=30):
    x, G, gaps = np.array([-1.0, 0.7]), np.eye(2), []
    for _ in range(steps):
        gaps.append(f(x) - best)
        if gaps[-1] < 1e-12:
            break
        g = grad(x)
        p = -np.linalg.solve(hess(x), g) if kind == "newton" else -G @ g
        a = 1.0
        while f(x + a * p) > f(x) + 1e-4 * a * g @ p:
            a /= 2
        s, y = a * p, grad(x + a * p) - g
        if kind == "bfgs":
            V = np.eye(2) - np.outer(s, y) / (y @ s)
            G = V @ G @ V.T + np.outer(s, s) / (y @ s)
        x = x + s
    return np.array(gaps)


fig, ax = plt.subplots()
for kind, col, mk, name in (("gradient", BLUE, "o", "gradient descent"), ("bfgs", GREEN, "s", "BFGS"),
                            ("newton", RED, "D", "Newton")):
    v = run(kind)
    v = v[v > 1e-13]
    print(kind, len(v), v)
    ax.semilogy(range(len(v)), v, color=col, marker=mk, ms=4, lw=1.5, label=name)
ax.set_xlabel("iteration")
ax.set_ylabel("$f(x_k) - f(x^*)$")
ax.legend(frameon=False)
save(fig)
