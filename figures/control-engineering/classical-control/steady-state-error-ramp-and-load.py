import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save

# G = 2/(s(0.5s+1)(0.1s+1)); C = 1 (P) or 1 + 1/(5s) (PI). Error = num/den, partial fractions.
A0 = np.array([0.05, 0.6, 1, 0])          # s(0.5s+1)(0.1s+1)
P_DEN = np.polyadd(A0, [2])
PI_DEN = np.polyadd(np.polymul(A0, [5, 0]), [10, 2])


def inverse(num, den, t):
    """Inverse Laplace transform for simple poles."""
    return sum(np.polyval(num, r) / np.polyval(np.polyder(den), r) * np.exp(r * t) for r in np.roots(den)).real


t = np.linspace(0, 20, 140)
ramp = 0.5
load = 0.3
# Ramp: E = (0.5/s^2) A0/P_DEN = 0.5 (A0/s)/(s P_DEN);  PI: 0.5*5*(A0/s)/PI_DEN
e_p = inverse(ramp * A0[:-1], np.polymul(P_DEN, [1, 0]), t)
e_pi = inverse(ramp * 5 * A0[:-1], PI_DEN, t)
# Load step at the plant input: E = -(0.3/s) 2/P_DEN;  PI: -(0.3)*10/PI_DEN
d_p = inverse([-load * 2], np.polymul(P_DEN, [1, 0]), t)
d_pi = inverse([-load * 10], PI_DEN, t)

if __name__ == "__main__":
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.7), layout="constrained")
    for ax, p, pi, end, title in ((axs[0], e_p, e_pi, 0.25, "Ramp reference, 0.5 rad/s"),
                                  (axs[1], d_p, d_pi, -0.30, "Load step at the plant input")):
        ax.axhline(0, color=INK, lw=0.8)
        ax.axhline(end, color=INK, lw=0.8, ls=":")
        ax.plot(t, p, color=BLUE, label="P: one integrator")
        ax.plot(t, pi, color=RED, ls="--", label="PI: two integrators")
        ax.set(xlim=(0, 20), xlabel="$t$ (s)", ylabel="error $e$ (rad)", title=title, xticks=[0, 5, 10, 15, 20])
    axs[0].set(ylim=(-0.2, 0.5), yticks=[0, 0.25, 0.5])
    axs[1].set(ylim=(-0.5, 0.2), yticks=[-0.3, 0])
    axs[0].legend(loc="upper right", frameon=False)
    axs[1].legend(loc="upper right", frameon=False)
    save(fig)
