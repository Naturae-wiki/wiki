---
id: computer-networks/distributed-systems/logical-clocks
title: Logical clocks
summary: Ordering events on machines without a common clock, with Lamport and vector clocks.
prerequisites: [computer-networks/network-foundations/packet-switching, discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders]
tags: [distributed-systems, causality, partial-orders]
aliases: [orologi logici, orologi vettoriali, Lamport timestamps]
references:
  - title: "Vector clock"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vector_clock
    license: CC-BY-SA-4.0
    note: Checked the update rules, the comparison of vectors, the relation to Lamport's scalar clocks of 1978 and the names of Fidge and Mattern.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people edit the same shared document on two laptops. Did the second edit take the first into account, or were they made independently, so that somebody must merge them? Comparing the times shown by the laptops is a poor test: clocks drift, and messages that synchronise them arrive after [delays that vary](../network-foundations/packet-switching.md). A laptop two seconds behind can stamp a reply earlier than the message it answers.

Often the hour is not needed at all. The useful question is whether one event *could have influenced* another. Influence travels in two ways: forward in time inside one machine, and along messages between machines. Logical clocks are counters that follow these two paths and ignore physical time.

## Happened before

Consider a fixed set of processes. Each performs a sequence of events: local steps, sending a message, receiving a message. The relation $a \to b$, read "$a$ happened before $b$", is the smallest relation satisfying three rules:

1. if $a$ and $b$ are events of the same process and $a$ comes first, then $a \to b$;
2. if $a$ is the sending of a message and $b$ its receipt, then $a \to b$;
3. if $a \to b$ and $b \to c$, then $a \to c$.

So $a \to b$ means that there is a path from $a$ to $b$ along process lines and messages. Since a message is never received before it is sent, no path returns to its start. The relation is irreflexive and transitive: a strict [partial order](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md).

It is partial because two different events may have no path either way. Then they are **concurrent**, written $a \parallel b$. Concurrent does not mean simultaneous. It means that neither could have known of the other. Nor is concurrency transitive: $a \parallel b$ and $b \parallel c$ may hold while $a \to c$.

## Lamport clocks

Leslie Lamport proposed in 1978 that each process keep one integer counter, initially 0, and follow these rules:

- before each event, add 1 to the counter; the new value is the timestamp $L$ of the event;
- a message carries the timestamp of its sending;
- on receipt, first raise the counter to the timestamp in the message if that is larger, then add 1 as for any event.

These rules guarantee the **clock condition**: if $a \to b$, then $L(a) < L(b)$. Along a process the counter only grows, and a receipt gets a value at least one more than the timestamp of the sending. A path from $a$ to $b$ is a chain of such steps, and $L$ increases at each one.

The converse is false. From $L(a) < L(b)$ we may conclude only that $b \not\to a$. The two events may well be concurrent.

If a total order is needed, compare the pairs $(L, \text{process number})$ lexicographically. Two events of one process never share a value of $L$, so there are no ties, and by the clock condition the result extends $\to$. All machines can compute the same order, which is enough to agree, for example, on who gets a shared resource next. The order between concurrent events is arbitrary, though: it follows from the counters and says nothing about who was really first.

## Vector clocks

A single number loses information because it does not say *whose* events have been counted. With $n$ processes, a **vector clock** gives each process a list of $n$ counters. Process $i$ keeps $V$, initially all zeros:

- before each event, it adds 1 to its own entry $V[i]$, and the event gets a copy of $V$;
- a message carries the vector of its sending;
- on receipt of a vector $M$, it replaces each entry $V[j]$ by $\max(V[j], M[j])$ and also adds 1 to $V[i]$ for the receipt.

The key fact is what the entries count: **$V(e)[j]$ is the number of events of process $j$ that are $e$ itself or happened before $e$.** This holds by induction along the partial order. A local event or a sending sees what its predecessor on the same process saw, plus itself. A receipt sees the union of what its predecessor saw and what the sending saw. For each $j$ both are initial segments of process $j$'s sequence, because whoever sees the fifth event of $j$ sees the first four as well. The union of two initial segments is the longer one, hence the maximum.

Write $V(a) \le V(b)$ if every entry of $V(a)$ is at most the corresponding entry of $V(b)$, and $V(a) < V(b)$ if they also differ. Then

$$
a \to b \iff V(a) < V(b).
$$

If $a \to b$, everything seen by $a$ is seen by $b$, so $V(a) \le V(b)$; and $b$ counts itself while $a$ does not count $b$, so they differ. Conversely, let $V(a) < V(b)$, where $a$ is event number $k$ of process $i$. Then $V(b)[i] \ge V(a)[i] = k$, so $b$ has seen at least the first $k$ events of process $i$, including $a$. As $b \ne a$, this means $a \to b$.

The proof also gives a shortcut: for distinct events, $a \to b$ exactly when $V(a)[i] \le V(b)[i]$, with $i$ the process of $a$. One comparison suffices.

## Eight events by hand

In the figure, process P1 performs $a$, sends a message at $b$ and receives one at $c$. P2 performs $d$, receives at $e$ and sends at $f$. P3 sends at $g$ and receives at $h$.

![Three processes with time running to the right and three messages. Each event shows its Lamport timestamp L and its vector timestamp. The blue events a, b, d and e happened before f, and their vectors are all below that of f.](../../../figures/computer-networks/distributed-systems/logical-clocks.svg)

At $e$, P2 has counter 1 and vector $(0,1,0)$ and receives $L = 2$, $(2,0,0)$. The Lamport timestamp becomes $\max(1,2)+1 = 3$. The vector becomes the maximum $(2,1,0)$ plus one in the second entry: $(2,2,0)$. It says that $e$ has behind it two events of P1, itself and one earlier event of P2, and nothing from P3.

Now compare $g$ and $f$. Lamport's values are 1 and 4, which suggests that $g$ came first. The vectors $(0,0,1)$ and $(2,3,0)$ are incomparable: the third entry is larger in the first, the others in the second. So $g \parallel f$. Events $c$ and $f$, with $L = 3$ and $L = 4$, are concurrent as well: $(3,0,1)$ against $(2,3,0)$.

The code applies the rule to every pair and counts how often Lamport timestamps differ although the events are concurrent.

```python
V = dict(a=(1,0,0), b=(2,0,0), c=(3,0,1), d=(0,1,0),
         e=(2,2,0), f=(2,3,0), g=(0,0,1), h=(2,3,2))
L = dict(a=1, b=2, c=3, d=1, e=3, f=4, g=1, h=5)

def before(x, y):
    return x != y and all(p <= q for p, q in zip(V[x], V[y]))

pairs = [(x, y) for x in V for y in V if x < y]
conc = [x + y for x, y in pairs if not before(x, y) and not before(y, x)]
print(len(pairs), "pairs,", len(conc), "concurrent:", *conc)
print("with different L:", *[p for p in conc if L[p[0]] != L[p[1]]])
```

```output
28 pairs, 11 concurrent: ad ag bd bg cd ce cf ch dg eg fg
with different L: bd bg cd cf ch eg fg
```

In 7 of the 11 concurrent pairs the Lamport timestamps suggest an order that does not exist.

## Costs, limits and common mistakes

A vector has one entry per process, and it travels with every message. With thousands of processes that is heavy, and processes that come and go complicate the indexing. The size is the price of the equivalence; one integer per event cannot provide it. Concurrent events would all need equal integers, and equality is transitive while concurrency is not: here $c \parallel e$ and $c \parallel f$, but $e \to f$.

- **Reading a Lamport timestamp as a cause.** A smaller value does not mean "influenced". It only excludes influence in the opposite direction.
- **Reading $\to$ as actual influence.** The relation records that influence was *possible*. An event may ignore everything that came before it.
- **Forgetting channels outside the system.** If one user telephones another between two events, the clocks do not see it, and events that are causally linked in the world may appear concurrent.
- **Trusting every process.** The argument assumes that processes follow the rules. One that lies about its vector destroys the guarantee.

Replicated stores use vectors of this kind to decide whether one version of a record replaces another or whether two versions conflict and must be merged. Total orders are the subject of [consensus](consensus.md), which has to work even when some of the machines stop.
