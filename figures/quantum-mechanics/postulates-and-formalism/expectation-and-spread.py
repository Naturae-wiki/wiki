"""Mean, spread and outcomes of an observable with eigenvalues 0 and 5 meV.

Left: mean 5 sin^2(theta) and standard deviation 5 |sin(theta) cos(theta)| in the family of states
cos(theta)|e0> + sin(theta)|e5>; the spread vanishes only at the two eigenstates. Right: outcome
probabilities in the basis states |1> and |2> for the matrix H = [[1, -2i], [2i, 4]] meV.
Used by content/quantum-mechanics/postulates-and-formalism/observables-and-operators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/quantum-mechanics/postulates-and-formalism/expectation-and-spread.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H = 700, 310


def path(d, colour=INK, width=1.0, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}"{extra}/>'


def curve(pts, colour, width=2.0, dash=""):
    return path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), colour, width, dash)


def text(x, y, s, colour=INK, anchor="middle", size=12):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colour}" text-anchor="{anchor}" '
            f'font-size="{size}">{s}</text>')


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" stroke-linejoin="round">']

LO, HI = 0.0, 5.0                                # eigenvalues, meV
X0, X1, Y0, Y1 = 56, 340, 250, 50


def mean(a):
    return LO * cos(a) ** 2 + HI * sin(a) ** 2


def spread(a):
    return (HI - LO) * abs(sin(a) * cos(a))


def px(a):
    return X0 + a / pi * (X1 - X0)


def py(e):
    return Y0 - e / HI * (Y0 - Y1)


# --- left plot ---
out.append(path(f"M{X0} {Y1}V{Y0}H{X1}"))
out.append(path("".join(f"M{px(k * pi / 4):.1f} {Y0}v4" for k in range(5))
                + "".join(f"M{X0} {py(e):.1f}h-4" for e in range(6))))
for k in range(5):
    out.append(text(px(k * pi / 4), Y0 + 18, f"{45 * k}°"))
for e in range(6):
    out.append(text(X0 - 8, py(e) + 4, e, anchor="end"))
out.append(text((X0 + X1) / 2, Y0 + 40, "mixing angle θ"))
out.append(f'<text transform="translate(18 {(Y0 + Y1) / 2:.0f}) rotate(-90)" fill="{INK}" '
           f'text-anchor="middle">energy (meV)</text>')
grid = [i * pi / 60 for i in range(61)]
out.append(curve([(px(a), py(mean(a))) for a in grid], BLUE, 2.2))
out.append(curve([(px(a), py(spread(a))) for a in grid], RED, 2.0, "6 4"))
for a in (0, pi / 2, pi):
    out.append(f'<circle cx="{px(a):.1f}" cy="{py(mean(a)):.1f}" r="4.5" fill="{BLUE}"/>')
    out.append(f'<circle cx="{px(a):.1f}" cy="{Y0}" r="4" fill="white" stroke="{RED}" stroke-width="1.8"/>')
out.append(path("M62 20h28", BLUE, 2.2))
out.append(text(96, 24, "mean &lt;H&gt;", BLUE, "start"))
out.append(path("M190 20h28", RED, 2.0, "6 4"))
out.append(text(224, 24, "spread ΔH", RED, "start"))

# --- right: two histograms ---
PH = 150                                         # pixels for probability 1
for x0, name, probs in ((400, "state |1&gt;", (0.8, 0.2)), (560, "state |2&gt;", (0.2, 0.8))):
    def ex(e, x0=x0):
        return x0 + 14 + e * 17

    out.append(path(f"M{x0} {Y0}h115"))
    out.append(text(x0 + 57, 24, name))
    for e, p in zip((LO, HI), probs):
        out.append(f'<rect x="{ex(e) - 9:.1f}" y="{Y0 - PH * p:.1f}" width="18" height="{PH * p:.1f}" '
                   f'fill="{GREEN}"/>')
        out.append(text(ex(e), Y0 - PH * p - 6, p))
        out.append(text(ex(e), Y0 + 18, f"{e:g}"))
    m = LO * probs[0] + HI * probs[1]
    out.append(path(f"M{ex(m):.1f} {Y0}V70", BLUE, 1.8, "3 3"))
    out.append(text(ex(m), 62, f"mean {m:g}", BLUE))
    out.append(text(x0 + 57, Y0 + 40, "outcome (meV)"))

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
