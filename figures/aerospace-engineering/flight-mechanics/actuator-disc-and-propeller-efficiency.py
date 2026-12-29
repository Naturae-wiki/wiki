import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, OCHRE, arrow, bare, save

# Two-blade propeller, blade element and momentum theory with swirl, no tip loss.
B, CD_, XH = 2, 0.075, 0.2          # blades, chord/diameter, hub radius ratio


def polar(al):
    cl = 5.7 * al
    k = 1.3
    s = k * np.tanh(cl / k)
    return s, 0.010 + 0.010 * s**2 + 0.9 * (cl - s)**2 / 4


def prop(J, b75, n=17):
    """Return CT, CP for advance ratio J and blade angle b75 (rad) at 75 % radius; constant geometric pitch."""
    x = XH + (1 - XH) * (np.arange(n) + 0.5) / n
    beta = np.arctan(np.tan(b75) * 0.75 / x)
    sig = 2 * B * CD_ / (np.pi * x)
    lam = J / (np.pi * x)

    def parts(p):
        cl, cd = polar(beta - p)
        cn, ct = cl * np.cos(p) - cd * np.sin(p), cl * np.sin(p) + cd * np.cos(p)
        return cn, ct, sig * cn / (4 * np.sin(p)**2), sig * ct / (4 * np.sin(p) * np.cos(p))
    lo, hi = np.full(n, 1e-3), np.full(n, np.pi / 2 - 1e-3)
    for _ in range(50):
        m = (lo + hi) / 2
        cn, ct, k, kp = parts(m)
        r = np.sin(m) * (1 - k) - lam * np.cos(m) * (1 + kp)
        lo, hi = np.where(r < 0, m, lo), np.where(r < 0, hi, m)
    cn, ct, k, kp = parts(m)
    w2 = (np.pi * x / (1 + kp) / np.cos(m))**2          # (W/(nD))^2, rotation slowed by swirl
    dx = (1 - XH) / n / 2
    return (0.5 * w2 * B * CD_ * cn * dx).sum(), (0.5 * w2 * B * CD_ * ct * np.pi * x * dx).sum()


def curve(b75, js):
    out = np.array([prop(j, b75) for j in js])
    return out[:, 0], out[:, 1]


if __name__ == "__main__":
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.7), layout="constrained")
    # stream tube for V=1, w=0.25: radius ~ speed**-0.5
    z = np.linspace(-2, 2, 25)
    u = 1 + 0.25 * (1 + z / np.sqrt(1 + z**2))
    r = np.sqrt(1.25 / u)
    for s in (1, -1):
        a.plot(z, s * r, color=BLUE, lw=1.6)
    a.plot([0, 0], [-1, 1], color=INK, lw=3.5)
    for x0, sp, lab in [(-2.0, 1.0, r"$V$"), (0.08, 1.25, r"$V+w$"), (1.6, 1.5, r"$V+2w$")]:
        arrow(a, (x0, 0), (0.6 * sp, 0), RED)
        a.text(x0 + 0.3 * sp, 0.12, lab, color=RED, ha="center", va="bottom")
    a.text(-0.1, -0.45, r"$p_1$", ha="right")
    a.text(0.1, -0.45, r"$p_1+\Delta p$", ha="left")
    a.text(0, 1.1, "disc, area $A$", ha="center", va="bottom")
    a.text(-2.0, -1.45, "stream tube", color=BLUE, ha="left")
    a.set(xlim=(-2.1, 2.6), ylim=(-1.6, 1.5))
    bare(a)
    for deg, c, ls, jm in [(15, INK, "-", 0.6258), (25, BLUE, "--", 1.0889), (35, RED, "-.", 1.6314)]:
        js = jm - (jm - 0.05) * np.linspace(1, 0, 34)**2
        t, p = curve(np.radians(deg), js)
        e = js * t / p
        ok = (t > 0) & (e > 0)
        b.plot(js[ok], e[ok], color=c, ls=ls)
        i = np.argmax(np.where(ok, e, 0))
        b.text(js[i], e[i] + 0.025, rf"${deg}^\circ$", color=c, ha="center")
    b.set(xlabel=r"advance ratio $J=V/(nD)$", ylabel=r"efficiency $\eta$", xlim=(0, 1.9), ylim=(0, 1), xticks=[0, 0.5, 1, 1.5], yticks=[0, 0.5, 1])
    save(fig)
