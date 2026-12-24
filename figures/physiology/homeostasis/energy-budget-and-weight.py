"""Where daily energy goes, and how body mass settles after a lasting change in intake.

Left: approximate shares of total daily energy expenditure (basal 70, activity 20, digestion 10 %)
and of basal expenditure by organ (liver 27, brain 19, skeletal muscle 18, kidneys 10, heart 7,
other 19 %). Right: one-compartment model rho dm/dt = dI - k m, with k = 100 kJ/(kg day),
rho = 0.75 * 39.5 + 0.25 * 7.6 MJ/kg and dI = +500 kJ/day (solid), against the static rule
m = dI t / rho (dashed), in which expenditure never responds.
Used by content/physiology/homeostasis/energy-balance-and-metabolic-rate.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/physiology/homeostasis/energy-budget-and-weight.py
"""
from math import exp
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 680, 350
K, DI = 100.0, 500.0                              # kJ/(kg day), kJ/day
RHO = (0.75 * 39.5 + 0.25 * 7.6) * 1000           # kJ/kg
TAU = RHO / K                                     # days
TOP, BOT = 60, 300
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}">']


def text(x, y, s, anchor="middle", extra=""):
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}"{extra}>{s}</text>')


def stack(x, w, parts, side):
    y = BOT
    for name, pct, col in parts:
        h = round(pct / 100 * (BOT - TOP))
        y -= h
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" '
                   f'fill-opacity=".3" stroke="{INK}"/>')
        text(x + w // 2, y + h // 2 + 4, f"{pct} %")
        text(x + w + 6, y + h // 2 + 4, name, "start", ' font-size="11"')


text(75, 30, "whole day", extra=' font-weight="bold"')
text(230, 30, "basal part, by organ", extra=' font-weight="bold"')
stack(20, 46, [("basal", 70, BLUE), ("activity", 20, GREEN), ("digestion", 10, OCHRE)], 1)
stack(180, 46, [("liver", 27, RED), ("brain", 19, BLUE), ("muscle", 18, GREEN),
                ("kidneys", 10, OCHRE), ("heart", 7, RED), ("other", 19, "#999999")], 1)
b = BOT - round(.7 * (BOT - TOP))
out.append(f'<path d="M116 {b + 78}L178 {TOP}M116 {b + 90}L178 {BOT}" stroke="{INK}" stroke-dasharray="3 3"/>')

X0, X1 = 385, 660
YM, MM = 5, 7.0                                   # years, kg
def px(yr): return round(X0 + yr / YM * (X1 - X0))
def py(m): return round(BOT - m / MM * (BOT - TOP))


out.append(f'<g fill="none" stroke="{INK}"><path d="M{X0} {TOP}V{BOT}H{X1}"/><path d="'
           + "".join(f"M{px(i)} {BOT}v4" for i in range(6))
           + "".join(f"M{X0} {py(i)}h-4" for i in range(8)) + '"/>')
out.append(f'<path d="M{X0} {py(DI / K)}H{X1}" stroke-dasharray="2 4"/>')
pts = " ".join(f"{px(t / 5)},{py(DI / K * (1 - exp(-t / 5 * 365 / TAU)))}" for t in range(26))
out.append(f'<polyline points="{pts}" stroke="{BLUE}" stroke-width="2.5"/>')
tm = MM * RHO / DI / 365
out.append(f'<path d="M{px(0)} {py(0)}L{px(tm)} {py(MM)}" stroke="{RED}" stroke-width="2" stroke-dasharray="7 4"/></g>')
for i in range(6):
    text(px(i), BOT + 18, i)
for i in range(8):
    text(X0 - 8, py(i) + 4, i, "end")
text((X0 + X1) // 2, BOT + 38, "years after the change in intake")
out.append(f'<text transform="translate(356 {(TOP + BOT) // 2}) rotate(-90)" text-anchor="middle">change in body mass / kg</text>')
text(520, 30, "intake raised by 500 kJ/day", extra=' font-weight="bold"')
text(px(tm) + 10, py(6.3), "static rule: no limit", "start", f' fill="{RED}"')
text(px(2.4), py(3.7), "model: settles at 5 kg", "start", f' fill="{BLUE}"')
out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
