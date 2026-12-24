---
id: computer-networks/distributed-systems/consistent-hashing
title: Consistent hashing
summary: Spreading keys over servers so that adding or removing one moves few keys, with the ring, its load balance and virtual nodes.
prerequisites: [algorithms-and-data-structures/data-structures/hash-tables]
tags: [distributed-systems, hashing, load-balancing]
aliases: [hashing consistente, hash ring]
references:
  - title: "Computer Networks: A Systems Approach, Overlay Networks"
    author: Larry Peterson and Bruce Davie
    url: https://github.com/SystemsApproach/book/blob/master/applications/overlays.rst
    license: CC-BY-4.0
    note: Checked the circle of identifiers, the comparison with modulo hashing, local changes when a server fails and the per-key ranking of servers used by CARP.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [hash table](../../algorithms-and-data-structures/data-structures/hash-tables.md) with $n$ buckets puts key $k$ in bucket $h(k) \bmod n$. Now let the buckets be servers, each holding part of a large cache or database. Any client can compute which server has a key, without asking a central directory. The trouble starts when a server is added or breaks: $n$ changes, and with it the bucket of most keys. Inside one machine, a table that grows copies its entries once in a while and nobody minds. Between machines, the same step sends most of the data across the network, or leaves a cache in which most requests miss.

Consistent hashing removes $n$ from the formula. Servers and keys are both hashed onto the same circle, and a key belongs to the first server met going clockwise. A new server then takes over only the stretch of circle just before it, and all other keys stay where they were.

## What goes wrong with the remainder

Take a hash value $x$ that is equally likely to have each remainder modulo $n(n+1)$, and go from $n$ to $n+1$ servers. The key stays only if

$$
x \bmod n = x \bmod (n+1).
$$

The numbers $n$ and $n+1$ have no common factor, so by the Chinese remainder theorem each pair of remainders $(a, b)$, with $0 \le a < n$ and $0 \le b < n+1$, comes from exactly one residue of $x$ modulo $n(n+1)$. The pairs with $a = b$ number $n$, out of $n(n+1)$. The fraction of keys that stay is therefore $1/(n+1)$, and a fraction $n/(n+1)$ moves. Going from 10 to 11 servers moves about 91% of the keys.

How few could move? If the new server is to hold its fair share, $1/(n+1)$ of the keys must go to it. No balanced scheme can move less. The remainder does exactly the opposite: it keeps that fraction and moves the rest.

## The ring

Let $h$ map strings to the integers $0, \dots, M-1$, with $M$ large, for instance $2^{64}$, and regard these as positions on a circle where $0$ follows $M-1$. Each server $s$ has the position $h(s)$, computed from its name or address. The **successor** of a position $p$ is the first server found at $p$ or after it, clockwise, wrapping past zero if necessary. A key $k$ is stored on the successor of $h(k)$.

Equivalently, a server owns the arc from the previous server's position (excluded) to its own (included). Some descriptions assign a key to the nearest server in either direction instead. The arcs then end halfway between servers, but the argument is the same.

**Adding a server** at position $p$ cuts one arc in two. Keys between the previous server and $p$ now have the newcomer as successor; the successor of every other key is unchanged. **Removing a server** merges its arc with the next one, so only the keys it held move, all to its successor. In both cases no key moves between two servers that were present before and after.

## A small ring by hand

Let $M = 100$ and suppose that the servers land at A = 12, B = 37 and C = 81. These positions, and those of eight keys, are invented for the example: 5, 20, 33, 45, 50, 78, 90, 97.

Server A owns positions 82 to 99 and 0 to 12, so it holds 90, 97 and 5. Server B owns 13 to 37, with keys 20 and 33. Server C owns 38 to 81, with keys 45, 50 and 78.

![Two rings with positions 0 to 99 running clockwise. On the left three servers own the arcs that end at their positions. On the right server D joins at 62 and takes the first part of the arc of C: keys 45 and 50, drawn as filled squares, move to it, and the other six keys keep their server.](../../../figures/computer-networks/distributed-systems/consistent-hashing-ring.svg)

Server D joins at 62 and takes positions 38 to 62, hence keys 45 and 50. Two keys of eight have moved, which is one quarter, the fair share of a fourth server. With remainders, going from $x \bmod 3$ to $x \bmod 4$ would keep 50 (remainder 2 both times) and 97 (remainder 1 both times) and move the other six.

If B now fails, keys 20 and 33 go to D, the next server clockwise. The other servers notice nothing.

## How many keys move, and how even the load is

Treat the positions of the servers as independent and uniform on the circle. After a server has been added there are $n+1$ positions, and by symmetry each owns the same expected fraction of the circle. So the newcomer receives on average $1/(n+1)$ of the keys: consistent hashing reaches the minimum computed above, *on average*.

A single ring can be far from the average. With $N$ random points, scale the circle to length 1 and let $L$ be the length of the arc that ends at a given point. That arc is longer than $x$ if the other $N-1$ points all miss the stretch of length $x$ before it, which has probability $(1-x)^{N-1}$. Hence

$$
E[L] = \int_0^1 (1-x)^{N-1}\dd x = \frac1N, \qquad
E[L^2] = \int_0^1 2x(1-x)^{N-1}\dd x = \frac{2}{N(N+1)} .
$$

The variance is $\frac{2}{N(N+1)} - \frac{1}{N^2} = \frac{N-1}{N^2(N+1)}$. The standard deviation divided by the mean is $\sqrt{(N-1)/(N+1)}$, close to 1 when $N$ is large. Fluctuations are as large as the share itself, so some servers hold several times the load of others.

## Virtual nodes

The remedy is to place each server at $v$ points instead of one, for example at the hashes of `s3#0`, `s3#1`, and so on. These points are called **virtual nodes**. A server's share is now the sum of $v$ arcs out of $N = nv$.

To find its spread we need $E[L_i L_j]$ for two different arcs. The arcs sum to 1, so the expected square of their sum is 1:

$$
N \cdot \frac{2}{N(N+1)} + N(N-1)\,E[L_iL_j] = 1
\quad\Longrightarrow\quad E[L_iL_j] = \frac{1}{N(N+1)} .
$$

The share $S$ has mean $v/N = 1/n$ and mean square $\frac{2v + v(v-1)}{N(N+1)} = \frac{v(v+1)}{N(N+1)}$. Subtracting $v^2/N^2$ and dividing by the squared mean gives

$$
\frac{\sigma_S}{E[S]} = \sqrt{\frac{n-1}{nv+1}} \approx \frac{1}{\sqrt v} \quad \text{for large } n .
$$

For $v = 1$ this is the earlier result with $N = n$. With 10 servers it gives 90% for $v = 1$, 30% for $v = 10$, 9.5% for $v = 100$ and 3% for $v = 1000$.

Virtual nodes help twice more. When a server fails, its $v$ arcs pass to several different successors if there are enough servers, instead of doubling the load of one neighbour. And a machine with twice the capacity can be given twice as many points.

## A working ring

The positions are kept in a sorted array and the successor is found by binary search, so a lookup takes $O(\log (nv))$ comparisons and no message.

```python
from bisect import bisect_left
from hashlib import sha256
from collections import Counter

def h(text):
    return int.from_bytes(sha256(text.encode()).digest()[:8], "big")   # 0 .. 2**64 - 1

class Ring:
    def __init__(self, servers, v):
        self.points = sorted((h(f"{s}#{i}"), s) for s in servers for i in range(v))

    def lookup(self, key):
        i = bisect_left(self.points, (h(key), ""))
        return self.points[i % len(self.points)][1]       # past the end: back to the start

keys = [f"user{i}" for i in range(20000)]
ten = [f"s{i}" for i in range(10)]
print("  v   smallest  largest  moved")
for v in (1, 10, 100, 1000):
    old, new = Ring(ten, v), Ring(ten + ["s10"], v)
    before = {k: old.lookup(k) for k in keys}
    load = Counter(before.values())
    moved = sum(before[k] != new.lookup(k) for k in keys) / len(keys)
    shares = [load[s] / len(keys) for s in ten]
    print(f"{v:4}   {min(shares):7.1%}  {max(shares):7.1%}  {moved:.1%}")
```

```output
  v   smallest  largest  moved
   1      0.9%    22.7%  0.5%
  10      4.6%    14.4%  10.5%
 100      8.7%    11.2%  10.4%
1000      9.4%    10.6%  8.7%
```

The first two columns are the shares of the least and most loaded of ten servers, where the ideal is 10%. The last is the fraction of keys that move when an eleventh joins, with an average of $1/11 \approx 9.1\%$ over random rings. In the first row only 0.5% move, which is not good news: the new server landed just after another one and gets almost no work.

## Common mistakes

**Changing the hash between processes.** All clients must compute the same positions. Python's built-in `hash` on strings is randomised at each start by default, so two processes would build different rings.

**Expecting the ring to move data.** It only says who owns a key. When D joins, somebody must copy 45 and 50 from C, and until then D must be able to say that it does not have them yet. Clients that hold different lists of servers also disagree for a while about the owner of some keys.

**Expecting it to cure hot keys.** The calculation balances the number of keys. If one key receives half of all requests, its server is overloaded however many virtual nodes there are.

**Counting virtual nodes as replicas.** To survive failures, a store often keeps each key on the next $r$ servers along the ring. These must be $r$ *different* machines, so further points of a server already chosen are skipped.

## Relatives and uses

Another way to the same end needs no circle: for each key $k$, compute $h(k, s)$ for every server $s$ and choose the largest value. Removing a server affects only the keys for which it came first, and these scatter over all the others. The cost is $n$ hash evaluations per lookup. The Cache Array Routing Protocol for web caches is based on this idea.

Consistent hashing is used to divide objects among web caches, in peer-to-peer networks where no machine knows all the others, and in databases spread over many servers. Which copy to believe when replicas of a key differ is a separate question, treated in [consensus](consensus.md) and in the [CAP theorem](cap-theorem.md).
