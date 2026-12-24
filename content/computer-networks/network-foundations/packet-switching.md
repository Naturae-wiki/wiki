---
id: computer-networks/network-foundations/packet-switching
title: Packet switching
summary: Sending data in independent packets that share links on demand, how transmission, propagation and queueing delays add up along a path, and why packets are sometimes lost.
prerequisites: []
tags: [networks, packets, delay]
aliases: [commutazione di pacchetto, store-and-forward]
references:
  - title: "Computer Networks: A Systems Approach, Requirements"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/foundation/requirements.rst
    license: CC-BY-4.0
    note: Checked statistical multiplexing against fixed time and frequency division, and buffering, congestion and loss at switches.
  - title: "Computer Networks: A Systems Approach, Performance"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/foundation/performance.rst
    license: CC-BY-4.0
    note: Checked the decomposition of latency, signal speeds in fibre and copper, and the delay-bandwidth product.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two computers that want to exchange data are rarely joined by a wire of their own. Between them lies a chain of links and intermediate machines that they share with everyone else. The question is how to share. One answer, used by the classical telephone network, reserves a fixed part of every link along the way for the duration of a call: this is **circuit switching**. The other cuts the data into **packets**, blocks of limited size that each carry the address of the destination, and lets every packet travel on its own, using a link only for as long as it takes to send that packet. This is **packet switching**, and it is how the Internet works.

It resembles the difference between reserving a railway line and putting cars on a road. The road serves many more travellers, most of whom are not driving at any given moment, but nobody is promised an empty one.

## Store and forward

The intermediate machines are called **switches** or **routers**. A router receives a packet on one link, reads the destination address, chooses the outgoing link and sends the packet on. Normally it waits until the whole packet has arrived before beginning to send it, a rule called **store and forward**.

Four delays affect a packet at each step.

- **Transmission delay**: the time to push all its bits onto the link. For a packet of $L$ bits on a link of rate $R$ bits per second it is $L/R$.
- **Propagation delay**: the time one bit takes to travel along the link. For length $d$ and signal speed $v$ it is $d/v$. In optical fibre $v$ is about $2\times10^8\unit{m/s}$.
- **Queueing delay**: the time spent waiting in the router's memory while other packets use the outgoing link.
- **Processing delay**: the time to examine the packet and choose a link, often small enough to ignore.

The first two are easily confused. Transmission depends on the size of the packet and the rate of the link but not on distance; propagation depends on distance but not on size or rate. For $1250$ bytes, which is $10\,000$ bits, on a $10\unit{Mb/s}$ link of $100\unit{km}$ of fibre,

$$
\frac{L}{R} = \frac{10^4}{10^7} = 1\unit{ms}, \qquad \frac{d}{v} = \frac{10^5}{2\times10^8} = 0.5\unit{ms}
$$

A link a hundred times faster would cut the first figure to $0.01\unit{ms}$ and leave the second untouched.

## A message crossing three links

Let a message of $P$ equal packets cross $N$ links, all of rate $R$ and propagation delay $\tau$, with no other traffic. The last packet leaves the source after $P$ transmission times. It then has to be transmitted again on each of the other $N-1$ links, and it never waits, because the packet ahead of it left each router one transmission time earlier. Adding propagation on every link,

$$
T = (P + N - 1)\frac{L}{R} + N\tau
$$

With three packets of the size above and three such links, $T = 5 \times 1 + 3 \times 0.5 = 6.5\unit{ms}$. The figure shows each transmission.

![Three packets sent from host A to host B through two routers, with time running downwards. Each band is one packet on one link: its thickness is the transmission delay of 1 ms and its slope the propagation delay of 0.5 ms. The links work at the same time on different packets, and the last bit arrives at 6.5 ms.](../../../figures/computer-networks/network-foundations/packet-switching-timeline.svg)

Now send the message as one block of $30\,000$ bits. Every router must receive all of it before passing it on, so $T = 3 \times 3 + 1.5 = 10.5\unit{ms}$. Packets win because the links work in parallel, each on a different part of the message. For $N = 1$ the formula gives $PL/R + \tau$, the same as for a single block: with no router in the path, cutting the message brings no gain.

This suggests making packets as small as possible, but each one carries a **header** with addresses and other control information. If a message of $M$ bits is cut into pieces of $p$ bits and each gets a header of $h$ bits, the transmission part of the time is

$$
\left(\frac{M}{p} + N - 1\right)\frac{p+h}{R}
= \frac{1}{R}\left[M + (N-1)h + \frac{Mh}{p} + (N-1)p\right]
$$

Small $p$ makes the third term large (many headers), large $p$ the fourth (long waits at each router). Setting the derivative $-Mh/p^2 + (N-1)$ to zero gives $p = \sqrt{Mh/(N-1)}$ for $N > 1$. For a message of $8\times10^6$ bits, headers of 320 bits and three links, $p \approx 35\,800$ bits, or about $4500$ bytes. Real limits on packet size are often lower, for reasons that include fairness: a long packet makes everybody behind it wait.

## Why sharing on demand pays

People use networks in bursts. Suppose each user of a $20\unit{Mb/s}$ link sends at $1\unit{Mb/s}$ for 20% of the time and nothing otherwise. Circuit switching must reserve $1\unit{Mb/s}$ for each, so it admits 20 users, and on average four fifths of the link is idle.

With packets, trouble arises only when more than 20 users are active at once. If 60 users behave independently, the number of active ones follows a [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) with mean 12, and the probability of exceeding 20 can be summed directly.

```python
from math import comb

def overload(users, p=0.2, capacity=20):
    return sum(comb(users, k) * p**k * (1 - p)**(users - k)
               for k in range(capacity + 1, users + 1))

for users in (20, 40, 60, 80, 100):
    print(users, round(overload(users), 4))
```

```output
20 0
40 0.0
60 0.0048
80 0.1066
100 0.4405
```

Three times as many users share the link, and it is overloaded about 0.5% of the time. This is **statistical multiplexing**. The gain depends on the assumptions: users active all the time would leave nothing to exploit, and users who act together, such as viewers of the same live event, are not independent.

## Queues and losses

During an overload, packets arrive at a router faster than the outgoing link can carry them. They wait in a buffer, and a buffer is finite. When it is full, a packet has to be discarded.

Consider an output link that needs $1\unit{ms}$ per packet, with room for two packets waiting besides the one being sent.

| Packet | Arrives (ms) | Starts (ms) | Waits (ms) |
|---|---|---|---|
| 1 | 0.0 | 0.0 | 0.0 |
| 2 | 0.2 | 1.0 | 0.8 |
| 3 | 0.4 | 2.0 | 1.6 |
| 4 | 0.6 | dropped | |
| 5 | 3.5 | 3.5 | 0.0 |

Packet 4 finds packets 2 and 3 waiting and is lost, although the link later stands idle from $3.0$ to $3.5\unit{ms}$. Delay and loss are caused by bursts, not only by a high average load. A larger buffer would have saved packet 4 at the cost of a longer wait. If the average arrival rate stays above the rate of the link, no finite buffer helps: the queue grows until it overflows.

The basic service is therefore modest. A packet may be delayed by a varying amount, lost, or overtaken by a later one that followed another route. Hosts that need every byte in order must number their packets, detect the gaps and send the missing ones again. The later pages on reliable data transfer and congestion control explain how, and how senders learn to slow down.

## Common mistakes

"A faster connection" shortens transmission and usually queueing, but not propagation. Across $6000\unit{km}$ of fibre one bit needs $30\unit{ms}$ at any data rate, so a small request to a distant server hardly benefits from more bandwidth.

A path delivers data at the rate of its slowest link, not the average of its links. If the middle link of the example ran at $1\unit{Mb/s}$, packets would come out of it one every $10\unit{ms}$, whatever the speed of the others.

Units also cause errors. Link rates are in bits per second with decimal prefixes, while file sizes are usually in bytes: a file of $1$ megabyte ($8\times10^6$ bits) takes $0.8\unit{s}$ at $10\unit{Mb/s}$, not $0.1\unit{s}$.

Finally, packet switching is not better in every respect. A reserved circuit gives constant delay and no queueing loss, which is why some networks still reserve capacity for traffic that cannot tolerate variation. How the many tasks sketched here (addressing, forwarding, recovering losses) are divided among separate pieces of software is the subject of [network layers](network-layers.md).
