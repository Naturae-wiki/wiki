---
id: computer-networks/distributed-systems/conflict-free-replicated-data-types
title: Conflict-free replicated data types
summary: Data that can be changed on every copy at once and still converge, because copies are merged by a least upper bound that ignores order and repetition.
prerequisites: [computer-networks/distributed-systems/replication-and-consistency-models, discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders]
tags: [distributed-systems, replication, consistency]
aliases: [tipi di dati replicati senza conflitti, CRDT]
references:
  - title: "Conflict-free replicated data type"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Conflict-free_replicated_data_type
    license: CC-BY-SA-4.0
    note: Checked the merge conditions, the delivery conditions of operation-based types, and the counters and sets described here.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two people edit the same shopping list on their phones, both offline. Each phone must accept changes at once, without asking the other. When the phones meet again, they have to agree on one list. A system could pick one copy and discard the other, which loses work, or ask a person to resolve the conflict. A conflict-free replicated data type, or CRDT, takes a third way: the data is stored in such a form that any two copies can be merged automatically, and the result does not depend on who merges with whom, in which order, or how often.

The trick is to store more than the visible value. A copy also remembers enough of its history for the merge to tell "I have not heard of this change" from "I have heard of it and it was undone".

## What convergence requires

Each machine holding a copy is a **replica**. A user reads and updates the nearest replica, and replicas send each other their states from time to time. In the terms of [replication and consistency models](replication-and-consistency-models.md), this is a form of eventual consistency with a stronger promise, called **strong eventual consistency**: two replicas that have received the same set of updates are in equivalent states, immediately and without further negotiation.

A **state-based** CRDT consists of a set of states with a [partial order](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md) $\le$, read as "contains no more information than", and satisfies two conditions.

1. Any two states $x$ and $y$ have a least upper bound, their **join** $x \sqcup y$, and merging computes it.
2. Each update moves a state upwards: if an update turns $x$ into $x'$, then $x \le x'$.

A set in which every two elements have a join is called a join-semilattice. The join has three properties, which follow from its definition. It is commutative, because the upper bounds of $x$ and $y$ are those of $y$ and $x$. It is associative, because both ways of bracketing give the least element above all three. It is idempotent, $x \sqcup x = x$, because $x$ is the least element that is at least $x$.

## Why the replicas agree

Let all replicas start in the same state $s_0$, below every other reachable state. For an update $u$, write $p(u)$ for the state of the replica just after it performed $u$. Say that a replica has *received* $u$ if it performed $u$ or merged a state from a replica that had received it.

**Claim.** The state of a replica that has received the updates $u_1, \dots, u_k$ is $s_0 \sqcup p(u_1) \sqcup \dots \sqcup p(u_k)$.

The proof is by induction on the events of the run. At the start no update has been received and the state is $s_0$.

If a replica in state $s$ performs $u$, its new state is $p(u)$. By condition 2, $s \le p(u)$, so $p(u) = s \sqcup p(u)$. Since $s$ was the join over the earlier updates, the new state is the join over those and $u$.

If a replica merges a received state, the result is the join of two such joins. Associativity and commutativity allow the terms to be regrouped, and idempotence removes a term that occurs twice. What remains is the join over the union of the two sets of updates.

The expression depends on the set of updates alone. Two replicas that received the same set are therefore in the same state. The proof never used the order of messages, and a message that arrives twice adds nothing. A lost message does no harm either, as long as some later state gets through, since the later state includes the earlier one.

## A counter by hand

Suppose three replicas A, B and C count visits. Storing one number does not work. If A holds 2 and B holds 1, adding them when they merge gives 3, but adding again when the message is repeated gives more, and taking the maximum gives 2 and loses a visit.

The **grow-only counter** stores one entry per replica. A replica increments only its own entry, the value is the sum of the entries, and merging takes the maximum in each position. The order is entry by entry, and the maximum is its join.

A counts two visits, and its state is $(2,0,0)$. B counts one, $(0,1,0)$, then receives the state of A and obtains $(2,1,0)$, then counts another, $(2,2,0)$. C counts three, $(0,0,3)$, and receives the state of B: $(2,2,3)$. The value is 7, and there were indeed $2 + 2 + 3 = 7$ visits. If the old message $(2,0,0)$ from A now reaches C late, the maximum leaves $(2,2,3)$ unchanged.

![Three replicas of a grow-only counter, with time running to the right. Each box is the state after a local count or a merge. The delayed copy of A's first state reaches C last and changes nothing.](../../../figures/computer-networks/distributed-systems/crdt-counter.svg)

To count downwards as well, decreasing an entry would violate condition 2, and the maximum would bring the old value back. The **positive-negative counter** keeps two grow-only counters, one for increments and one for decrements, and its value is the difference of their sums. Both parts only grow, although the value can fall.

## Sets with removal

A set to which elements are only added merges by union. Removal needs more care: if one replica deletes milk and then merges with a replica that still has it, the union brings the milk back. The second replica cannot say whether it missed the deletion or added the milk later.

The simplest remedy is the **two-phase set**, which keeps a set of added elements and a set of removed ones, called **tombstones**. An element is present if it was added and not removed. Both sets merge by union, but an element that has been removed can never return.

The **observed-remove set** lifts that restriction. Every addition gets a fresh unique tag, and a removal puts into the tombstones just the tags that the replica can see at that moment. An element is present if it has a tag that is not a tombstone. Suppose both phones hold milk with tag a1. Phone A removes milk, while phone B, not knowing, adds milk again with tag b1. After merging, the tags are a1 and b1, the tombstones a1 alone, and milk is on the list. The concurrent addition wins, since the removal never saw it.

```python
class ObservedRemoveSet:
    def __init__(self, name):
        self.name, self.count = name, 0
        self.added, self.removed = set(), set()

    def add(self, item):
        self.count += 1
        self.added.add((item, f"{self.name}{self.count}"))

    def remove(self, item):
        self.removed |= {p for p in self.added if p[0] == item}

    def merge(self, other):
        self.added |= other.added
        self.removed |= other.removed

    def value(self):
        return sorted({item for item, tag in self.added - self.removed})

a, b = ObservedRemoveSet("a"), ObservedRemoveSet("b")
a.add("milk"); a.add("bread"); b.merge(a)
a.remove("milk"); a.remove("bread")
b.add("milk")
a.merge(b); b.merge(a); b.merge(a)
print(a.value(), b.value())
```
```output
['milk'] ['milk']
```

Bread disappears, because no addition was concurrent with its removal. The repeated merge at the end has no effect.

## Sending operations instead of states

Sending a whole state is wasteful when it is large and the change is small. An **operation-based** CRDT broadcasts the update itself, for example "add milk with tag b1". The burden moves to the network layer: each operation must reach every replica without loss or duplication, usually in causal order, so that a removal does not arrive before the addition it refers to. [Logical clocks](logical-clocks.md) can enforce that order. Operations that are concurrent may still arrive in different orders at different replicas, so they must commute.

## Common mistakes and limits

**Convergence is not correctness.** All replicas end in the same state, but it need not be the state a user wanted. Whether an addition or a removal wins is a design decision hidden in the data type.

**Global conditions cannot be protected.** Suppose an account holds 100 and two replicas each accept a withdrawal of 80. A positive-negative counter converges perfectly, to $-60$. Rules such as "never below zero" need coordination, for instance through [consensus](consensus.md), or a budget divided among the replicas in advance.

**History takes space.** Tombstones and counter entries accumulate. In the simple form above, a tombstone can be discarded safely only when every replica is known to have received it. Otherwise a stale copy may bring the element back.

**Identifiers must be unique.** If two replicas shared one counter entry, the maximum would hide one of two concurrent increments. A replica restored from an old backup under its old name can cause the same fault.

**Timestamps are a different bargain.** A register that keeps the value with the latest timestamp also converges, if ties are broken in a fixed way, but one of two concurrent writes is silently dropped.

## Where it fits

By the [CAP theorem](cap-theorem.md), a store that answers on both sides of a network partition cannot be linearisable. CRDTs accept that and make the reconciliation afterwards mechanical. Consensus makes the opposite choice: replicas agree on one order before answering, and a minority side has to wait. Sequences with uniquely identified positions extend the same idea to collaborative text editing.
