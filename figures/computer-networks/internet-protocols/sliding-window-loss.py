"""Time-sequence diagrams of go-back-N and selective repeat with the second data packet
after 0 and 1 (number 2) lost once. Simulated, not typed.
Used by computer-networks/internet-protocols/reliable-data-transfer."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, INK, RED, BLUE, GREEN, OCHRE, GREY, PALE

T, PROP, TIMEOUT, W, N, LOST = 8, 20, 70, 4, 6, 2  # ms, ms, ms, window, packets, lost packet


def simulate(selective):
    """Returns data copies (number, start, arrival or None, accepted) and ACKs (number, sent, back)."""
    data, acks, acked, stored = [], [], set(), set()
    base, nxt, expected, free, lost = 0, 0, 0, 0, False
    timer, queue, events = {}, [], []  # events: (time, order, kind, number)
    t = 0
    while base < N:
        for ev in sorted(e for e in events if e[0] == t):
            events.remove(ev)
            if ev[1] == "data":
                k = data[ev[2]][0]
                ok = k == expected or (selective and k > expected)
                data[ev[2]][3] = ok
                if ok:
                    stored.add(k)
                    while expected in stored:
                        expected += 1
                a = k if selective else expected - 1
                acks.append((a, t, t + PROP)); events.append((t + PROP, "ack", a))
            else:
                acked |= {ev[2]} if selective else set(range(ev[2] + 1))
                while base in acked:
                    base += 1
        late = [k for k in range(base, nxt) if k not in acked and k not in queue and timer[k] == t]
        if late:
            queue = late if selective else list(range(base, nxt))
            for k in queue:
                timer[k] = None
        while nxt < min(base + W, N):
            queue.append(nxt); nxt += 1
        if queue and free <= t:
            k = queue.pop(0); free = t + T; timer[k] = free + TIMEOUT
            if k == LOST and not lost:
                lost = True; data.append([k, t, None, False])
            else:
                data.append([k, t, free + PROP, None]); events.append((free + PROP, "data", len(data) - 1))
        if events and any(e[0] == t for e in events) or (queue and free <= t):
            continue
        t += 1
    return data, acks, acks[-1][2]


if __name__ == "__main__":
    d = Diagram(760, 640)
    S, Y0 = 3.1, 78
    for x0, name, sel in ((60, "Go-back-N", False), (440, "Selective repeat", True)):
        data, acks, end = simulate(sel)
        print(name, len(data), "copies, done at", end, data, acks)
        xs, xr = x0 + 20, x0 + 230
        y = lambda t: Y0 + S * t
        d.text((xs + xr) / 2, 16, f"{name}: {len(data)} data packets sent", size=15, bold=True)
        d.text((xs + xr) / 2, 36, f"finished after {end} ms", size=13)
        d.text(xs, 60, "sender", size=13); d.text(xr, 60, "receiver", size=13)
        for x in (xs, xr):
            d.line([(x, 70), (x, y(172))])
        for t in range(0, 161, 40):
            d.line([(xs - 5, y(t)), (xs, y(t))]); d.text(xs - 24, y(t), t, size=12, color=GREY, anchor="end")
        for k, a, b, ok in data:
            d.text(xs - 12, y(a + T / 2), k, size=13, bold=True, color=BLUE if ok else RED)
            if b is None:
                xm = xs + 0.55 * (xr - xs); ym = y(a + T + 0.55 * PROP)
                d.line([(xs, y(a + T)), (xm, ym)], color=RED, lw=2)
                d.text(xm + 9, ym + 3, "×", size=20, color=RED, bold=True)
            else:
                d.line([(xs, y(a + T)), (xr, y(b))], color=BLUE if ok else RED, arrow=True, lw=2, dash=None if ok else "7 4")
                d.text(xr + 10, y(b), f"{k} kept" if ok else f"{k} dropped", size=12, anchor="start", color=BLUE if ok else RED)
        for k, a, b in acks:
            d.line([(xr, y(a)), (xs, y(b))], color=GREY, lw=1, arrow=True)
        d.line([(xs - 44, y(94)), (xs - 4, y(94))], color=OCHRE, dash="4 3")
        d.text(xs - 46, y(86), "timer", size=12, color=OCHRE, anchor="start")
    d.line([(130, 625), (160, 625)], color=BLUE, lw=2, arrow=True); d.text(168, 625, "data, kept", size=12, anchor="start")
    d.line([(270, 625), (300, 625)], color=RED, lw=2, dash="7 4", arrow=True); d.text(308, 625, "data, dropped by receiver", size=12, anchor="start")
    d.line([(500, 625), (530, 625)], color=GREY, lw=1, arrow=True); d.text(538, 625, "acknowledgement", size=12, anchor="start")
    d.save(__file__)
