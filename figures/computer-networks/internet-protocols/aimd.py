"""Left: congestion window of one flow in units of packets, round by round, with slow start,
additive increase, halvings and one timeout. Right: two flows sharing 20 packets per round trip,
converging to equal shares under additive increase and multiplicative decrease.
Used by computer-networks/internet-protocols/congestion-control."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE


def one_flow(rounds=51, limit=24, timeout_round=36):
    """Window at the start of each round. A window above limit loses a packet (duplicate ACKs);
    in timeout_round all ACKs are lost."""
    w, thresh, out = 1, 16, []
    for r in range(rounds):
        out.append(w)
        if r == timeout_round:
            thresh, w = max(w // 2, 2), 1
        elif w > limit:
            thresh = w = w // 2
        elif w < thresh:
            w = min(2 * w, thresh)
        else:
            w += 1
    return out


def two_flows(a=2, b=14, limit=20, rounds=60):
    path = [(a, b)]
    for _ in range(rounds):
        a, b = (a / 2, b / 2) if a + b > limit else (a + 1, b + 1)
        path.append((a, b))
    return path


if __name__ == "__main__":
    d = Diagram(800, 380)
    w = one_flow()
    n = len(w) - 1
    at = d.axes(50, 310, 390, 240, [(r / n, r) for r in range(0, n + 1, 10)], [(v / 30, v) for v in range(0, 31, 5)],
                "round trips", "congestion window (packets)")
    d.line([at(r / n, v / 30) for r, v in enumerate(w)], color=BLUE, lw=2.2)
    d.line([at(0, 24 / 30), at(1, 24 / 30)], color=GREY, dash="5 4")
    d.text(at(1, 0)[0], at(0, 24 / 30)[1] - 26, "path full: 24", size=12, color=GREY, anchor="end")
    x, y = at(3 / n, 0.12); d.text(x + 14, y, "slow start", size=12, anchor="start")
    x, y = at(22 / n, 9 / 30); d.text(x, y, "+1 per round", size=12, anchor="start")
    x, y = at(14 / n, 12 / 30); d.text(x, y + 14, "halved", size=12)
    x, y = at(37 / n, 0); d.text(x - 8, y - 14, "timeout", size=12, color=RED, anchor="end")
    d.text(245, 20, "One flow", size=15, bold=True)

    p = two_flows()
    at = d.axes(530, 310, 240, 240, [(v / 20, v) for v in range(0, 21, 5)], [(v / 20, v) for v in range(0, 21, 5)],
                "window of flow A", "window of flow B")
    d.line([at(0, 0), at(1, 1)], color=GREEN, dash="6 4")
    d.line([at(0, 1), at(1, 0)], color=GREY, dash="2 3")
    d.line([at(a / 20, b / 20) for a, b in p], color=BLUE, lw=1.8)
    s = at(p[0][0] / 20, p[0][1] / 20); d.node(*s, r=5, fill=BLUE, stroke=BLUE)
    d.text(s[0] - 2, s[1] + 16, "start", size=12)
    d.text(*at(0.86, 0.93), "equal", size=12, color=GREEN, anchor="end")
    x, y = at(0.80, 0.20); d.text(x + 4, y - 8, "A + B = 20", size=12, color=GREY, anchor="start")
    d.text(650, 20, "Two flows", size=15, bold=True)
    d.save(__file__)
