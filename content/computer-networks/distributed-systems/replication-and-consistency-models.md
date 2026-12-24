---
id: computer-networks/distributed-systems/replication-and-consistency-models
title: Replication and consistency models
summary: Keeping copies of data on several machines, and what readers are promised about their freshness, from linearisable to eventual consistency.
prerequisites: [computer-networks/distributed-systems/cap-theorem, computer-networks/distributed-systems/logical-clocks]
tags: [distributed-systems, replication, consistency]
aliases: [replicazione dei dati, modelli di consistenza, consistency models]
references:
  - title: The System Design Primer
    author: Donne Martin
    url: https://github.com/donnemartin/system-design-primer/blob/master/README.md
    license: CC-BY-4.0
    note: Checked strong consistency with synchronous copying and eventual consistency with asynchronous copying.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

You post a comment, the page reloads, and the comment is not there. A minute later it is. Nothing was lost: your comment was written to one copy of the data, and the page was read from another that had not yet heard of it.

Data is copied for good reasons. A copy survives when another machine breaks, several copies can answer more reads than one, and a nearby copy answers sooner. The price is that a change needs time to reach all copies, and during that time they differ. A **consistency model** is a contract that says which of these differences a program may observe. The [CAP theorem](cap-theorem.md) compares the strongest contract with availability. This page describes the ones between the strongest and the weakest.

## Ways to copy

In **leader-based** replication one copy, the leader, accepts all writes and sends them to the others, the followers, which apply them in the same order. The question is when the leader reports success to the client.

- **Synchronous**: after the followers have confirmed the write. When the client is told "done", every copy has it. A follower that is slow or dead holds up the writes.
- **Asynchronous**: at once. Writes are fast, but the followers lag behind, and if the leader breaks, the writes that it had not yet passed on may be lost even though they were confirmed.

Intermediate rules wait for some of the followers. Protocols of [consensus](consensus.md) wait for a majority and also settle who becomes the next leader.

In **multi-leader** replication several copies accept writes, for example one per continent. In **leaderless** replication the client, or a node acting for it, sends each write to several copies and reads from several. In both, two writes of the same item can happen without either knowing of the other, and there must be a rule to detect and merge them. [Vector clocks](logical-clocks.md) do the detecting.

## One write, several answers

A leader L has two followers. A write needs 10 ms to reach F1 and 50 ms to reach F2 (invented numbers), and replication is asynchronous. At first $x = 0$. At 10 ms the client W writes $x = 1$ at the leader, so F1 has the new value from 20 ms and F2 from 60 ms.

At 25 ms W reads $x$ at F2 and gets 0: its own write has disappeared. Another client, R, reads at F1 at 30 ms and gets 1, then at F2 at 45 ms and gets 0: for R, time runs backwards. At 70 ms R reads F2 again and gets 1. From 60 ms on, all copies agree.

![Copies of x on a leader and two followers over time. The write reaches follower F1 at 20 ms and F2 at 60 ms. Reads at F2 at 25 ms and 45 ms return the old value 0, although client W has already written 1 and client R has already read 1.](../../../figures/computer-networks/distributed-systems/replication-lag.svg)

Each of the two surprises breaks a specific promise, and each promise can be made separately.

## The strongest models

**Linearisability** demands that every operation appear to take effect at one instant between its start and its end, as if there were a single copy. If a write has finished before a read starts, the read returns that write or a later one. The execution above violates this twice: the leader confirms the write shortly after 10 ms, yet the reads at 25 and 45 ms return 0.

**Sequential consistency** drops the reference to real time. There must be one order of all operations, the same for everyone, in which each client's operations keep their own order and each read returns the latest write before it. Suppose A writes $x=1$, and afterwards, by the clock, B reads $x$ once and gets 0. This is not linearisable. It is sequentially consistent, since the order "B reads 0, A writes 1" explains all that the two clients saw.

It still excludes a good deal. Start with $x = y = 0$:

| client A | client B |
|---|---|
| write $x = 1$ | write $y = 1$ |
| read $y$, get 0 | read $x$, get 0 |

Is there a single order? A's read of $y$ gave 0, so it comes before B's write of $y$. B's write comes before B's read of $x$. That read gave 0, so it comes before A's write of $x$, and A's write comes before A's read of $y$. We are back where we started, so the operations would form a cycle, and no order exists. Yet this outcome arises naturally if A and B each write to a nearby copy and read from it before the news from the other arrives.

## Models in the middle

**Causal consistency** keeps only the order that matters for cause and effect. A write *causally precedes* an operation if the same client did it earlier, or if the operation read its value, or through a chain of such steps. This is the *happened before* relation of [logical clocks](logical-clocks.md), applied to reads and writes. Everyone must see causally related writes in that order; concurrent writes may be seen in different orders by different clients. If Bob reads Alice's question and answers it, nobody may see the answer without being able to see the question. The table above is allowed, since neither client had read the other's write.

Causal consistency can be offered while the network is split, provided that each client stays with a copy it can reach: a copy simply holds back a write until the writes on which it depends have arrived.

**Session guarantees** are promises to one client:

- **read your writes**: a read sees the client's own earlier writes, or something newer;
- **monotonic reads**: once a client has seen a value, it never sees an older one.

In the example W lost the first guarantee at 25 ms and R lost the second at 45 ms. Both are cheap to provide. The client remembers the position in the leader's log of the latest write it has made or seen, and a follower that has not reached that position waits or passes the read on. Keeping a client on one follower gives monotonic reads as long as that follower lives, but not read your writes, because the client writes to the leader.

**Eventual consistency** is the weakest of the usual promises: if writes stop and messages get through, all copies end up equal. It excludes neither of the surprises.

## Quorums

Without a leader, freshness can be obtained by counting. There are $N$ copies. A write is finished when $W$ of them have confirmed it, and a read asks $R$ copies and takes the value with the highest version number. If

$$
R + W > N,
$$

then the $W$ copies that have the write and the $R$ copies that are asked cannot be disjoint, for together they would be more than $N$. They share at least $R + W - N$ copies, so a read that begins after a write has finished meets its version. Taking the highest number is right only if a later write always gets a higher one. A writer can ensure this by first asking a set of copies that overlaps every write set for the highest number in use.

With $N = 3$ the choice $W = 2$, $R = 2$ gives an overlap of at least 1 and works with one copy down. The choice $W = 3$, $R = 1$ makes reads cheap, but one dead copy stops all writes. With $W = 1$, $R = 1$ we have $2 \le 3$: the read may ask one of the two copies that were missed.

The condition says nothing about a read that runs *during* a write. Suppose the new version has reached one copy out of three. A first reader asks that copy and another, and gets the new value. A second reader, starting later, asks the other two and gets the old one. This is not linearisable, although $R + W > N$. The repair is for a reader to write the newest version back to $W$ copies before it returns.

## Merging concurrent writes

When copies accept writes independently, equal contents at the end need a merging rule that gives the same result everywhere. *Last writer wins* keeps the version with the largest time stamp; copies converge, but one of two concurrent writes silently disappears. The alternative is to keep both and let the application merge them, or to use data types whose operations can be merged in any order. A counter is an example: each copy counts its own increments, a merge takes the maximum for each copy, and the value is the sum. If copy 1 has counted 3 and copy 2 has counted 4, every merge gives $(3, 4)$ and hence 7, however often and in whatever order the messages arrive.

## Common mistakes

**Mixing up the two kinds of consistency.** The C of the ACID [transactions](../../databases/database-systems/transactions.md) means that the rules of the data hold. Here consistency is about copies. Isolation of transactions is a third matter: linearisability speaks of single operations on single items.

**Thinking of eventual as "after a moment".** The promise has no time limit. The lag is often short, but it grows under load or during a fault.

**Taking replication for a backup.** A mistaken deletion is copied just as faithfully as everything else.

**Asking for the strongest model everywhere.** It costs waiting on every operation that must contact other copies. A count of views can lag; a seat on a flight should not be sold from an old copy.
