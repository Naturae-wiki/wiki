"""Two ways in which a laminar flow loses its stability, from amplitude equations.

Left: dA/dt = r A - A^3 (supercritical): the amplitude of the disturbance grows gradually from
zero when r > 0. Right: dA/dt = r A + A^3 - A^5 (subcritical): between r = -1/4 and r = 0 the
undisturbed flow and a state of finite amplitude are both stable, separated by a threshold.
Arrows show the sense in which the amplitude changes, from the sign of dA/dt.
Used by content/fluid-dynamics/instabilities-and-turbulence/transition-to-turbulence.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
"""
from math import sqrt
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 320
YB, YT, AMAX = 250, 50, 1.25


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.0f}" y="{y:.0f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def py(a):
    return YB - a / AMAX * (YB - YT)


def poly(pts, color, w=2.6, dash=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{p}" stroke="{color}" stroke-width="{w}"{d}/>'


def varrow(x, a0, a1):
    y0, y1 = py(a0), py(a1)
    d = 1 if y1 > y0 else -1
    return (f'<path d="M{x:.1f} {y0:.1f}V{y1 - 6 * d:.1f}" stroke="{INK}"/>'
            f'<polygon points="{x:.1f},{y1:.1f} {x - 3.5:.1f},{y1 - 8 * d:.1f} {x + 3.5:.1f},{y1 - 8 * d:.1f}" '
            f'fill="{INK}"/>')


def flow(x, r, rate, roots):
    """Arrows between consecutive steady amplitudes, pointing as dA/dt says."""
    s, edges = "", roots + [1.2]
    for lo, hi in zip(edges, edges[1:]):
        if hi - lo < .19:
            continue
        a, b = lo + .05, hi - .05
        s += varrow(x, a, b) if rate(r, (lo + hi) / 2) > 0 else varrow(x, b, a)
    return s


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="none">']

for x0, x1, rmin, rmax, title in ((40, 316, -.5, 1.0, "Gradual onset (supercritical)"),
                                  (376, 652, -.5, .25, "Sudden onset (subcritical)")):
    def px(r, x0=x0, x1=x1, rmin=rmin, rmax=rmax):
        return x0 + (r - rmin) / (rmax - rmin) * (x1 - x0)

    out.append(text((x0 + x1) / 2, 22, title))
    out.append(f'<path d="M{x0} {YT - 8}V{YB}H{x1}" stroke="{INK}"/>')
    out.append(f'<text transform="translate({x0 - 12} {(YB + YT) / 2:.0f}) rotate(-90)" fill="{INK}" '
               f'text-anchor="middle">amplitude of disturbance</text>')
    out.append(f'<path d="M{px(0):.1f} {YB}v5" stroke="{INK}"/>' + text(px(0), YB + 20, "r = 0"))
    out.append(text((x0 + x1) / 2, YB + 42, "control parameter r (grows with Re)"))
    out.append(poly([(x0, YB), (px(0), YB)], BLUE, 4) + poly([(px(0), YB), (x1, YB)], RED, 3, "6 4"))
    if rmax == 1.0:
        def rate(r, a):
            return r * a - a ** 3
        out.append(poly([(px((i / 30) ** 2), py(i / 30)) for i in range(31)], BLUE))
        for r in (-.3, .3, .75):
            out.append(flow(px(r), r, rate, [0] + ([sqrt(r)] if r > 0 else [])))
        out.append(text(px(.53), py(.45), "new flow", BLUE))
    else:
        def rate(r, a):
            return r * a + a ** 3 - a ** 5
        up = [.5 * (1 - (1 - i / 30) ** 2) for i in range(31)]
        out.append(poly([(px(q * q - .25), py(sqrt(.5 + q))) for q in [i / 20 * sqrt(.5) for i in range(21)]], BLUE))
        out.append(poly([(px(q * q - .25), py(sqrt(.5 - q))) for q in up], RED, 2.4, "6 4"))
        for r in (-.45, -.1, .13):
            q = sqrt(.25 + r) if r > -.25 else None
            roots = [0] + ([] if q is None else [sqrt(.5 + q)] if r > 0 else [sqrt(.5 - q), sqrt(.5 + q)])
            out.append(flow(px(r), r, rate, roots))
        out.append(text(px(.11), py(1.17), "turbulent", BLUE, "end"))
        out.append(text(px(-.225), py(.42), "threshold", RED, "end"))
out.append(f'<path d="M150 311h30" stroke="{BLUE}" stroke-width="3"/>' + text(188, 316, "stable", INK, "start"))
out.append(f'<path d="M360 311h30" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>'
           + text(398, 316, "unstable", INK, "start"))
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
