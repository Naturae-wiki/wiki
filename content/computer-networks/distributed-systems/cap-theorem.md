---
id: computer-networks/distributed-systems/cap-theorem
title: CAP theorem
summary: When the network splits, a replicated store must give up either consistency or availability. The precise statement, its short proof and what it does not say.
prerequisites: [computer-networks/distributed-systems/consensus]
tags: [distributed-systems, replication, consistency]
aliases: [teorema CAP, teorema di Brewer, Brewer's theorem]
references:
  - title: "CAP theorem"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/CAP_theorem
    license: CC-BY-SA-4.0
    note: Checked the three definitions, the dates of Brewer's conjecture and of the Gilbert-Lynch proof, Brewer's remark on "two out of three" and PACELC.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people hold the two copies of a shared notebook and keep them equal by telephone. One day the line is dead, and somebody asks the first to write a new entry and the second to read the latest one. The second person has two options: read out what is in the notebook, which may be out of date, or say "I cannot answer until the line is back". There is no third option, because nothing in the room tells them whether the other copy has changed.

The CAP theorem is this observation made precise. When a network splits a replicated store into parts that cannot talk, the store must either sometimes give outdated answers or sometimes give none.

## Three words with exact meanings

The three letters stand for ordinary words used in a technical sense. Consider a store that holds a single value, with operations *write(v)* and *read*, kept by several nodes that exchange messages.

**Consistency (C)** means that the store behaves as if there were one copy. Each operation appears to take effect at one instant between its start and its end, and a read returns the value of the most recent write in that order. This property is called **linearisability**. One consequence is all we shall need: if a write has finished before a read begins, and there are no other writes, the read must return the written value.

**Availability (A)** means that every request received by a node that has not failed is eventually answered, and an error message does not count as an answer. No time limit is set, but "try again later" is not allowed.

**Partition tolerance (P)** means that the system must keep its promises even if the network loses any number of messages between nodes. A **partition** is the case in which the nodes fall into groups and all messages between different groups are lost.

**Theorem.** In a network with at least two nodes that may lose messages, no algorithm for a read-write store guarantees both consistency and availability in every execution.

Eric Brewer presented this as a conjecture in 2000, and Seth Gilbert and Nancy Lynch proved it in 2002.

## The proof

Suppose an algorithm guarantees both. Split the nodes into two non-empty groups $G_1$ and $G_2$, let the initial value be $v_0$, and let every message between the groups be lost. Compare two executions.

1. *Nothing is written.* A client reads at a node of $G_2$. By availability the read ends, and by consistency it returns $v_0$, the only value the store has ever held.
2. *A value is written first.* A client writes $v_1 \ne v_0$ at a node of $G_1$. By availability the write ends, although no message crosses the split. After that, a client reads at the same node of $G_2$. By availability this read ends too.

What can the nodes of $G_2$ observe? In both executions they start in the same state, receive no message from $G_1$ and get the same read request. (If they have clocks, let the read arrive at the same time in both.) They can therefore behave in the same way in both, and the read in the second execution returns $v_0$. But the write of $v_1$ had finished before the read began, so consistency demands $v_1$. This contradicts the assumption, and no such algorithm exists.

The same argument covers an algorithm that uses random numbers: a run of $G_2$ that is possible in the first execution is possible in the second.

![Two executions side by side, with time running downwards. On the left nothing is written and the node in group 2 correctly answers v0. On the right v1 is written in group 1 and the message about it is lost at the partition. The events seen by group 2 are identical, so it answers v0 again, which is now wrong.](../../../figures/computer-networks/distributed-systems/cap-proof.svg)

## What a store can do during a split

Take three replicas N1, N2 and N3 of an account balance of 100, and let a fault cut off N3 from the other two. During the split one client at N1 asks to withdraw 80, and another at N3 asks to withdraw 70. (A withdrawal reads the balance and then writes a new one.)

**Give up availability (CP).** Each operation needs a majority of all replicas, two of three. N1 reaches N2, sees 100, and records 20 on both. N3 reaches nobody and refuses, or waits. After the repair N3 receives the balance 20, and the second client can be told that the money is not there. This is how systems built on [consensus](consensus.md) behave. In Raft, a leader cut off with a minority cannot commit anything, and to answer a read safely it must first make sure that it is still the leader.

**Give up consistency (AP).** Each node answers from its own copy. N1 records 20 and N3 records 30, both clients get their money, and 150 has been paid out of 100. After the repair the store has two versions and must reconcile them. Keeping the one with the later time stamp would leave 20 or 30 and forget a withdrawal. If the nodes record *operations* rather than balances, merging gives $100 - 80 - 70 = -50$. No withdrawal is forgotten, but the bank has lent money that it did not decide to lend.

| | clients at N1 and N2 | client at N3 | after the repair |
|---|---|---|---|
| CP | served, correct | refused or kept waiting | nothing to reconcile |
| AP | served | served, possibly from old data | conflicts to merge |

Neither is right in general. For seats on a flight or a lock, a refusal is usually better than a wrong answer. For a shopping basket, the opposite holds: accept the change at every node, and take the union of the two baskets later.

A typical promise of AP stores is **eventual consistency**: if writes stop and messages get through again, all replicas eventually hold the same value. It says nothing about what a read returns in the meantime.

## Why "two out of three" misleads

The theorem is often drawn as a triangle from which one picks two corners. That suggests three kinds of system, one of which, CA, never has to deal with partitions. But a partition is an event, not a feature to choose. If the nodes communicate over a network that can lose messages, a split may happen, and the design has some behaviour in that case, whether or not anybody planned it. Brewer himself wrote in 2012 that the formula is misleading, because the sacrifice is needed only while a partition lasts.

The choice is also finer than a label on a product. One store can treat different operations differently, for example with majority reads for payments and local reads for comments. And many systems are neither CP nor AP: a store that answers from old copies *and* stops accepting writes when its main node is out of reach has given up both.

## Without a partition there is still a price

Suppose the network works but the replicas are on two continents, with a round trip of 100 ms. If the node in Europe answers a read without asking anybody, it may miss a write that has just finished in America, unless that write waited for Europe before finishing; if it asks, the client waits. One of the two operations has to be slow. So a store pays for consistency with **latency** even on good days. The summary PACELC states both halves: if there is a partition (P), choose between availability (A) and consistency (C); else (E), between latency (L) and consistency (C).

The two halves are closely related, since a node cannot tell a lost message from a slow one. In practice it waits for some time-out and then either refuses or answers from what it has: that is the choice in the theorem.

## Common mistakes

**Confusing the two consistencies.** The C of a database transaction (ACID) means that the rules of the application hold, for example that no balance is negative. The C of CAP is about replicas looking like one copy.

**Reading "available" as "rarely down".** A majority system that is reachable for almost all its clients almost all the time is not available in the sense of the theorem, since a node in the minority does not answer. Conversely, a CAP-available store is allowed to be very slow.

**Mixing it up with the impossibility of consensus.** The Fischer-Lynch-Paterson theorem assumes that messages do arrive in the end, though with no bound on the delay, and that a process may crash, and it rules out guaranteed termination of a decision by a deterministic algorithm. CAP lets messages be lost for ever and asks every live node for an answer, a stronger demand, which makes the proof much shorter.

## Where it leads

How operations are grouped safely on one machine is the subject of the page on [transactions](../../databases/database-systems/transactions.md), and [non-relational databases](../../databases/database-systems/non-relational-databases.md) differ among themselves partly in the side they take here. [Consistent hashing](consistent-hashing.md) decides which nodes hold the replicas in the first place.
