"""Left: crank-rocker four-bar linkage to scale. Right: rocker angular velocity over one crank turn."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, GREEN, arrow, bare, save

a, b, c, d = 40.0, 120.0, 80.0, 100.0


def solve(th):
    A = a*np.exp(1j*th)
    f = abs(A - d)
    psi = np.angle(A - d) - np.arccos((f**2 + c**2 - b**2)/(2*f*c))
    B = d + c*np.exp(1j*psi)
    phi = np.angle(B - A)
    return A, B, phi, psi, a*np.sin(th - phi)/(c*np.sin(psi - phi))


if __name__ == "__main__":
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.6, 4.2), width_ratios=[1.35, 1])
    A, B, phi, psi, w = solve(np.radians(60))
    t = np.linspace(0, 2*np.pi, 50)
    ax.plot(a*np.cos(t), a*np.sin(t), color=INK, lw=0.8, ls=":")
    ps = np.unwrap([solve(x)[3] for x in t])
    p = np.linspace(ps.min(), ps.max(), 30)
    ax.plot(d + c*np.cos(p), c*np.sin(p), color=INK, lw=0.8, ls=":")
    ax.plot([0, d], [0, 0], color=INK, lw=2, ls="--")
    for u, v, col, lw in [(0, A, RED, 5), (A, B, BLUE, 3), (d, B, GREEN, 5)]:
        ax.plot([np.real(u), np.real(v)], [np.imag(u), np.imag(v)], color=col, lw=lw)
    for z in (0, A, B, d):
        ax.plot(np.real(z), np.imag(z), "o", mfc="white", mec=INK, ms=9, zorder=5)
    ax.text(-10, -13, "$O$", fontsize=14)
    ax.text(d + 4, -13, "$C$", fontsize=14)
    ax.text(A.real - 10, A.imag + 8, "$A$", fontsize=14)
    ax.text(B.real + 5, B.imag + 5, "$B$", fontsize=14)
    ax.text(2, 22, "$a$", fontsize=14)
    m = (A + B)/2
    ax.text(m.real - 8, m.imag + 9, "$b$", fontsize=14)
    m = (d + B)/2
    ax.text(m.real + 7, m.imag - 5, "$c$", fontsize=14)
    ax.text(50, -13, "$d$", fontsize=14)
    q = np.linspace(0, np.pi/3, 15)
    ax.plot(15*np.cos(q), 15*np.sin(q), color=INK, lw=1)
    ax.text(16, 7, r"$\theta$", fontsize=13)
    q = np.linspace(phi, psi, 15) + np.pi
    ax.plot(B.real + 17*np.cos(q), B.imag + 17*np.sin(q), color=INK, lw=1)
    q = q.mean()
    ax.text(B.real + 27*np.cos(q), B.imag + 27*np.sin(q), r"$\mu$", fontsize=13, ha="center", va="center")
    ax.set_xlim(-48, 165)
    ax.set_ylim(-46, 95)
    bare(ax)
    deg = np.linspace(0, 360, 73)
    bx.plot(deg, [solve(np.radians(x))[4] for x in deg], color=GREEN)
    bx.axhline(0, color=INK, lw=0.8)
    bx.plot(60, w, "o", color=INK, ms=6)
    bx.set_xticks([0, 60, 120, 180, 240, 300, 360])
    bx.set_xlim(0, 360)
    bx.set_xlabel(r"crank angle $\theta$ (degrees)")
    bx.set_ylabel(r"$\dot\psi/\dot\theta$")
    save(fig)
