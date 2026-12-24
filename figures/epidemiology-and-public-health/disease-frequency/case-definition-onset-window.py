"""Applying the page's illustrative case definition to seven conference attendees.

Definition: an attendee with vomiting, or three or more loose stools in 24 hours, with onset
between 6 and 72 hours after the dinner. Each attendee (invented, for illustration) has an
onset time and symptoms; the script applies the definition, marks cases with filled circles and
non-cases with open circles, and writes the reason beside each row.
Used by content/epidemiology-and-public-health/disease-frequency/case-definition.md.

Writes a small hand-built SVG (no matplotlib) next to this script.
Run: python figures/epidemiology-and-public-health/disease-frequency/case-definition-onset-window.py
"""
from pathlib import Path

INK, RED, BLUE, OCHRE = "#2b2724", "#8C3B2E", "#2F5D7C", "#B07A2A"
W, H = 680, 330
WINDOW = (6, 72)                     # hours after the dinner
T_MAX = 96
# name, onset (hours after dinner), vomiting, loose stools in 24 h
PEOPLE = [("A", 4, True, 0), ("B", 10, True, 0), ("C", 18, False, 4), ("D", 26, False, 2),
          ("E", 40, False, 3), ("F", 60, True, 1), ("G", 80, False, 5)]


def classify(onset, vomit, stools):
    """Return (is_case, reason) under the definition."""
    if not (vomit or stools >= 3):
        return False, "below symptom criterion"
    if not WINDOW[0] <= onset <= WINDOW[1]:
        return False, "onset too early" if onset < WINDOW[0] else "onset too late"
    return True, "case"


X0, X1, Y_TOP, ROW = 50, 390, 50, 32


def px(t):
    return round(X0 + t / T_MAX * (X1 - X0))


y_axis = Y_TOP + ROW * len(PEOPLE)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="DejaVu Sans, Verdana, sans-serif" font-size="13" fill="{INK}">']
out.append(f'<rect x="{px(WINDOW[0])}" y="{Y_TOP - 22}" width="{px(WINDOW[1]) - px(WINDOW[0])}" '
           f'height="{y_axis - Y_TOP + 22}" fill="{OCHRE}" fill-opacity="0.18"/>')
for t in WINDOW:
    out.append(f'<path d="M{px(t)} {Y_TOP - 22}V{y_axis}" stroke="{OCHRE}" stroke-width="2" '
               f'stroke-dasharray="6 4"/>')
out.append(f'<text x="{(px(WINDOW[0]) + px(WINDOW[1])) // 2}" y="{Y_TOP - 28}" '
           f'text-anchor="middle">onset window: {WINDOW[0]} to {WINDOW[1]} h after the dinner</text>')
out.append(f'<path d="M{X0} {y_axis}H{X1}" stroke="{INK}"/>')
for t in range(0, T_MAX + 1, 24):
    out.append(f'<path d="M{px(t)} {y_axis}v5" stroke="{INK}"/>')
    out.append(f'<text x="{px(t)}" y="{y_axis + 20}" text-anchor="middle">{t}</text>')
out.append(f'<text x="{(X0 + X1) // 2}" y="{y_axis + 40}" text-anchor="middle">'
           f'hours from the dinner to onset of symptoms</text>')
n_cases = 0
for i, (name, onset, vomit, stools) in enumerate(PEOPLE):
    y = Y_TOP + i * ROW + ROW // 2
    case, reason = classify(onset, vomit, stools)
    n_cases += case
    sym = "vomiting" if vomit else f"{stools} loose stools"
    out.append(f'<text x="{X0 - 12}" y="{y + 5}" text-anchor="end" font-weight="bold">{name}</text>')
    out.append(f'<path d="M{X0} {y}H{X1}" stroke="{INK}" stroke-opacity="0.15"/>')
    if case:
        out.append(f'<circle cx="{px(onset)}" cy="{y}" r="7" fill="{RED}"/>')
    else:
        out.append(f'<circle cx="{px(onset)}" cy="{y}" r="7" fill="#ffffff" stroke="{BLUE}" '
                   f'stroke-width="2"/>')
    out.append(f'<text x="{X1 + 14}" y="{y + 5}">{sym}: '
               f'<tspan font-weight="{"bold" if case else "normal"}">{reason}</tspan></text>')
out.append(f'<text x="{X1 + 14}" y="{y_axis + 40}" font-weight="bold">{n_cases} of {len(PEOPLE)} meet '
           f'the definition</text>')
out.append('</svg>')
Path(__file__).with_suffix(".svg").write_text("\n".join(out) + "\n")
