---
id: databases/database-systems/concurrency-control
title: Concurrency control in databases
summary: Making simultaneous transactions behave as if run one after another, with precedence graphs, two-phase locking and several versions of each row.
prerequisites: [databases/database-systems/transactions, operating-systems/concurrency/deadlock]
tags: [databases, concurrency, transactions, locking]
aliases: [controllo della concorrenza, serializzabilità, two-phase locking]
references:
  - title: "Operating Systems and Middleware, chapter Transactions"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/transactions.tex
    license: CC-BY-SA-3.0
    note: Checked conflicts, equivalence by swaps, the two-phase locking rules, read committed, snapshot isolation and its failure to be serialisable.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A database that ran one [transaction](transactions.md) at a time would be simple and correct, but one slow transaction would hold up everybody, and the processor would sit idle during each disk access. So databases interleave the steps of many transactions. Most interleavings are harmless, because the transactions touch different rows. Some produce results that no one-at-a-time execution could give.

Concurrency control is the part of the system that lets the first kind happen and prevents the second. It can make a transaction wait before a dangerous step, or let it go ahead on its own version of the data and cancel it if a conflict appears.

## Schedules and conflicts

Reduce each transaction to the reads and writes it performs. Write $r_1(A)$ for a read of item $A$ by transaction $T_1$ and $w_1(A)$ for a write. A **schedule** is a sequence containing all the actions of several transactions, each transaction's own actions in their original order. It is **serial** if the transactions do not overlap, and **serialisable** if its effect equals that of some serial schedule.

Two actions **conflict** if they belong to different transactions, concern the same item, and at least one is a write. The point of the definition is what it leaves out. Two neighbouring actions of different transactions that do *not* conflict can be swapped without anyone noticing: either they concern different items, or both are reads, and in both cases every read returns the same value as before and every item ends with the same value. If a schedule can be turned into a serial one by such swaps, it is called **conflict-serialisable**, and is therefore serialisable.

## The precedence graph

Conflicting pairs cannot change order, so each one says which transaction must come first. Draw a node for each transaction and an arrow $T_i \to T_j$ whenever some action of $T_i$ comes before a conflicting action of $T_j$. This is the **precedence graph**.

**Theorem.** A schedule is conflict-serialisable if and only if its precedence graph has no cycle.

*If there is a cycle.* Swaps never reverse a conflicting pair, so every schedule reachable by swaps has the same graph. In a serial schedule all arrows point from earlier transactions to later ones, which makes a cycle impossible. So no serial schedule can be reached.

*If there is no cycle.* Then some transaction $T$ has no incoming arrow; otherwise, walking backwards along arrows from any node, we would eventually repeat a node, since there are finitely many, and this would be a cycle. No action of another transaction that comes before an action of $T$ conflicts with it. Hence the first action of $T$ can be swapped step by step to the front, then the second to the place after it, and so on, until all of $T$ comes first. The rest of the schedule has a graph without cycles and one transaction fewer. Repeating the argument gives a serial schedule.

## An example

Transaction $T_1$ moves 20 from account $A$ to $B$, and $T_2$ pays interest on both. Each update is a read followed by a write. Compare two interleavings:

```python
def precedence(schedule):
    actions = [(a[0], a[1], a[2]) for a in schedule.split()]        # kind, transaction, item
    return {(t, u) for i, (k, t, x) in enumerate(actions)
                   for (l, u, y) in actions[i + 1:]
                   if t != u and x == y and "w" in (k, l)}

print(sorted(precedence("r1A w1A r2A w2A r1B w1B r2B w2B")))
print(sorted(precedence("r1A w1A r2A w2A r2B w2B r1B w1B")))
```

```output
[('1', '2')]
[('1', '2'), ('2', '1')]
```

In the first schedule $T_1$ precedes $T_2$ on both accounts. The graph has one arrow, and swapping the middle parts, which concern different accounts, gives "all of $T_1$, then all of $T_2$". In the second schedule $T_1$ is first on $A$ and second on $B$. The two arrows form a cycle. With 100 in each account and 10% interest, the first ends with the correct total of 220 and the second with 218.

![The two interleavings with their conflicts on each account and the resulting precedence graphs. In the upper one all conflicts point from T1 to T2, so the order T1, T2 explains the result. In the lower one account B demands the opposite order, and the graph has a cycle.](../../../figures/databases/database-systems/precedence-graphs.svg)

The test is sufficient but not necessary for a correct result. If both transactions merely added amounts to $A$ and $B$, the second schedule would give the same balances as a serial one, because additions commute. A system that sees only reads and writes cannot know this.

## Two-phase locking

A database does not know the schedule in advance, so it needs a rule that can be applied while transactions run. The classic one uses locks on the items. A **shared** lock permits reading and can be held by several transactions at once; an **exclusive** lock permits writing and excludes every other lock on the same item. A transaction that asks for a lock incompatible with those held by others waits.

Locking alone is not enough: if $T_1$ released $A$ before locking $B$, the bad schedule above would still be possible. **Two-phase locking** adds one requirement: *a transaction acquires no lock after it has released one*. It has a growing phase and then a shrinking phase.

**Why it works.** For each transaction let $p$ be the moment at which it obtains its last lock. If the graph has an arrow $T_i \to T_j$, caused by a conflict on an item $x$, then $T_i$ and $T_j$ needed incompatible locks on $x$, so $T_i$ released its lock before $T_j$ obtained its own (or upgraded a shared one to exclusive). Since $T_i$ had already obtained all its locks when it released one,

$$
p_i < \text{release of } x \text{ by } T_i < \text{lock of } x \text{ by } T_j \le p_j .
$$

Every arrow therefore goes from a smaller $p$ to a larger one, and a cycle would give $p_1 < p_1$. The graph has no cycle, and the transactions are equivalent to a serial execution in the order of their values of $p$.

In practice exclusive locks, and often all locks, are kept until commit or rollback. This **strict** form also prevents another transaction from reading a value that is later rolled back.

In the example, $T_1$ locks $A$ and $T_2$ has to wait for it. $T_1$ goes on to update $B$ and commits, and then $T_2$ runs: a serial execution, produced by waiting. But suppose that $T_2$ starts with $B$. Then $T_1$ holds $A$ and waits for $B$, while $T_2$ holds $B$ and waits for $A$. This is a [deadlock](../../operating-systems/concurrency/deadlock.md). Databases usually detect the cycle of waits, or give up after a time limit, and roll one transaction back.

## Rows that do not exist yet

Locks on rows cannot protect a row that is not there. $T_1$ counts the bookings for a room, finds none, and prepares to add one. $T_2$ does the same. Neither finds a row to lock, and the room is booked twice. A row that appears in a repeated search because someone inserted it is called a **phantom**. The cure is to lock what was searched and not only what was found: a range of keys in an index, including the gaps between the keys, or the entire table.

## Several versions of each row

With locks, a long report that reads a million rows blocks everyone who wants to change them. **Multiversion concurrency control** avoids this. A write does not replace the old value but adds a new version, marked with the time at which its transaction commits. A transaction reads from the **snapshot** taken when it began: for each row, the latest version committed before that moment, plus its own changes. Readers do not wait for writers, and writers do not wait for readers. Versions that no transaction can see any more are removed later.

Two writers of the same row still need a rule. Under **snapshot isolation**, a transaction that writes a row which another one has changed and committed since the snapshot is aborted. This prevents lost updates. The program below keeps the versions as (commit time, value) pairs:

```python
versions = {"A": [(0, 60)], "B": [(0, 60)]}
clock = 0

class Transaction:
    def __init__(self):
        self.start, self.writes = clock, {}
    def read(self, x):
        if x in self.writes:
            return self.writes[x]
        return [value for time, value in versions[x] if time <= self.start][-1]
    def commit(self):
        global clock
        if any(versions[x][-1][0] > self.start for x in self.writes):
            return "aborted"
        clock += 1
        for x, value in self.writes.items():
            versions[x].append((clock, value))
        return "committed"

def withdraw(t, x, amount):                 # rule: A + B must not become negative
    if t.read("A") + t.read("B") >= amount:
        t.writes[x] = t.read(x) - amount

for x, y in [("A", "A"), ("A", "B")]:
    versions, clock = {"A": [(0, 60)], "B": [(0, 60)]}, 0
    t1, t2 = Transaction(), Transaction()
    withdraw(t1, x, 100)
    withdraw(t2, y, 100)
    print(t1.commit(), t2.commit(), {k: v[-1][1] for k, v in versions.items()})
```

```output
committed aborted {'A': -40, 'B': 60}
committed committed {'A': -40, 'B': -40}
```

The bank allows one account to go below zero as long as the sum does not. In the first run both withdrawals of 100 are from $A$, and the second to commit is aborted. In the second run they are from different accounts. Each transaction sees $60 + 60 \ge 100$, no row is written twice, both commit, and the sum is $-80$. One after the other, the second would have been refused.

This anomaly is called **write skew**. Each transaction read an item that the other changed, so each must come before the other in any equivalent serial order: a cycle again. Snapshot isolation is therefore weaker than serialisability, although it allows no dirty and no nonrepeatable reads. Some systems restore full serialisability by also watching for such patterns of reads and writes and aborting a transaction when they appear.

## Common mistakes

**Assuming the strongest level.** Many databases run by default at *read committed*, in which shared locks are released right after the read, or a new snapshot is taken for each statement. Serialisability usually has to be requested.

**Thinking that serialisable means a particular order.** Any serial order is allowed, not necessarily that in which the transactions began.

**Having no retry.** Under locking a transaction may be a deadlock victim; with versions it may fail at a write or at commit. In both cases the whole transaction must be repeated, including its reads.

**Holding a transaction open while a person thinks.** Its locks stay, or old versions cannot be removed.

Waiting suits frequent conflicts, since cancelled work is wasted; versions suit many readers and rare conflicts. Both rely on being able to undo a transaction, which is the task of the log described on the page about write-ahead logging and recovery.
