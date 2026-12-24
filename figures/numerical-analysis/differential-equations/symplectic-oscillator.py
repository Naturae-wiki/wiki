"""Symplectic and ordinary integrators on the harmonic oscillator H = (p^2 + q^2) / 2.

Left: phase-space orbits of explicit and symplectic Euler with step 0.3, about one period.
Right: energy over 125 steps of 0.8 for leapfrog (bounded oscillation) and RK4 (steady loss).
Used by content/numerical-analysis/differential-equations/symplectic-integrators.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/numerical-analysis/differential-equations/symplectic-oscillator.py
"""
from math import cos, pi, sin
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"  # as in naturae.py
out = []


def it(s):
    """Italic, for symbols."""
    return f'<tspan font-style="italic">{s}</tspan>'


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def vtext(x, y, s):
    out.append(f'<text transform="translate({x} {y}) rotate(-90)" text-anchor="middle">{s}</text>')


def path(d, color=INK, width=1.0, dash=""):
    dash = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}/>')


def line(pts, color=INK, width=1.8, dash=""):
    path("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), color, width, dash)


def dot(kind, x, y, color, r=3.5):
    if kind == "circle":
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    elif kind == "square":
        out.append(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r}" height="{2 * r}" fill="{color}"/>')
    else:
        out.append(f'<path d="M{x:.1f} {y - r - 1:.1f}l{r + 1} {2 * r}h-{2 * r + 2}z" fill="{color}"/>')


def scale(a, b, pa, pb):
    """Linear map sending the data interval [a, b] to the pixels [pa, pb]."""
    return lambda v: pa + (v - a) / (b - a) * (pb - pa)


def num(v):
    return f"{v:g}".replace("-", "−")


def axes(X, Y, xr, yr, xt, yt):
    """Frame at the left and bottom of a plot, with numbered ticks."""
    path(f"M{X(xr[0]):.1f} {Y(yr[1]):.1f}V{Y(yr[0]):.1f}H{X(xr[1]):.1f}"
         + "".join(f"M{X(v):.1f} {Y(yr[0]):.1f}v4" for v in xt)
         + "".join(f"M{X(xr[0]):.1f} {Y(v):.1f}h-4" for v in yt))
    for v in xt:
        text(X(v), Y(yr[0]) + 17, num(v), "middle")
    for v in yt:
        text(X(xr[0]) - 7, Y(v) + 4, num(v), "end")


def save(w, h):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" stroke-linejoin="round">')
    Path(__file__).with_suffix(".svg").write_text("\n".join([svg, *out, "</svg>"]) + "\n", encoding="utf-8")


# Harmonic oscillator H = (p^2 + q^2) / 2, started at q = 1, p = 0.
# --- Left: phase portrait with h = 0.3 ---
cx, cy, u = 160, 146, 50.0
path(f"M36 {cy}H288M{cx} 266V28", INK, 0.8)
text(292, cy + 4, it("q"))
text(cx + 6, 34, it("p"))
line([(cx + u * cos(a * pi / 30), cy - u * sin(a * pi / 30)) for a in range(61)], INK, 1.2)
for symplectic, color, kind, dash in ((False, RED, "circle", "6 3"), (True, BLUE, "square", "")):
    q, p, pts = 1.0, 0.0, [(cx + u, cy)]
    for _ in range(21):
        force = -q
        q_old_p = p
        p += 0.3 * force
        q += 0.3 * (p if symplectic else q_old_p)
        pts.append((cx + u * q, cy - u * p))
    line(pts, color, 1.2, dash)
    for x, y in pts:
        dot(kind, x, y, color, 2.6)
text(30, 282, "explicit Euler (dashed, circles)", color=RED)
text(30, 298, "symplectic Euler (squares); circle: exact", color=BLUE)

# --- Right: energy over a long run, h = 0.8 ---
X, Y = scale(0, 100, 372, 640), scale(0.3, 0.52, 250, 34)
axes(X, Y, (0, 100), (0.3, 0.52), range(0, 101, 20), (0.3, 0.35, 0.4, 0.45, 0.5))
# Leapfrog conserves p^2 + (1 - h^2/4) q^2: every energy lies between these two bounds.
h, q, p, energies = 0.8, 1.0, 0.0, []
for n in range(126):
    energies.append((n * h, (p * p + q * q) / 2))
    p -= h / 2 * q
    q += h * p
    p -= h / 2 * q
line([(X(t), Y(e)) for t, e in energies], BLUE, 0.9)
q, p, pts = 1.0, 0.0, []
for n in range(126):
    if n % 5 == 0:
        pts.append((X(n * h), Y((p * p + q * q) / 2)))
    k = [(p, -q)]
    for c in (h / 2, h / 2, h):
        k.append((p + c * k[-1][1], -(q + c * k[-1][0])))
    q += h / 6 * (k[0][0] + 2 * k[1][0] + 2 * k[2][0] + k[3][0])
    p += h / 6 * (k[0][1] + 2 * k[1][1] + 2 * k[2][1] + k[3][1])
line(pts, RED, 2.2, "7 4")
text(X(100), Y(0.507), "leapfrog: bounded", "end", BLUE)
text(X(52), Y(0.36), "RK4: steady loss", "end", RED)
text(X(50), 288, f"time {it('t')}", "middle")
vtext(326, 142, f"energy {it('E')}")
save(660, 306)
