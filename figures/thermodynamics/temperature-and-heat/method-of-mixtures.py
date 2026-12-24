"""Temperature of the hot and the cold body against the heat passed between them.
Left: 0.200 kg of metal in 0.300 kg of water. Right: 50 g of ice in 200 g of water.
Used by content/thermodynamics/temperature-and-heat/calorimetry.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/thermodynamics/temperature-and-heat/method-of-mixtures.py
"""
from pathlib import Path

INK, RED, BLUE, GREEN, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#5B7F3A", "#B07A2A"
W, H = 660, 310
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="12" fill="{INK}" '
       f'stroke-linejoin="round">']


def text(x, y, s, anchor="start", color=INK, extra=""):
    out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}"{extra}>{s}</text>')


def path(d, color=INK, width=1.5, dash="", fill="none"):
    dashes = f' stroke-dasharray="{dash}"' if dash else ""
    out.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}"{dashes}/>')


def rect(x, y, w, h, fill, color="none", opacity=1):
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
               f'fill-opacity="{opacity}" stroke="{color}"/>')


C_W, L_F = 4.186, 334.0        # kJ/(kg K), kJ/kg
Y0, Y1 = 250, 50


def panel(x0, x1, q_max, t_max, q_step, t_step, title):
    """Draw the axes and return the two coordinate functions."""
    def px(q):
        return x0 + q / q_max * (x1 - x0)

    def py(t):
        return Y0 - t / t_max * (Y0 - Y1)

    path(f"M{x0} {Y1 - 8}V{Y0}H{x1}", INK, 1.2)
    for i in range(int(q_max / q_step) + 1):
        path(f"M{px(i * q_step):.1f} {Y0}v4", INK, 1.2)
        text(px(i * q_step), Y0 + 18, f"{i * q_step:g}", "middle")
    for i in range(int(t_max / t_step) + 1):
        path(f"M{x0} {py(i * t_step):.1f}h-4", INK, 1.2)
        text(x0 - 8, py(i * t_step) + 4, f"{i * t_step:g}", "end")
    text((x0 + x1) / 2, Y0 + 42, "heat passed from hot to cold (kJ)", "middle")
    text((x0 + x1) / 2, 18, title, "middle", INK, ' font-weight="bold"')
    return px, py


def line(px, py, pts, color, dash=""):
    path("M" + "L".join(f"{px(q):.1f} {py(t):.1f}" for q, t in pts), color, 2.4, dash)


def meeting(px, py, q, t):
    path(f"M{px(q):.1f} {py(t):.1f}V{Y0}", INK, 0.9, "1 3")
    out.append(f'<circle cx="{px(q):.1f}" cy="{py(t):.1f}" r="4.5" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')


# --- Left: metal of 418.6 J/(kg K) at 100 C, water at 20 C ---
px, py = panel(60, 318, 8, 100, 2, 20, "metal in water")
q_f = 0.300 * C_W * 5
line(px, py, [(0, 100), (q_f, 25)], RED)
line(px, py, [(0, 20), (q_f, 25)], BLUE, "7 4")
meeting(px, py, q_f, 25)
text(px(2.6), py(76), "metal cools", "start", RED)
text(px(0.5), py(9), "water warms", "start", BLUE)
text(px(q_f) + 8, py(31), "25 °C")
text(0, 0, "temperature (°C)", "middle", INK, ' transform="translate(18 150) rotate(-90)"')

# --- Right: ice at 0 C, water at 40 C ---
px, py = panel(390, 645, 25, 50, 5, 10, "ice in water")
q_melt = 0.050 * L_F
t_f = (0.200 * C_W * 40 - q_melt) / (0.250 * C_W)
q_f = 0.200 * C_W * (40 - t_f)
line(px, py, [(0, 40), (q_f, t_f)], RED)
line(px, py, [(0, 0), (q_melt, 0), (q_f, t_f)], BLUE, "7 4")
meeting(px, py, q_f, t_f)
text(px(7.5), py(34), "water cools", "start", RED)
text(px(8), py(3.5), "ice melts at 0 °C", "middle", BLUE)
text(px(18) - 4, py(9), "meltwater", "end", BLUE)
text(px(q_f) + 8, py(t_f) - 6, "16 °C")

out.append("</svg>")
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n", encoding="utf-8")
