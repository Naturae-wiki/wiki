"""Q-switching: the cycle of storage and release, and the pulse in detail.

Left: cavity losses, inversion and light during one cycle. The inversion follows its rate equation
under constant pumping; at the opening of the switch the losses drop below it. Right: the pulse
obtained by integrating the rate equations for an inversion four times the threshold, starting from
one photon in a cavity whose threshold inversion is 3.75e17 ions.
Used by content/optics/lasers/q-switching.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/optics/lasers/q-switched-pulse.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A"  # as in figures/naturae.py
W, H, YT, YB = 660, 320, 40, 260
R0, NTH = 4.0, 3.75e17           # initial inversion / threshold; threshold inversion


def poly(pts, color, dash="", w=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" stroke="{color}" '
            f'stroke-width="{w}"{d}/>')


def pulse(t_end, dt=0.002):
    """Midpoint integration; time in photon lifetimes, n and q in units of the threshold inversion."""
    n, q, t, res = R0, 1 / NTH, 0.0, []
    while t < t_end:
        res.append((t, n, q))
        qm, nm = q + 0.5 * dt * q * (n - 1), n - 0.5 * dt * q * n
        q, n, t = q + dt * qm * (nm - 1), n - dt * qm * nm, t + dt
    return res


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">',
       '<g fill="none">',
       f'<path d="M50 {YT}V{YB}H305M395 {YT}V{YB}H630" stroke="{INK}"/>']


# --- Left: one cycle, time in units of the lifetime of the upper level ---
def lx(t):
    return 50 + t / 2.7 * 255


def ly(v):
    return YB - v / 6 * (YB - YT)


T_OPEN = 2.0
top = R0 / (1 - exp(-T_OPEN))    # steady inversion that gives R0 at the opening
fill = [(lx(0.1 * i), ly(top * (1 - exp(-0.1 * i)))) for i in range(21)]
fill += [(lx(T_OPEN), ly(0.08))]
fill += [(lx(T_OPEN + 0.1 * i), ly(top - (top - 0.08) * exp(-0.1 * i))) for i in range(1, 8)]
out.append(poly(fill, BLUE, "7 4"))
out.append(poly([(lx(a), ly(b)) for a, b in ((0, 5.3), (2, 5.3), (2, 1), (2.15, 1), (2.15, 5.3), (2.7, 5.3))],
                INK, "2 3"))
out.append(f'<path d="M{lx(T_OPEN) + 2:.1f} {YB}V{ly(5):.1f}" stroke="{RED}" stroke-width="3"/>')
out.append(f'<path d="' + "".join(f"M{lx(t):.1f} {YB}v5" for t in (0, 1, 2)) + f'" stroke="{INK}"/>')


# --- Right: the pulse ---
def rx(t):
    return 395 + (t - 10) / 12 * 235


def ry(v):
    return YB - v / 4.4 * (YB - YT)


run = [p for p in pulse(22) if p[0] >= 10][::60]
out.append(f'<path d="M395 {ry(1):.1f}H630" stroke="{INK}" stroke-width=".8" stroke-dasharray="1 3"/>')
out.append(poly([(rx(t), ry(n)) for t, n, q in run], BLUE, "7 4"))
out.append(poly([(rx(t), ry(q)) for t, n, q in run], RED))
out.append('<path d="' + "".join(f"M{rx(t):.1f} {YB}v5" for t in range(10, 23, 4))
           + "".join(f"M395 {ry(v):.1f}h-5" for v in range(5)) + f'" stroke="{INK}"/></g>')
out.append('<g text-anchor="middle">')
T = [(178, 20, INK, "one cycle"), (512, 20, INK, "the pulse"),
     (178, 302, INK, "time / lifetime of the upper level"), (512, 302, INK, "time / photon lifetime"),
     (110, 58, INK, "cavity losses"), (170, 215, BLUE, "inversion"), (275, 150, RED, "light"),
     (515, 90, BLUE, "inversion"), (565, 165, RED, "photons"), (590, ry(1) - 7, INK, "threshold")]
T += [(round(lx(t), 1), 279, INK, t) for t in (0, 1, 2)] + [(round(rx(t), 1), 279, INK, t) for t in range(10, 23, 4)]
out += [f'<text x="{x}" y="{y:.0f}" fill="{c}">{t}</text>' for x, y, c, t in T]
out.append(f'<text transform="translate(358 150) rotate(-90)">number / threshold inversion</text>')
out.append('</g><g text-anchor="end">')
out += [f'<text x="386" y="{ry(v) + 4:.0f}">{v}</text>' for v in range(5)]
out.append("</g></svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
