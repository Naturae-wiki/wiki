"""Maximum error in the derivative of u(x) = exp(sin x) on a periodic grid of N points:
second- and fourth-order centred finite differences against the Fourier spectral derivative."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from naturae import plt, np, INK, RED, BLUE, save


def errors(n):
    x = 2 * np.pi * np.arange(n) / n
    h = 2 * np.pi / n
    u = np.exp(np.sin(x))
    exact = np.cos(x) * u
    fd2 = (np.roll(u, -1) - np.roll(u, 1)) / (2 * h)
    fd4 = (-np.roll(u, -2) + 8 * np.roll(u, -1) - 8 * np.roll(u, 1) + np.roll(u, 2)) / (12 * h)
    k = np.fft.fftfreq(n, 1 / n)
    k[n // 2] = 0                     # drop the unpaired Nyquist mode (n even)
    spec = np.real(np.fft.ifft(1j * k * np.fft.fft(u)))
    return [np.max(np.abs(d - exact)) for d in (fd2, fd4, spec)]


ns = np.arange(6, 66, 4)
e = np.array([errors(n) for n in ns])

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.semilogy(ns, e[:, 0], "-", color=INK, label="finite difference, 2nd order")
ax.semilogy(ns, e[:, 1], "--", color=RED, label="finite difference, 4th order")
ax.semilogy(ns, e[:, 2], "-.", color=BLUE, label="Fourier spectral")
ax.set_xlabel(r"grid points $N$")
ax.set_ylabel("maximum error")
ax.set_ylim(1e-16, 1)
ax.minorticks_off()
ax.set_xticks([10, 20, 30, 40, 50, 60])
ax.legend(loc="center right", fontsize=9)

fig.tight_layout()
save(fig)

# Keep the SVG small: drop the DOCTYPE line (the wiki checks reject it) and round coordinates.
out = Path(__file__).with_suffix(".svg")
svg = out.read_text()
start = svg.find("<!DOCTYPE")
if start >= 0:
    svg = svg[:start] + svg[svg.find(">", start) + 2:]
svg = re.sub(r"\b(\d{2,}\.\d{2})\d+", r"\1", svg)  # page coordinates only, not glyph scales
out.write_text(svg)
