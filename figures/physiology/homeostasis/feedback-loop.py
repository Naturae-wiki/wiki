"""A homeostatic feedback loop and how a regulated variable responds to a sustained disturbance.

Left: sensor, integrator (which compares with the set point) and effector acting back on the
regulated variable, with the example of core body temperature. Right: a simple first-order
model, tau dx/dt = d - x + u with u = -G x (negative feedback) or u = +G x (positive feedback),
for a step disturbance d = 1 switched on at t = 0. The deviation settles at d / (1 + G) with
negative feedback and at d / (1 - G) with positive feedback (G < 1). Loop gains are illustrative.
Used by content/physiology/homeostasis/homeostasis-and-feedback.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/physiology/homeostasis/feedback-loop.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 760, 330
# Right plot: time 0..5 tau, deviation 0..2.2
PX0, PX1, PY0, PY1 = 505, 735, 270, 40
T_MAX, X_MAX = 5.0, 2.2
CASES = [  # (label, signed loop gain s in u = s*G*x -> tau dx/dt = d - (1 - s) x, colour, dashes)
    ("no feedback", 0.0, INK, "6 4"),
    ("negative, G = 4", -4.0, BLUE, ""),
    ("positive, G = 0.5", 0.5, RED, "2 4"),
]


def tx(t):
    return round(PX0 + t / T_MAX * (PX1 - PX0))


def xy(x):
    return round(PY0 - x / X_MAX * (PY0 - PY1))


def response(t, s):
    """Deviation at time t (units of tau) after a unit step disturbance; s is the signed gain."""
    k = 1 - s  # relaxation rate in units of 1/tau
    return (1 - exp(-k * t)) / k


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round" stroke-linecap="round">',
       f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
       f'orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>']

# --- Left: block diagram ---
BOXES = [  # (x, y, w, h, title, example)
    (130, 30, 170, 50, "Sensor", "thermoreceptors"),
    (250, 140, 170, 56, "Integrator", "hypothalamus"),
    (115, 250, 200, 50, "Effector", "skin vessels, sweat glands, muscle"),
    (10, 140, 170, 56, "Regulated variable", "core temperature"),
]
for x, y, w, h, title, ex in BOXES:
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="white" stroke="{INK}" '
               f'stroke-width="1.6"/>')
    out.append(f'<text x="{x + w // 2}" y="{y + 21}" text-anchor="middle" font-weight="bold">{title}</text>')
    fs = 10 if len(ex) > 20 else 11
    out.append(f'<text x="{x + w // 2}" y="{y + 38}" text-anchor="middle" font-size="{fs}" '
               f'font-style="italic">{ex}</text>')
arrows = ["M95 140L150 82", "M290 82L325 138", "M325 198L285 248", "M150 250L95 198"]
for d in arrows:
    out.append(f'<path d="{d}" stroke="{INK}" stroke-width="1.6" fill="none" marker-end="url(#a)"/>')
out.append(f'<text x="335" y="110" font-size="11">signal</text>')
out.append(f'<text x="316" y="232" font-size="11">command</text>')
out.append(f'<text x="16" y="232" font-size="11">correction</text>')
out.append(f'<text x="40" y="110" font-size="11">change</text>')
# set point input
out.append(f'<path d="M405 236V200" stroke="{GREEN}" stroke-width="1.6" marker-end="url(#a)"/>')
out.append(f'<text x="405" y="252" fill="{GREEN}" font-size="11" text-anchor="middle">set point</text>')
out.append(f'<circle cx="215" cy="168" r="17" fill="none" stroke="{BLUE}" stroke-width="2"/>')
out.append(f'<text x="215" y="174" text-anchor="middle" font-size="18" fill="{BLUE}">−</text>')
out.append(f'<text x="215" y="206" text-anchor="middle" font-size="10" fill="{BLUE}">'
           f'opposes the change</text>')

# --- Right: response curves ---
ticks = "".join(f"M{tx(t)} {PY0}v4" for t in range(6)) + "".join(f"M{PX0} {xy(v)}h-4" for v in (0, 1, 2))
out.append(f'<path d="M{PX0} {PY1}V{PY0}H{PX1}{ticks}" fill="none" stroke="{INK}"/>')
out.append(f'<path d="M{PX0} {xy(1)}H{PX1}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="2 3"/>')
for label, s, color, dash in CASES:
    pts = " ".join(f"{tx(i / 20)},{xy(response(i / 20, s))}" for i in range(101))
    st = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.2"{st}/>')
for t in range(6):
    out.append(f'<text x="{tx(t)}" y="{PY0 + 17}" text-anchor="middle">{t}</text>')
for v in (0, 1, 2):
    out.append(f'<text x="{PX0 - 8}" y="{xy(v) + 4}" text-anchor="end">{v}</text>')
out.append(f'<text x="{(PX0 + PX1) // 2}" y="{PY0 + 38}" text-anchor="middle">time / τ</text>')
out.append(f'<text transform="translate({PX0 - 30} {(PY0 + PY1) // 2}) rotate(-90)" text-anchor="middle">'
           f'deviation / disturbance</text>')
out.append(f'<text x="{PX1}" y="{xy(1.9) - 6}" fill="{RED}" text-anchor="end">positive, G = 0.5 → 2</text>')
out.append(f'<text x="{PX1}" y="{xy(1.0) - 8}" text-anchor="end">no feedback → 1</text>')
out.append(f'<text x="{PX1}" y="{xy(0.2) - 8}" fill="{BLUE}" text-anchor="end">negative, G = 4 → 0.2</text>')
out.append(f'<text x="{(PX0 + PX1) // 2}" y="20" text-anchor="middle" font-weight="bold">'
           f'Response to a sustained disturbance</text>')
out.append("</svg>")

Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
