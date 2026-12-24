---
id: computer-networks/internet-protocols/quality-of-service
title: Quality of service
summary: Giving voice and video what they need on a shared network, with token buckets, priority and weighted queues, and admission control.
prerequisites: [computer-networks/network-foundations/packet-switching, computer-networks/internet-protocols/congestion-control]
tags: [networks, scheduling, multimedia]
aliases: [qualità del servizio, QoS]
references:
  - title: "Computer Networks: A Systems Approach, Quality of Service"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/congestion/qos.rst
    license: CC-BY-4.0
    note: Checked the token bucket, admission control against policing, and expedited forwarding.
  - title: "Computer Networks: A Systems Approach, Queuing Disciplines"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/congestion/queuing.rst
    license: CC-BY-4.0
    note: Checked finish times in fair queuing and the shares given by weights.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A file download and a telephone call can share a link, but they want different things from it. The download wants many bits per second and does not mind if one packet arrives half a second late. The call needs few bits per second, but a packet of speech that arrives after the moment at which it should have been played is as useless as a lost one.

A plain Internet router treats all packets alike: one queue, first in, first out. **Quality of service** (QoS) is the set of mechanisms by which a network treats them differently, so that some traffic gets a promise about its rate, its delay or its loss. It does not create capacity. It decides who waits when there is not enough, and it makes sense only at places where a queue forms.

## What an application may need

Four quantities describe the service that a stream of packets receives: its **throughput**, the **delay** from sender to receiver, the **jitter**, meaning the variation of that delay, and the fraction of packets **lost**.

Jitter can be exchanged for delay. A receiver of speech stores packets for a short time and plays each at a fixed offset after it was sent. If the delays range from 40 to 90 ms, an offset of 90 ms hides the variation completely, at the price of making every packet as late as the slowest. In a recorded film an offset of several seconds is harmless. In a conversation it is not, because each speaker waits for the other.

[Congestion control](congestion-control.md) does not solve this. It adapts the rate of a sender to the network, but classic TCP finds the limit by filling a queue, and everyone behind that queue waits.

## One small packet behind large ones

Take a link of 10 Mbit/s. A data packet of 1500 bytes occupies it for $1500 \cdot 8 / 10^7 = 1.2$ ms. Suppose 25 such packets are queued when a small voice packet arrives. In a first-in first-out queue the voice packet waits $25 \cdot 1.2 = 30$ ms, at this router alone.

Now give voice its own queue with **strict priority**: whenever the link becomes free, a waiting voice packet goes first. A router normally does not interrupt a packet it has begun to send, so the voice packet may still wait for the one in progress. That is at most 1.2 ms, plus the time for other voice packets ahead of it. On a link of 1 Mbit/s the same remainder would be 12 ms, which is why slow links are hard to share even with priorities.

Priority is safe only if the favoured traffic is limited. If voice packets alone filled the link, the other queue would never be served.

## Limiting a stream: the token bucket

To promise something to a stream, the network must know how much it will send. An average rate is too little information: one megabit per second can be a steady trickle or an hour of silence followed by a flood. The **token bucket** describes a stream by two numbers, a rate $r$ and a depth $B$.

Tokens drop into a bucket at rate $r$. The bucket holds at most $B$; tokens that arrive when it is full are lost. Sending $n$ bytes takes $n$ tokens. In any interval of length $t$ a stream can use at most the $B$ tokens that were in the bucket at the start and the $rt$ that arrived meanwhile, so it sends at most

$$
A(t) \le B + r t .
$$

Bursts up to $B$ are allowed, and over long intervals the rate is at most $r$.

What happens to a packet that finds too few tokens? A **shaper** keeps it until there are enough. A **policer** does not wait: it drops the packet, or marks it as the first to be dropped later. A sender or a customer's router usually shapes, so that its traffic conforms; the network usually polices at its border, to check.

## Eight packets through a bucket

Count in packets. Let $r$ be 1 token per millisecond and $B = 4$, with the bucket full at the start. Eight packets arrive together at 2 ms, and a ninth at 12 ms.

The shaper sends four at once and empties the bucket. A new token is complete at 3, 4, 5 and 6 ms, and each releases one packet. The bucket then fills again, from 0 at 6 ms to 4 at 10 ms, so the last packet passes without delay and leaves 3 tokens. The longest wait is 4 ms. The policer also lets four through at 2 ms, but it drops the other four, and its bucket is full again at 6 ms.

![Nine packets arrive, eight of them at 2 ms. The shaper sends four at once and one per millisecond afterwards; the policer sends four and drops four. The lowest graph shows the tokens in the bucket of the shaper, which falls from 4 to 0, serves one packet for each new token until 6 ms and then fills again.](../../../figures/computer-networks/internet-protocols/token-bucket.svg)

The check $A(t) \le B + rt$ holds: between 2 and 6 ms the shaper sends 8 packets, and the bound is $4 + 1 \cdot 4 = 8$.

## Sharing a link by weights

Between a single queue and strict priority lies **weighted fair queuing**. Each stream has a queue and a weight $w_i$. Imagine that the link served all non-empty queues at the same time, giving queue $i$ a share proportional to $w_i$. Real links send whole packets one after another, so the scheduler computes when each packet *would* finish in the imagined system, and among the packets waiting sends the one with the smallest finish time.

For packets that wait together from time 0, the finish time of the next packet of stream $i$ is that of its previous packet plus length divided by weight. Take equal packets of length 1, stream X with weight 2 and stream Y with weight 1. The finish times are

| packet | X1 | X2 | X3 | X4 | Y1 | Y2 |
|---|---|---|---|---|---|---|
| finish | 0.5 | 1 | 1.5 | 2 | 1 | 2 |

With ties given to X, the order is X1, X2, Y1, X3, X4, Y2: two packets of X for each one of Y. If Y has nothing to send, X gets the whole link, and nothing is wasted. That is the difference from a fixed division of the link.

## A guarantee on delay

Put the two mechanisms together. A stream that satisfies $A(t) \le B + rt$ enters a queue that is served at a rate of at least $R$ whenever it is not empty, with $R \ge r$. Suppose the queue last became non-empty at time 0. By time $t$ at most $B + rt$ bytes have arrived and at least $Rt$ have been served, so the queue holds at most

$$
B + rt - Rt \le B .
$$

A byte that arrives finds at most $B$ bytes, itself included, and these are gone after a time of at most

$$
D = \frac{B}{R}.
$$

With $B = 10$ kB and $R = 1$ MB/s the wait is at most 10 ms, whatever the other streams do. This is the ideal value for a link served bit by bit; because real links send whole packets, some packet transmission times must be added. If $R < r$ the argument fails, and the queue can grow without bound.

The guarantee needs **admission control**. If the link has capacity $C$, the reserved rates must satisfy $\sum R_i \le C$, and a new stream that would break this must be refused. Policing then checks each packet of the admitted streams against what was agreed.

## Two designs for a whole network

**Integrated services** applies this to each stream. A signalling protocol reserves resources in every router on the path, and each keeps a state for every stream. The promises are precise, but routers in the core of a large network carry a huge number of streams.

**Differentiated services** keeps the core simple. Routers at the border sort packets into a few classes and write the class into a six-bit field of the IP header; the other routers read the field and apply a queuing rule per class. One class, *expedited forwarding*, is meant for traffic that needs little delay and loss, and works only if the arrivals of that class stay below the rate at which each router can send it. There is no promise to a single stream, only better treatment for a class.

Both work inside networks under one administration. A mark means nothing to a neighbouring network unless there is an agreement, and across the public Internet there usually is none.

## Common mistakes

**Marking everything as important.** Priority is relative. If all packets have the highest class, the router is back to one queue.

**Expecting an effect on an idle link.** Where no queue forms there is nothing to reorder, and the delay of [propagation and transmission](../network-foundations/packet-switching.md) remains.

**Confusing rate and delay.** A faster link shortens queues only until senders fill it. A short queue for voice can matter more than a doubled rate.

**Working at the wrong end.** Your router controls the queue of what it sends. The queue for traffic towards you is at the provider's end of the link, and there your priorities have no direct influence.
