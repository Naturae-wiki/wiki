"""Left: B-V of a toy galaxy that forms stars at a constant rate for 8 Gyr, after which the rate falls
as exp(-t/tau). Right: colour distribution of a toy sample aged 13 Gyr, 40 percent never quenched and
60 percent quenched (tau = 0.3 Gyr) at times spread evenly between 2 and 13 Gyr, with a 0.03 mag blur.
Same toy stellar population as the page stellar-population-synthesis.
Used by extragalactic-astronomy/galaxy-types/red-sequence-and-blue-cloud."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, GREEN, save


def band(T, lam):
    x = 1.4388e-2 / (lam * T)
    return 1 / (np.expm1(x) * T**4)


def ssp(t):
    m = np.geomspace(0.1, min(100, (t / 10) ** -0.4), 2000)
    phi = m**-2.35 * 0.35 / (0.1**-0.35 - 100**-0.35)
    giants = phi[-1] * 0.4 * m[-1] / t * 25
    return [(np.trapezoid(phi * m**3.5 * band(5772 * m**0.475, lam), m)
             + giants * band(4300, lam)) / band(5772, lam) for lam in (440e-9, 550e-9)]


A = np.geomspace(1e-3, 14, 1200)
S = np.array([ssp(a) for a in A])


def colour(t, tq, tau):
    k = A <= t
    a, s = A[k], S[k]
    w = np.exp(-np.clip(t - a - tq, 0, None) / tau)
    b, v = np.trapezoid(w[:, None] * s, a, axis=0) + w[0] * s[0] * 1e-3
    return 0.65 - 2.5 * np.log10(b / v)


def sample():
    c = np.array([colour(13, tq, 0.3) for tq in np.linspace(2, 13, 600)])
    grid = np.linspace(0.45, 1.09, 65)
    blur = lambda x: np.exp(-((grid - x) / 0.03) ** 2 / 2) / (0.03 * np.sqrt(2 * np.pi))
    return c, grid, 0.4 * blur(colour(13, 99, 0.3)) + 0.6 * np.mean([blur(x) for x in c], axis=0)


if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.2, 4), sharey=True, width_ratios=[1.7, 1])
    for ax in (a, b):
        ax.axhspan(0.70, 0.80, color=GREEN, alpha=0.18, lw=0)
    d = np.r_[-1, np.linspace(0, 5, 26)]
    for tau, c, ls, name in ((0.01, RED, "-", "abrupt"), (1, OCHRE, "--", "τ = 1 Gyr"), (3, BLUE, ":", "τ = 3 Gyr")):
        y = [colour(8 + x, 8, tau) for x in d]
        a.plot(d, y, color=c, ls=ls)
        a.text(5.08, y[-1] + {0.01: 0.014, 1: -0.014, 3: -0.02}[tau], name, color=c, va="center", fontsize=11)
    a.set_xlim(-1, 6.4)
    a.set_ylim(0.45, 1.1)
    a.set_xticks([0, 1, 2, 3, 4, 5])
    a.set_yticks([0.6, 0.8, 1.0])
    a.set_xlabel("time since decline began (Gyr)")
    a.set_ylabel("B − V (mag)")
    a.text(-0.9, 0.75, "green\nvalley", va="center", color=INK, fontsize=11)
    c, grid, n = sample()
    b.plot(n, grid, color=INK)
    b.set_xlim(0, None)
    b.set_xticks([])
    b.set_xlabel("number of galaxies")
    b.text(n.max() * 0.13, 0.965, "red\nsequence", color=RED, fontsize=11, va="center")
    b.text(n.max() * 0.5, 0.52, "blue cloud", color=BLUE, fontsize=11, va="center")
    fig.tight_layout(w_pad=1.5)
    save(fig)
