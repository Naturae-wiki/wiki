"""RC and RL circuits with a two-way switch, and the exponential curves that both follow.

Left: the two circuits. In position 1 the battery drives the circuit, in position 2 the
capacitor or the coil is closed on the resistor alone.
Right: the rising curve 1 - exp(-t/tau) and the falling curve exp(-t/tau), with their
tangents at t = 0, which reach the final value exactly at t = tau.
Used by content/electromagnetism/circuits/rc-and-rl-circuits.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/electromagnetism/circuits/rc-and-rl-transients.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE = "#2b2724", "#8C3B2E", "#2F5D7C"  # as in figures/naturae.py
W, H = 660, 330


def text(x, y, s, color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}">{s}</text>'


def it(s, sub=""):
    low = f'<tspan font-size="10" dy="3">{sub}</tspan>' if sub else ""
    return f'<tspan font-style="italic">{s}</tspan>{low}'


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']


def circuit(top, kind):
    """Battery on the left, switch at the top, resistor, then a capacitor or a coil on the right."""
    bot, mid = top + 100, top + 50
    xb, x1, xp, xr = 40, 92, 128, 262      # battery, contacts, pole of the switch, right side
    d = [f"M{xb} {mid - 5}V{top}H{x1 - 3}", f"M{xb} {mid + 5}V{bot}H{xr}",      # battery wires
         f"M{xb - 14} {mid - 5}h28",                                             # long plate: +
         f"M{x1 + 14} {top + 33}V{bot}",                                         # contact 2 to the return wire
         f"M{xp + 3} {top}H158M206 {top}H{xr}",
         f"M158 {top - 8}h48v16h-48z"]
    if kind == "C":
        d += [f"M{xr} {top}V{mid - 5}M{xr} {mid + 5}V{bot}"]
        out.append(f'<path d="M{xr - 16} {mid - 5}h32M{xr - 16} {mid + 5}h32" stroke="{RED}" stroke-width="2.6"/>')
    else:
        coil = "".join("a7 7 0 0 1 0 14" for _ in range(4))
        d += [f"M{xr} {top}V{mid - 28}M{xr} {mid + 28}V{bot}"]
        out.append(f'<path d="M{xr} {mid - 28}{coil}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    out.append(f'<path d="{"".join(d)}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    out.append(f'<path d="M{xb - 7} {mid + 5}h14" stroke="{INK}" stroke-width="4"/>')
    out.append(f'<path d="M{xp} {top}L{x1 + 2} {top - 3}" stroke="{INK}" stroke-width="2.4"/>')
    for x, y in ((x1, top), (x1 + 14, top + 30), (xp, top)):
        out.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
    out.append(text(x1, top - 10, "1"))
    out.append(text(x1 + 25, top + 38, "2"))
    out.append(text(xb + 20, mid + 5, "emf", anchor="start"))
    out.append(text(182, top + 24, it("R")))
    out.append(f'<path d="M212 {top - 10}h26m-7 -4l7 4l-7 4" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    out.append(text(248, top - 6, it("I")))
    if kind == "C":
        out.append(text(xr + 22, mid - 10, "+" + it("Q"), RED, "start"))
        out.append(text(xr + 22, mid + 20, "−" + it("Q"), RED, "start"))
        out.append(text(xr - 34, mid + 5, it("C"), RED))
        out.append(text(172, bot + 20, "RC: τ = RC"))
    else:
        out.append(text(xr + 16, mid + 5, it("L"), BLUE, "start"))
        out.append(text(172, bot + 20, "RL: τ = L/R"))


circuit(32, "C")
circuit(196, "L")

# --- Right: universal curves ---
X0, X1, YB, YT = 372, 644, 280, 24
TMAX = 5.0


def px(t):
    return X0 + t / TMAX * (X1 - X0)


def py(v):
    return YB - v / 1.08 * (YB - YT)


def curve(f, color, dash=""):
    pts = " ".join(f"{px(i / 10):.1f},{py(f(i / 10)):.1f}" for i in range(51))
    style = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.4"{style}/>')


out.append(f'<path d="M{X0} {YT}V{YB}H{X1}' + "".join(f"M{px(t):.1f} {YB}v4" for t in range(6))
           + "".join(f"M{X0} {py(v):.1f}h-4" for v in (0, 0.5, 1)) + f'" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{X0} {py(1):.1f}H{X1}M{px(1):.1f} {py(1):.1f}V{YB}" stroke="{INK}" stroke-dasharray="2 4"/>')
out.append(f'<path d="M{X0} {py(0):.1f}L{px(1):.1f} {py(1):.1f}M{X0} {py(1):.1f}L{px(1):.1f} {py(0):.1f}" '
           f'stroke="{INK}" stroke-width="1.1"/>')
curve(lambda t: 1 - exp(-t), RED)
curve(lambda t: exp(-t), BLUE, "8 4")
for v, color in ((1 - exp(-1), RED), (exp(-1), BLUE)):
    out.append(f'<circle cx="{px(1):.1f}" cy="{py(v):.1f}" r="4.5" fill="{color}"/>')
    out.append(text(px(1) + 10, py(v) + (13 if v > 0.5 else -3), f"{100 * v:.1f}%", color, "start"))
out.append(text(px(2.35), py(0.80), "growth: 1 − e" + '<tspan font-size="10" dy="-5">−t/τ</tspan>', RED, "start"))
out.append(text(px(2.35), py(0.17), "decay: e" + '<tspan font-size="10" dy="-5">−t/τ</tspan>', BLUE, "start"))
for t in range(6):
    out.append(text(px(t), YB + 18, str(t)))
for v in ("0", "0.5", "1"):
    out.append(text(X0 - 8, py(float(v)) + 4.5, v, anchor="end"))
out.append(text((X0 + X1) / 2, YB + 40, "time, t / τ"))
out.append(f'<text transform="translate(332 {(YB + YT) / 2}) rotate(-90)" text-anchor="middle">'
           'fraction of the full value</text>')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
