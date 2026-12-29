"""One vertical link followed by three joint controllers, and contact with a stiff wall."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, OCHRE, arrow, bare, save

I, G = 0.5, 4.0 * 9.81 * 0.25          # inertia kg m2, gravity torque at horizontal N m
KP, KD = 100.0, 20.0                    # 1/s2, 1/s


def ref(t, T=1.0):
    u, D = min(t / T, 1.0), np.pi / 2
    return (D * (10*u**3 - 15*u**4 + 6*u**5), D / T * 30*u**2*(1-u)**2, D / T**2 * 60*u*(1-u)*(1-2*u))


def link(law, dt=1e-3, tmax=2.0):
    q, w, out = 0.0, 0.0, []
    for n in range(int(tmax / dt) + 1):
        t = n * dt
        qd, wd, ad = ref(t)
        out.append((t, np.degrees(qd - q)))
        pd = KP * (qd - q) + KD * (wd - w)
        tau = {"pd": I * pd, "grav": I * pd + G * np.cos(q), "ct": I * (ad + pd) + G * np.cos(q),
               "ct20": 0.8 * (I * (ad + pd) + G * np.cos(q))}[law]
        w += dt * (tau - G * np.cos(q)) / I
        q += dt * w
    return np.array(out)


def wall(K, M=2.0, ke=1e5, v=0.1, xd=0.005, dt=2e-6, tmax=0.12):
    """Hand arrives at x = 0 with speed v; commanded position moves on at v and stops xd inside the wall."""
    B, x, u, out = 2 * np.sqrt(M * K), 0.0, v, []
    for n in range(int(tmax / dt) + 1):
        t = n * dt
        F = ke * max(x, 0.0)
        out.append((t * 1e3, F))
        r, rd = (v * t, v) if v * t < xd else (xd, 0.0)
        u += dt * (B * (rd - u) + K * (r - x) - F) / M
        x += dt * u
    return np.array(out)


if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.7))
    for law, c, ls, lab in (("pd", RED, ":", "PD"), ("grav", OCHRE, "--", "PD + gravity"),
                            ("ct20", BLUE, "-.", "model 20% low"), ("ct", INK, "-", "exact model")):
        s = link(law)
        print(law, "max", np.abs(s[:, 1]).max(), "t", s[np.abs(s[:, 1]).argmax(), 0], "end", s[-1, 1])
        a.plot(*s[::80].T, color=c, ls=ls, label=lab)
    a.set(xlabel="time (s)", ylabel="error (degrees)", xlim=(0, 2), ylim=(-5, 15), xticks=(0, 1, 2), yticks=(-5, 0, 5, 10, 15))
    a.legend(fontsize=9, loc="upper right")
    for K, c, ls, lab in ((5e4, RED, "--", "stiff"), (500.0, BLUE, "-", "compliant")):
        s = wall(K)
        print(K, "peak", s[:, 1].max(), "at ms", s[s[:, 1].argmax(), 0], "end", s[-1, 1])
        b.plot(*s[::600].T, color=c, ls=ls, label=lab)
    b.set(xlabel="time after touching (ms)", ylabel="contact force (N)", xlim=(0, 120), ylim=(0, 240), xticks=(0, 40, 80, 120), yticks=(0, 100, 200))
    b.legend(fontsize=9, loc="upper right")
    fig.tight_layout()
    save(fig)
