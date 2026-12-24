---
id: computer-networks/internet-protocols/reliable-data-transfer
title: Reliable data transfer
summary: Turning a lossy channel into a dependable one with acknowledgements, timers, numbering and sliding windows.
prerequisites: [computer-networks/network-foundations/network-layers]
tags: [networks, protocols, reliability]
aliases: [trasferimento affidabile dei dati, finestra scorrevole, automatic repeat request]
references:
  - title: "Computer Networks: A Systems Approach, section 2.5, Reliable Transmission"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/direct/reliable.rst
    license: CC-BY-4.0
    note: Checked stop-and-wait, the one-bit sequence number, the sliding window rules and the limit on the window for finite sequence numbers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A network may lose a packet, damage it, delay it or, on some paths, deliver it twice. Yet a file copied across such a network arrives complete and in order. The trick is that the receiver tells the sender what has arrived, and the sender keeps a copy of everything not yet confirmed so that it can send it again. Everything else in this page is about doing that correctly and without wasting the link.

The same mechanism can sit in different [layers](../network-foundations/network-layers.md): some link protocols use it across one radio hop, and transport protocols use it from end to end. The word "packet" below stands for whatever unit the layer sends.

## The channel and the promise

Assume a channel from sender to receiver, and one back, with these properties. A packet can be lost. It can be corrupted, but a checksum detects this and the receiver throws the packet away, so corruption becomes loss. (A checksum misses a small fraction of errors, and a protocol built on it inherits that weakness.) If a packet is sent again and again, some copy eventually gets through; no protocol can help over a link that is cut for good.

The promise to the layer above has two parts. **Safety**: the receiver hands over the packets in order, with no gap and no duplicate. **Progress**: every packet is handed over eventually.

Two tools give progress. An **acknowledgement** (ACK) is a small packet by which the receiver confirms what it has received. A **timer** at the sender covers silence: if no ACK comes in time, the sender transmits again. This family of schemes is called automatic repeat request, or ARQ.

## Why packets carry numbers

The simplest protocol, **stop-and-wait**, sends one packet and waits for its ACK before sending the next. Suppose the packet arrives but its ACK is lost. The timer expires and the sender transmits the same packet again. From the sender's side, a lost packet and a lost ACK look identical, so it has no better option. The receiver now sees two packets in a row and cannot tell whether the second is a repeat or new data that happens to be equal.

A number in the header settles it. If the channel does not reorder packets, one bit is enough: packets are labelled 0, 1, 0, 1, and so on. The receiver remembers which label it expects. A packet with the expected label is delivered; one with the other label is a repeat, which is discarded and *acknowledged again*. That second acknowledgement matters, because without it a lost ACK would leave the sender repeating for ever.

ACKs need numbers for the same reason. If the timer fires too early, two copies of packet 0 are sent and two ACKs return. An unnumbered second ACK could be mistaken for the confirmation of packet 1, which may have been lost.

## The price of waiting

Let a packet have $L$ bits, let the link send $R$ bits per second, and let $\text{RTT}$ be the round-trip time of propagation. Neglecting the time to transmit the short ACK, stop-and-wait uses the link for $L/R$ out of every $L/R + \text{RTT}$ seconds, so without losses its utilisation is

$$
U = \frac{L/R}{L/R + \text{RTT}} .
$$

Take $L = 8000$ bits, $R = 1\unit{Mbit/s}$ and a propagation delay of $20\unit{ms}$ each way. Then $L/R = 8\unit{ms}$ and $\text{RTT} = 40\unit{ms}$, so $U = 8/48 = 1/6$. A link of $1000\unit{kbit/s}$ carries about $167\unit{kbit/s}$.

The limiting cases show when this matters. If $\text{RTT} \ll L/R$, as on a short slow cable, $U$ is close to 1 and stop-and-wait is adequate. If $\text{RTT} \gg L/R$, then $U \approx L/(R\cdot\text{RTT})$: a link ten times faster is used ten times less efficiently, and the throughput hardly improves.

The cure is to have several packets in flight. With up to $W$ unacknowledged packets, a loss-free sender reaches

$$
U = \min\!\left(1, \frac{W L/R}{L/R + \text{RTT}}\right),
$$

so here $W = 6$ keeps the link busy. The product $R \cdot \text{RTT}$, the **bandwidth-delay product**, is the number of bits that must be in flight to fill the pipe, apart from the one packet being transmitted.

## Sliding windows

Number the packets $0, 1, 2, \dots$. The sender keeps `base`, the oldest unacknowledged number, and may send any packet from `base` to `base + W - 1`. When `base` is acknowledged the window slides forward and new packets become eligible. Copies of everything in the window stay in a buffer. The receiver keeps `expected`, the lowest number it has not yet received. Two designs differ in what happens to a packet that arrives ahead of a gap.

In **go-back-N** the receiver accepts `expected` and nothing else. Its ACKs are *cumulative*: "ACK 1" means that everything up to and including 1 has arrived. When the timer for `base` expires, the sender goes back and resends the whole window. The receiver needs no reordering buffer, and a lost ACK is often repaired by the next one.

In **selective repeat** the receiver has a window too. It stores packets that arrive early, acknowledges each one individually, and hands them over once the gap is filled. The sender resends only the packets whose own timers expire.

## One loss, followed step by step

Use the link above with $W = 4$, six packets, and a timer of $70\unit{ms}$ started when a packet has left the sender. The first copy of packet 2 is lost.

Packets 0 to 3 leave between $0$ and $32\unit{ms}$. ACK 0 returns at $8 + 20 + 20 = 48\unit{ms}$ and ACK 1 at $56\unit{ms}$, which lets packets 4 and 5 out. The window now covers 2 to 5 and is stuck. Packet 2 finished leaving at $24\unit{ms}$, so its timer expires at $94\unit{ms}$.

Go-back-N has meanwhile thrown away 3, 4 and 5 on arrival, and must send 2, 3, 4 and 5 again: ten transmissions for six packets, with the last ACK at $166\unit{ms}$. Selective repeat kept them, resends only packet 2, and at $122\unit{ms}$ hands over 2, 3, 4 and 5 together: seven transmissions, complete at $142\unit{ms}$.

![The same loss under two protocols, with time in milliseconds running downwards. Packet 2 is lost once. Go-back-N drops the packets behind the gap and repeats all four after the timer expires; selective repeat keeps them and repeats only packet 2.](../../../figures/computer-networks/internet-protocols/sliding-window-loss.svg)

## How many numbers are enough

A header field has a finite size, so numbers are reused modulo some $N$. Let $W_s$ be the sender's window and $W_r$ the receiver's: $W_r = 1$ for go-back-N and, in the usual design, $W_r = W_s$ for selective repeat. If neither direction of the channel reorders packets, the condition is

$$
N \ge W_s + W_r .
$$

To see that this suffices, let the receiver expect packet $r$. When packet $r-1$ was first sent, `base` was at least $r - W_s$, because the sender never runs further ahead. Packets sent later have numbers no lower than that, and without reordering they also arrive later. So no arrival is older than $r - W_s$. No arrival is newer than $r + W_s - 1$, since `base` cannot have passed $r$. The receiver accepts $r$ to $r + W_r - 1$. An old packet differs from an acceptable one by at most $W_s + W_r - 1 < N$, and a packet too new by at most $W_s - 1 < N$, so neither can share its label. The ACKs pass a similar test. If the sender's `base` is $s$, a cumulative ACK that arrives lies between $s-1$ and $s+W_s-1$, which is $W_s + 1$ values; an individual ACK lies between $s-W_s$ and $s+W_s-1$, which is $2W_s$ values.

With one number too few the protocol fails. Take $W_s = W_r = 3$ and $N = 5$. Packets 0, 1, 2 arrive and all three ACKs are lost. The receiver now accepts 3, 4 and 5, and packet 5 carries the label 0. The sender times out and repeats packet 0, also labelled 0, and the receiver stores old data as packet 5. Stop-and-wait is the case $W_s = W_r = 1$, which gives the two labels found earlier.

## Common mistakes

- **Reading silence as loss.** The absence of an ACK proves nothing: the packet or the ACK may have been lost, or either may only be late. Retransmission is safe only because the receiver can recognise repeats.
- **Setting the timer by guesswork.** Shorter than the round trip, it floods the link with needless copies; much longer, it leaves the window stuck after every loss.
- **Using the numbering rule on paths that reorder.** The proof needed arrivals in sending order. Across the Internet an old packet can turn up late, so protocols there use a much larger number space and assume a maximum packet lifetime.
- **Confusing a window with a rate.** A window of $W$ packets gives at most $W L/(L/R + \text{RTT})$ bits per second, so the same window is slower on a longer path.

## Where this leads

The need for all this comes from [packet switching](../network-foundations/packet-switching.md), whose queues drop packets when they overflow. The [Transmission Control Protocol](transmission-control-protocol.md) applies the sliding window to bytes between two programs, adds a way to agree on initial numbers, and measures the round trip to set its timer. [Congestion control](congestion-control.md) then answers a question left open here: how large the window should be when the path is shared with strangers.
