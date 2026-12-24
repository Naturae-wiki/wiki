"""The effective action in the case of a single integration variable q with weight exp(-S(q)).

gamma(phi) = J phi - ln Z(J), where J is chosen so that the mean of q is phi, and Z(0) = 1.
Left: S = q^2/2 + q^4/24, exact gamma and one-loop result after subtracting S. Right: two wells,
S = (q^2 - 4)^2/8, and the exact gamma, which is convex.
Used by content/quantum-field-theory/functional-integral/effective-action.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-field-theory/functional-integral/effective-action-one-variable.py
"""
from math import exp, log
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 680, 300
STEP = 0.02
QS = [i * STEP for i in range(-500, 501)]


def single(q):
    return q * q / 2 + q ** 4 / 24


def double(q):
    return (q * q - 4) ** 2 / 8


def one_loop(p):
    return single(p) + 0.5 * log(1 + p * p / 2)


def log_z_and_mean(S, J):
    e = [J * q - S(q) for q in QS]
    top = max(e)
    w = [exp(k - top) for k in e]
    return top + log(sum(w) * STEP), sum(q * k for q, k in zip(QS, w)) / sum(w)


def gamma(S, phi):
    lo, hi = -80.0, 80.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if log_z_and_mean(S, mid)[1] < phi else (lo, mid)
    return lo * phi - log_z_and_mean(S, lo)[0] + log_z_and_mean(S, 0.0)[0]


print("phi = 2: classical %.3f, one loop %.3f, exact %.3f" % (single(2), one_loop(2), gamma(single, 2)))

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" text-anchor="middle">']


def panel(x0, vmax, marks, title, curves):
    def x(p):
        return x0 + (p + 3) / 6 * 256

    def y(v):
        return 250 - v / vmax * 205

    ticks = "".join(f"M{x(k):.1f} 250v4" for k in range(-3, 4))
    ticks += "".join(f"M{x0} {y(k):.1f}h-4" for k in marks)
    out.append(f'<path d="M{x0} 40V250H{x0 + 256}{ticks}" fill="none" stroke="{INK}"/>')
    out.extend(f'<text x="{x(k):.1f}" y="267">{str(k).replace("-", "−")}</text>' for k in range(-3, 4))
    out.extend(f'<text x="{x0 - 8}" y="{y(k) + 4:.1f}" text-anchor="end">{k}</text>' for k in marks)
    out.append(f'<text x="{x0 + 128}" y="288">mean value φ</text><text x="{x0 + 128}" y="22">{title}</text>')
    for f, color, dash, width in curves:
        pts = " ".join(f"{x(p):.1f},{y(f(p)):.1f}" for p in (i / 10 - 3 for i in range(61)) if f(p) <= vmax)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{d}/>')


def key(x, y, color, dash, label):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="M{x} {y}h30" stroke="{color}" stroke-width="2.2"{d}/>'
               f'<text x="{x + 37}" y="{y + 4}" text-anchor="start" fill="{color}">{label}</text>')


panel(46, 1, (0, 0.25, 0.5, 0.75, 1), "one well: γ(φ) − S(φ)",
      [(lambda p: 0.0, INK, "7 4", 1.8), (lambda p: one_loop(p) - single(p), RED, "2 4", 2.6),
       (lambda p: gamma(single, p) - single(p), BLUE, "", 2)])
key(118, 58, INK, "7 4", "classical")
key(118, 78, RED, "2 4", "one loop")
key(118, 98, BLUE, "", "exact")
panel(400, 4, range(5), "two wells: S(φ) and γ(φ)", [(double, INK, "7 4", 1.8), (lambda p: gamma(double, p), BLUE, "", 2.2)])
key(476, 52, INK, "7 4", "classical")
key(476, 72, BLUE, "", "exact")
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
