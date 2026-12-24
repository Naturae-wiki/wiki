---
id: computer-networks/internet-protocols/congestion-control
title: Congestion control
summary: How senders share a network without collapsing it, by additive increase and multiplicative decrease.
prerequisites: [computer-networks/internet-protocols/transmission-control-protocol]
tags: [networks, protocols, transport-layer]
aliases: [controllo della congestione, controllo di congestione TCP, AIMD]
references:
  - title: "Computer Networks: A Systems Approach, section 6.3, TCP Congestion Control"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/congestion/tcpcc.rst
    license: CC-BY-4.0
    note: Checked additive increase and multiplicative decrease, slow start, fast retransmit, fast recovery, CUBIC and the history.
  - title: "Computer Networks: A Systems Approach, section 6.4, Advanced Congestion Control"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/congestion/avoidance.rst
    license: CC-BY-4.0
    note: Checked explicit congestion notification and BBR.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine many senders whose packets meet at one router with one outgoing link. If together they send faster than the link can carry, the router's queue grows and then overflows, and packets are dropped. Reliable senders react to a loss by sending again. If that is all they do, the overloaded link gets even more traffic, much of it copies, and the useful throughput falls just when demand is highest. This is **congestion collapse**, and the early Internet suffered from it in the 1980s.

Congestion control is the discipline that prevents it. No one tells a sender how much of the path it may use, so each sender probes: it speeds up gently while all goes well and slows down sharply at a sign of trouble. This page describes the classic loss-based scheme introduced in TCP by Van Jacobson, and why its simple rule leads to a fair division.

## Two windows

The [Transmission Control Protocol](transmission-control-protocol.md) already limits unacknowledged data with the window advertised by the receiver. That is *flow* control, and it protects the receiver's buffer. Congestion control adds a second limit, the **congestion window** $w$ (called `cwnd` in the standards), which the sender computes for itself and never transmits. The data in flight may not exceed the smaller of the two.

We measure $w$ in packets of full size and assume from here on that the advertised window is larger. A window of $w$ packets is sent and acknowledged about once per round-trip time $\text{RTT}$, so the sending rate is roughly

$$
\text{rate} \approx \frac{w}{\text{RTT}} .
$$

Changing $w$ changes the rate. The ACKs also set the pace: each one signals that data has left the network and that more may enter, a property called *self-clocking*.

## The rules

**Slow start.** A new connection knows nothing about the path. It begins with a small window (one packet in the original design, about ten in current practice) and adds one packet for each packet acknowledged. If every packet is acknowledged, a window of $w$ yields $w$ acknowledgements, so $w$ doubles every round trip. The growth is exponential; it is "slow" only compared with sending a whole advertised window at once.

**Additive increase.** Above a threshold, called `ssthresh`, the sender becomes careful and adds $1/w$ per acknowledged packet, which makes one packet per round trip.

**Multiplicative decrease.** A loss is taken as a sign of congestion. If three duplicate ACKs arrive, meaning that later packets are getting through, the sender retransmits the missing packet at once (*fast retransmit*), sets both the threshold and the window to $w/2$, and continues with additive increase (*fast recovery*).

**Timeout.** If the retransmission timer expires because too few ACKs come back to trigger a fast retransmit, the self-clock has stopped. The threshold becomes $w/2$, the window falls to one packet, and slow start runs up to the threshold.

![Left: the window of one flow computed from these rules, with threshold 16 at the start and loss whenever the window exceeds 24 packets. Right: two flows that start with windows 2 and 14 and share 20 packets per round trip move in a zigzag towards the line of equal shares.](../../../figures/computer-networks/internet-protocols/aimd.svg)

The left panel can be redone by hand. The window goes 1, 2, 4, 8, 16, then 17, 18 and so on to 25, which is too much for a path that holds 24. It halves to 12 (the fraction is dropped) and climbs again by one per round. This is the TCP *sawtooth*. In round 36 a timeout strikes at window 20: the threshold becomes 10, and the window restarts as 1, 2, 4, 8, 10, 11.

## Why this rule is fair

Consider two flows with windows $a$ and $b$ and equal round-trip times, sharing a path that overflows when $a + b$ exceeds $C$. Assume that both lose a packet at each overflow. Look at the difference $a - b$.

During additive increase both windows gain 1 per round, so the difference stays the same. At a loss both are halved, so the difference is halved. After $k$ losses it is $(a_0 - b_0)/2^k$, which tends to zero, while the sum keeps oscillating between about $C/2$ and $C$. The flows approach equal shares although neither knows that the other exists.

Other pairs of rules lack this. With additive increase and additive decrease, the difference never changes: whoever starts ahead stays ahead. With multiplicative increase and multiplicative decrease, both windows are always scaled by the same factors, so their *ratio* never changes. An additive step up combined with a multiplicative step down closes the gap.

Here is the computation for the right panel, with $C = 20$.

```python
a, b, losses = 2.0, 14.0, 0
while losses < 5:
    if a + b > 20:
        a, b, losses = a / 2, b / 2, losses + 1
        print(f"loss {losses}: {a:.3f} {b:.3f}  difference {b - a:.3f}")
    else:
        a, b = a + 1, b + 1
```

```output
loss 1: 2.500 8.500  difference 6.000
loss 2: 3.750 6.750  difference 3.000
loss 3: 4.375 5.875  difference 1.500
loss 4: 4.688 5.438  difference 0.750
loss 5: 4.844 5.219  difference 0.375
```

The initial difference of 12 halves at every loss, as the argument predicts.

## Throughput and loss

The sawtooth links the rate to the loss probability. Suppose the window climbs from $W/2$ to $W$, loses one packet, and repeats. A climb takes $W/2$ round trips, and the average window is $\tfrac34 W$, so one cycle carries about

$$
\frac{W}{2}\cdot\frac{3W}{4} = \frac{3W^2}{8}
$$

packets. One of them is lost, so the loss probability is $p = 8/(3W^2)$, or $W = \sqrt{8/(3p)}$. The average rate, in packets per second, is

$$
\frac{3W/4}{\text{RTT}} = \sqrt{\frac{3}{2}}\,\frac{1}{\text{RTT}\sqrt p} \approx \frac{1.22}{\text{RTT}\sqrt p} .
$$

With $p = 10^{-4}$, $\text{RTT} = 0.1\unit{s}$ and packets carrying 1460 bytes, the rate is about $1225$ packets per second, or $14.3\unit{Mbit/s}$, on a link of any greater capacity. The formula holds for small $p$ and no timeouts. It also exposes two weaknesses. The rate falls with $1/\text{RTT}$, so of two flows at the same bottleneck with the same loss probability, the one with the shorter path gets more. And filling a very fast long path needs a tiny loss rate: ten times the rate requires a loss probability a hundred times smaller.

## Beyond the classic rule

CUBIC, the default in Linux, keeps the idea of backing off at a loss (to 0.7 of the window) but lets the window grow as a cubic function of the *time* since the last loss. It climbs quickly, flattens near the window where the last loss occurred, then probes faster again, which makes better use of fast long paths. BBR tries to estimate the bottleneck bandwidth and the minimum round-trip time, and paces its packets to match, so it does not need to fill the queue to learn the limit. With explicit congestion notification, routers mark packets when a queue starts to grow, and the receiver passes the mark back, so that senders can slow down before anything is dropped.

## Common mistakes

- **Confusing flow control with congestion control.** The first guards one receiver, the second the shared network. Either can be the tighter limit.
- **Treating every loss as congestion.** On a noisy radio link packets also vanish through interference, and a loss-based sender slows down for no good reason. This is one motive for [wireless links](../network-foundations/wireless-networks.md) to retransmit locally.
- **Expecting fairness per user.** The argument concerns flows. A program that opens ten connections gets about ten shares, and a sender that ignores the rules gets more than those that obey.
- **Believing that larger router queues always help.** They delay the loss signal, the queues stay full, and every packet waits longer.

The queues and losses behind this page are those of [packet switching](../network-foundations/packet-switching.md), and the window mechanism is that of [reliable data transfer](reliable-data-transfer.md). Protocols of the Web feel the effect directly: a short download may end before slow start has reached the capacity of the path.
