---
id: computer-networks/distributed-systems/peer-to-peer-networks-and-distributed-hash-tables
title: Peer-to-peer networks and distributed hash tables
summary: Finding data among millions of equal machines without a central index, by giving each machine a small table that halves the distance to any key.
prerequisites: [computer-networks/distributed-systems/consistent-hashing]
tags: [networks, distributed-systems, hashing]
aliases: [reti peer-to-peer, tabelle hash distribuite, DHT]
references:
  - title: "Computer Networks: A Systems Approach, Overlay Networks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/applications/overlays.rst
    license: CC-BY-4.0
    note: Checked flooding with a hop limit, routing towards an identifier in a distributed hash table, joining, and swarms without a tracker.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A web site has a server, and readers know its name. In a **peer-to-peer** network there is no such division: every machine, or **peer**, both uses the service and provides part of it. A file may lie on any of a million home computers, which come and go as their owners please. The more peers join, the more storage and transmission capacity there is. But whom do you ask for the file?

A **distributed hash table** (DHT) answers with the interface of an ordinary hash table: *put(key, value)* and *get(key)*. The table is spread over all peers. No peer knows more than a few others, and still a request reaches the right one in a few steps.

## Three ways to search

**A central index.** One server keeps the list of who has what. Searching takes one question, but the index is a single point of failure and must bear the load of everybody.

**Flooding.** Each peer knows a few arbitrary neighbours and passes a question on to all of them. A hop limit in the message and a record of questions already seen keep it from circulating for ever. With 5 neighbours each, the first peer asks 5 and each later one asks up to 4 new ones, so after 5 steps the question has reached at most $5(1 + 4 + 16 + 64 + 256) = 1705$ peers. That is a great deal of traffic for one question, and if the limit stops it early, a file that exists may not be found.

**A structured network.** Decide by a rule where each item must be stored, and let peers choose their neighbours so that messages can be steered there. This is the way of the DHT.

The rule is that of [consistent hashing](consistent-hashing.md). Peers and keys are hashed to positions on a ring $0, \dots, 2^m - 1$, and a key is stored on its **successor**, the first peer at or after its position. There every client had the complete list of servers. With a million peers that change all the time nobody can have that list, and this is the problem to solve.

## Fingers

Suppose each peer knew only the next peer on the ring. The structure would be correct, but a question would travel from peer to peer, half a million steps on average in a ring of a million.

So let each peer also keep shortcuts. The peer at position $n$ has $m$ **fingers**: finger $i$ points to

$$
\operatorname{successor}(n + 2^i \bmod 2^m), \qquad i = 0, 1, \dots, m-1 .
$$

The first finger is the next peer, and the last reaches half-way round. Each finger looks about twice as far as the one before, so a peer knows its surroundings in detail and the far side roughly. The system described here is called Chord; others use different shortcuts with the same effect.

To find the owner of key $k$, the peer at $n$ proceeds as follows.

1. If $k$ lies after $n$ and not beyond the next peer, that next peer is the owner.
2. Otherwise, pass the question to the finger that is closest to $k$ among those lying strictly between $n$ and $k$, clockwise. The receiving peer does the same.

## A lookup by hand

Take $m = 6$, so positions 0 to 63, and ten peers at 3, 9, 17, 22, 30, 37, 45, 52, 58 and 61 (chosen for the example). Peer 3 looks for key 50.

| finger $i$ of peer 3 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $3 + 2^i$ | 4 | 5 | 7 | 11 | 19 | 35 |
| points to | 9 | 9 | 9 | 17 | 22 | 37 |

The next peer is 9, and 50 is beyond it. The farthest finger before 50 is 37, so the question goes there.

Peer 37 has the targets 38, 39, 41, 45, 53 and $69 - 64 = 5$, and hence fingers to 45, 45, 45, 45, 58 and 9. Of these, only 45 lies between 37 and 50.

The next peer after 45 is 52, and 50 lies between them. So peer 52 is the owner. The question took two forwarding steps, from 3 to 37 and to 45, and named its answer although each peer has fingers to at most four others.

![Ring with positions 0 to 63 and ten peers. Dashed arrows are the fingers of peer 3 to 9, 17 and 22, which the search does not use. The lookup of key 50 jumps from 3 to 37 and then to 45, which knows that its neighbour 52 owns the key.](../../../figures/computer-networks/distributed-systems/dht-fingers.svg)

## Why the number of steps is logarithmic

Let $p$ be the last peer strictly before key $k$, and let $d > 0$ be the clockwise distance from the current peer $n$ to $p$. Choose $i$ with $2^i \le d < 2^{i+1}$. The target $n + 2^i$ is not beyond $p$. Since $p$ itself is a peer, the first peer at or after the target is not beyond $p$ either. So finger $i$ lies between $n$ and $p$ at a distance of at least $2^i$ from $n$, and since $2^i > d/2$, a jump to it covers more than half of the distance. The algorithm chooses this finger or one closer to the key. Hence:

**Each forwarding step more than halves the distance to $p$.**

The distance starts below $2^m$, so at most $m$ steps are needed. In the example it was 42, then 8, then 0.

With $m = 160$ this bound would be poor, but it does not use the number $N$ of peers. After $\log_2 N$ steps the distance is below $2^m/N$. If the peers are spread at random, a stretch of that length contains on average about one peer. Few steps remain, and one can show, though we do not prove it here, that with high probability the total is at most a constant times $\log_2 N$. For a million peers $\log_2 N \approx 20$. The number of *different* fingers is also of this order, because all fingers with $2^i$ smaller than the gap to the next peer point to that peer.

A simulation confirms the size:

```python
import random
from bisect import bisect_left

def lookup_steps(peers, start, key, m):
    size, n, steps = 2**m, start, 0
    succ = lambda x: peers[bisect_left(peers, x % size) % len(peers)]
    while True:
        gap = (key - n) % size or size
        if gap <= ((succ(n + 1) - n) % size or size):
            return steps
        fingers = (succ(n + 2**i) for i in range(m))
        n = max((f for f in fingers if 0 < (f - n) % size < gap),
                key=lambda f: (f - n) % size)
        steps += 1

print(lookup_steps([3, 9, 17, 22, 30, 37, 45, 52, 58, 61], 3, 50, 6))
random.seed(1)
for N in (16, 256, 4096):
    peers = sorted(random.sample(range(2**32), N))
    runs = [lookup_steps(peers, random.choice(peers), random.randrange(2**32), 32)
            for _ in range(2000)]
    print(N, round(sum(runs) / 2000, 1), max(runs))
```

```output
2
16 2.0 4
256 3.9 8
4096 5.9 11
```

Multiplying the number of peers by 16 adds about two steps to the mean, half of $\log_2 16$. This is plausible: the distance is a random binary number, a step removes roughly its leading 1, and about half of the digits are 1.

## Peers that come and go

A new peer must know one member. It asks that member to look up the new peer's own position, and so finds its next peer. From it, it takes over the keys that now belong to it, those between its predecessor and itself. On average only a share $1/N$ of the keys changes place.

Correctness depends only on the pointer to the next peer. Fingers merely save steps: with a wrong or missing finger, a question takes a shorter jump and arrives later. So each peer regularly checks its next peer, and repairs the fingers at leisure.

Peers usually leave without saying goodbye. Two precautions deal with this. Each peer remembers the next $r$ peers, not only one, and each item is stored on the $r$ peers following its position. If every peer fails independently with probability $q$ before a repair, all $r$ are lost with probability $q^r$. With $q = 1/2$ and $r = 10$ that is $1/1024$.

## Use in file sharing

File sharing systems of the BitTorrent kind cut a file into pieces, and peers exchange pieces with each other while they download. The file itself does not travel through a DHT. What a newcomer needs is a list of peers that are taking part. This used to come from a special server, the tracker; in networks without one, a DHT stores the list, under a key derived from a hash of the file's description. The hashes of the pieces let a peer check data received from strangers.

## Common mistakes

**Searching by content.** A DHT finds an exact key. Similar names have unrelated hashes, so "all songs by this singer" needs an index built on top.

**Reading a step as a short distance.** Neighbours on the ring may be on different continents. Ten steps of 100 ms each take a second. Practical systems prefer nearby peers when several would do as fingers.

**Assuming goodwill.** Peers may lie, or one person may run thousands of them to surround a key. Hashes protect the content of a file, but not the answer to "who has it?".

**Using it where a list would do.** In a data centre with a few hundred stable servers each machine can know all others, and one step is enough. The DHT pays off when members are too many or too changeable for that.
