"""Contents of three page frames under FIFO, LRU and OPT for the reference string of the worked
example, simulated here. Used by operating-systems/memory-and-storage/page-replacement-algorithms."""
import sys
from pathlib import Path
sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
from diagram import Diagram, GREY, RED, PALE

REFS = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
N = 3


def run(policy):
    """Yields (frame contents, index of the frame loaded or None) after each reference."""
    frames, loaded, used = [None] * N, {}, {}
    for t, page in enumerate(REFS):
        slot = None
        if page not in frames:
            if None in frames:
                slot = frames.index(None)
            else:
                def key(p):
                    if policy == "FIFO":
                        return loaded[p]
                    if policy == "LRU":
                        return used[p]
                    rest = REFS[t + 1:]
                    return (-rest.index(p) if p in rest else -99, loaded[p])
                slot = frames.index(min(frames, key=key))
            frames[slot] = page
            loaded[page] = t
        used[page] = t
        yield list(frames), slot


W, H, X = 40, 26, 130
d = Diagram(720, 420)
d.text(X - 14, 24, "reference", anchor="end")
for t, r in enumerate(REFS):
    d.text(X + t * W + 18, 24, r, bold=True)
for k, policy in enumerate(("FIFO", "LRU", "OPT")):
    y = 46 + k * 124
    faults = 0
    d.text(X - 14, y + 1.5 * H, policy, anchor="end", bold=True, size=16)
    for t, (frames, slot) in enumerate(run(policy)):
        for i, p in enumerate(frames):
            d.box(X + t * W, y + i * H, 36, H, "" if p is None else p,
                  fill=PALE["ochre"] if i == slot else "#ffffff", bold=i == slot)
        faults += slot is not None
        d.text(X + t * W + 18, y + 3 * H + 13, "fault" if slot is not None else "hit", size=12,
               color=RED if slot is not None else GREY)
    d.text(X + 12 * W + 10, y + 1.5 * H, f"{faults} faults", anchor="start", bold=True)
d.save(__file__)
