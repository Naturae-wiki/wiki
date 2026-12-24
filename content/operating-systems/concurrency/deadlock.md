---
id: operating-systems/concurrency/deadlock
title: Deadlock
summary: Processes or threads waiting for each other forever, the four conditions behind it, and the ways to prevent, avoid or detect it.
prerequisites: [operating-systems/concurrency/semaphores-and-monitors, discrete-mathematics/graph-theory/graphs]
tags: [operating-systems, concurrency, locks, graphs]
aliases: [stallo, blocco critico]
references:
  - title: "Operating Systems and Middleware, chapter Synchronization and Deadlocks"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked the four conditions, resource ordering, resource allocation graphs, detection and rollback. The book does not treat avoidance.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Four cars reach a crossroads at the same moment, one from each side, and each moves forward until the next car is in its way. All four are in the crossroads, none can advance, and none can move out of the way without another moving first. No engine has failed. The drivers simply each hold a piece of road and wait for the next.

A **deadlock** is this situation among threads or processes: a set of them in which each waits for something that only another member of the set can provide. It differs from a slow program in that waiting longer does not help. What follows speaks of threads and locks, but the same reasoning covers processes, files, printers or places in a buffer.

## How two correct threads block each other

A transfer between bank accounts has to change two balances. Following the rules of [mutual exclusion](race-conditions-and-mutual-exclusion.md), it takes the locks of both accounts first:

```text
transfer(from, to, amount):
    lock(from.mutex)
    lock(to.mutex)
    from.balance := from.balance - amount
    to.balance   := to.balance + amount
    unlock(to.mutex)
    unlock(from.mutex)
```

Thread 1 executes `transfer(X, Y, 100)` and thread 2 executes `transfer(Y, X, 250)`. In most runs one finishes before the other needs anything. But this order is possible:

1. thread 1 locks X;
2. thread 2 locks Y;
3. thread 1 requests Y and blocks, because thread 2 holds it;
4. thread 2 requests X and blocks, because thread 1 holds it.

Neither will ever run again, so neither will release its lock. The code contains no race: every access to a balance is protected. It is the protection that has caused the problem. As with races, the bad timing is rare, and testing seldom reveals it.

## The four conditions

A deadlock over resources requires all of the following at once.

1. **Mutual exclusion**: a resource is held in a way that excludes others.
2. **Hold and wait**: a thread keeps what it has while it waits for more.
3. **No preemption**: a resource cannot be taken away; its holder must release it.
4. **Circular wait**: there are threads $T_1, \dots, T_k$ such that each $T_i$ waits for a resource held by $T_{i+1}$, and $T_k$ waits for one held by $T_1$.

A system in which any one of the four is impossible cannot deadlock in this way.

## The picture as a graph

Waiting can be drawn as a directed [graph](../../discrete-mathematics/graph-theory/graphs.md), the **resource allocation graph**. Its vertices are the threads and the resources. Assume that a thread which is not blocked will in time finish and release what it holds. An arrow from a resource to a thread means "is held by"; an arrow from a thread to a resource means "waits for".

*If every resource has a single unit, held by one thread at most, and a blocked thread waits for one resource, a deadlock exists exactly when the graph has a directed cycle.*

In one direction, suppose there is a cycle. Each thread on it waits for a resource whose only unit is held by the next thread, which is itself blocked. None can be the first to move, so the wait is permanent. In the other direction, suppose a set of threads is deadlocked. Start from one of them, go to the resource it wants, then to the holder. That holder must be blocked too and belong to the set, or it would release the resource. Continue in the same way. The set is finite, so some thread is reached twice, and the path between the two visits is a cycle.

With several identical units the second half still holds, but a cycle no longer proves a deadlock, because a unit may be freed by a thread outside it.

![Left, T1, T2 and T3 form a cycle, and T4 is stuck behind them although it is not on the cycle. Right, resource S has two units, shown as dots. There is a cycle through T1 and T2, but T3 waits for nothing; when it ends, its unit of S goes to T1, and then T2 can continue.](../../../figures/operating-systems/concurrency/resource-allocation-graphs.svg)

## Prevention

Prevention designs the system so that one condition cannot arise.

Breaking **circular wait** is the most useful method for locks. Number all the locks, and require each thread to request them in increasing order. *Then no cycle of waiting threads can form.* Suppose there were one, and let $L_i$ be the number of the lock that $T_i$ waits for. That lock is held by $T_{i+1}$, which is waiting for $L_{i+1}$. By the rule $T_{i+1}$ requests only locks with larger numbers than those it holds, so $L_i < L_{i+1}$. Going round the cycle, $L_1 < L_2 < \dots < L_k < L_1$, which is impossible.

For the transfer it is enough to lock the account with the smaller number first, whichever way the money goes. If X has number 1 and Y number 2, both threads request X first. One gets it; the other waits holding nothing. If the two accounts can be the same one, the code must also avoid locking it twice.

Breaking **hold and wait** means requesting everything in one step, or releasing everything before asking for more. The needs must be known in advance, and resources are occupied longer than necessary. Breaking **no preemption** is feasible when the state of a resource can be saved, as with the processor or memory, but not for a lock guarding a half-finished update. **Mutual exclusion** disappears if the data are never modified, or if each thread works on its own copy.

## Avoidance

Avoidance allows all four conditions but refuses the requests that could lead to trouble. Each thread declares beforehand the maximum it may ever hold. A state is **safe** if the threads can be put in an order in which each can be given its maximum, finish and return everything, using what is free at that point.

Let there be 10 identical units.

| Thread | Holds | Maximum | May still ask for |
|---|---|---|---|
| A | 4 | 8 | 4 |
| B | 2 | 4 | 2 |
| C | 1 | 7 | 6 |

Seven units are held, so 3 are free. B can be satisfied and returns its units, leaving $3 + 2 = 5$ free. Then A can, leaving $5 + 4 = 9$; then C. The state is safe.

Now C asks for 2 units. Three are free, so the request could be granted, but look at the state that would follow. One unit would be free, while A may ask for 4, B for 2 and C for 4. If all did, none could be satisfied. The state is unsafe, and C has to wait. A request by C for 1 unit is granted: with 2 free, B can finish, giving 4, then A, giving 8, then C, which may still want 5.

In the test it does not matter which thread is chosen when several could finish. Completing one only increases the free units, so a thread that could finish before still can afterwards. If the procedure gets stuck, no other choice would have saved it.

This is the **banker's algorithm**. An unsafe state is not a deadlock: the threads may never ask for their maximum. The algorithm is cautious and sometimes makes a thread wait for nothing. It is little used in general-purpose systems, because programs rarely know their maximum needs.

## Detection and recovery

The third approach lets deadlocks happen and looks for them. The system records who holds each lock and what each blocked thread wants. As each thread waits for one lock with one holder, following the arrows leaves no choices:

```python
def find_deadlock(holder, wants):
    """holder: lock -> thread; wants: blocked thread -> lock."""
    for start in wants:
        path, thread = [], start
        while thread in wants and thread not in path:
            path.append(thread)
            thread = holder.get(wants[thread])
        if thread in path:
            return path[path.index(thread):]      # drop the way into the cycle
    return None

holder = {"J": "T1", "K": "T2", "L": "T3"}
print(find_deadlock(holder, {"T4": "J", "T1": "K", "T2": "L", "T3": "J"}))
print(find_deadlock(holder, {"T4": "J", "T1": "K", "T2": "L"}))
```

```output
['T1', 'T2', 'T3']
None
```

The first call is the left graph of the figure. The search began at T4 and rightly left it out of the cycle. In the second call T3 is not blocked, and all the others will have their turn.

Finding the cycle is the easy part. To break it, one thread must give up its locks, and any data it had half changed must be restored. Database systems can do this, since they are able to undo an incomplete transaction and start it again; many of them therefore detect deadlocks. A general-purpose operating system usually cannot undo what a program has done, and leaves the matter to the programmer.

## Common mistakes

- **Looking only at locks.** Two processes that each wait for the other to read from a full [pipe](../processes-and-scheduling/interprocess-communication.md) are deadlocked without a mutex in sight. A thread that waits on a [semaphore](semaphores-and-monitors.md) while holding the lock needed by the thread that should signal it is another case.
- **Ordering some of the locks.** One function that takes them in a different order is enough to spoil the guarantee.
- **Confusing deadlock with starvation.** A starved thread waits because others keep being preferred, and would proceed if they stopped. In a deadlock nobody in the set proceeds.
- **Retrying in step.** Threads that give up their locks on failure and try again at once may repeat the same collision indefinitely, active but without progress. This is a **livelock**; waiting a random time before the new attempt makes it unlikely to last.

The later page on concurrency control in databases returns to detection, and to the choice of the transaction to be sacrificed.
