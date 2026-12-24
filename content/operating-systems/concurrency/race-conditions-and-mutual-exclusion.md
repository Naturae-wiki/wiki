---
id: operating-systems/concurrency/race-conditions-and-mutual-exclusion
title: Race conditions and mutual exclusion
summary: Results that depend on timing, the critical sections in which they arise, and how a lock built on an atomic instruction protects them.
prerequisites: [operating-systems/processes-and-scheduling/threads]
tags: [operating-systems, concurrency, locks, synchronisation]
aliases: [corse critiche, mutua esclusione, sezione critica]
references:
  - title: "Operating Systems and Middleware, chapter Synchronization and Deadlocks"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked races and invariants, POSIX mutexes, the spinlock with atomic exchange, busy waiting and queuing mutexes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two flatmates share a fridge. One sees that there is no milk and goes out to buy some. While they are at the shop the other comes home, looks in the fridge, and goes out too. Each acted sensibly on what they saw, and now there are two cartons. The mistake lies in the gap between looking and acting, during which the world changed.

[Threads](../processes-and-scheduling/threads.md) of one process share memory, and they are in the position of the flatmates. A **race condition** exists when the correctness of a result depends on the relative timing of threads that the program does not control. The scheduler may stop a thread between almost any two instructions, and on several processors the threads really do run at once. The program therefore has to be right for every possible timing, and not just for the likely ones.

## A lost update

Let `count` be shared, and let threads A and B each execute `count = count + 1`. On many processors that line is compiled into three steps: load `count` into a register, add 1 to the register, store the register into `count`. Each thread has registers of its own. Starting from 5, this order is possible:

| Step | Thread A | Thread B | A's register | B's register | `count` |
|---|---|---|---|---|---|
| 1 | load | | 5 | | 5 |
| 2 | | load | 5 | 5 | 5 |
| 3 | add | | 6 | 5 | 5 |
| 4 | store | | 6 | 5 | 6 |
| 5 | | add | 6 | 6 | 6 |
| 6 | | store | 6 | 6 | 6 |

Two increments were executed and the counter rose by one. B computed from a value that was out of date by the time it was used.

How special is this order? Take the steps as indivisible, executed one at a time in some interleaving. Choosing which 3 of the 6 positions belong to A gives $\binom{6}{3} = 20$ interleavings. The result is 7 only if the second thread to load does so after the first has stored, which means that one thread finishes before the other begins. That leaves 2 interleavings out of 20. The remaining 18 give 6.

![Each path from the lower left to the upper right corner is one interleaving. The solid path runs A and then B; the dashed one is the order of the table. A path gives the wrong result exactly when it enters the shaded region, and only the two paths along the border avoid it.](../../../figures/operating-systems/concurrency/lost-update.svg)

This does not mean that the error occurs 90% of the time. Interleavings are not equally likely: a thread usually executes many thousands of instructions between interruptions. On one processor the error may appear once in millions of runs, and that is worse, because tests pass.

Repetition widens the range. The program below follows every interleaving of two threads that each add 1 to a counter $n$ times, starting from 0, and collects the possible final values.

```python
def outcomes(n):
    # state: counter, then (steps done, register) for each thread
    start = (0, (0, 0), (0, 0))
    todo, seen, finals = [start], {start}, set()
    while todo:
        x, *threads = todo.pop()
        if all(done == 3 * n for done, _ in threads):
            finals.add(x)
        for k, (done, reg) in enumerate(threads):
            if done == 3 * n:
                continue
            y = x
            if done % 3 == 0:
                reg = x                       # load
            elif done % 3 == 1:
                reg += 1                      # add
            else:
                y = reg                       # store
            after = threads.copy()
            after[k] = (done + 1, reg)
            state = (y, *after)
            if state not in seen:
                seen.add(state)
                todo.append(state)
    return sorted(finals)

for n in (1, 2, 4):
    print(n, outcomes(n))
```

```output
1 [1, 2]
2 [2, 3, 4]
4 [2, 3, 4, 5, 6, 7, 8]
```

With four increments each the total can be 2 instead of 8. One thread loads 0 and is suspended while the other performs three increments; it then stores 1. The other loads that 1 for its last increment and is suspended in turn, until the first has finished; its delayed store writes 2.

## Critical sections

The harm comes from the interval in which a thread relies on a shared value that others may change. A **critical section** is a stretch of code that accesses shared data and must not overlap in time with any other section accessing the same data. (Sections that only read could safely overlap one another; a plain lock excludes them too.) **Mutual exclusion** is the requirement that at most one thread at a time be inside.

It helps to think of an **invariant**, a statement about the data that should hold whenever nobody is working on them: the counter equals the number of increments completed, or the sum of the accounts is constant. An operation may break the invariant for a moment, as long as it restores it before finishing. If operations run one after another, each finds the invariant true and leaves it true. If they overlap, one may start from the broken intermediate state of another. This is why even a thread that only *reads* may need protection: an auditor adding up two accounts halfway through a transfer sees money missing.

A good solution has two further properties besides mutual exclusion. If the section is free and some threads want it, one of them gets in (**progress**). And no thread waits while others go in ahead of it an unlimited number of times (**bounded waiting**).

## Locks

A **lock**, or **mutex**, is an object with two operations. `lock` waits until the mutex is free and takes it; `unlock` releases it. Each critical section on the same data starts by locking the same mutex and ends by unlocking it. In C with POSIX threads:

```c
#include <pthread.h>
#include <stdio.h>

long count = 0;
pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;

void *work(void *arg) {
    for (int i = 0; i < 1000000; i++) {
        pthread_mutex_lock(&m);
        count = count + 1;              /* critical section */
        pthread_mutex_unlock(&m);
    }
    return NULL;
}

int main(void) {
    pthread_t a, b;
    pthread_create(&a, NULL, work, NULL);
    pthread_create(&b, NULL, work, NULL);
    pthread_join(a, NULL);
    pthread_join(b, NULL);
    printf("%ld\n", count);
    return 0;
}
```

```output
2000000
```

In the figure, the lock forbids the shaded region. Without the two calls the C language gives the program no defined meaning at all, since two threads access a variable without synchronisation and at least one writes; totals below two million are a typical outcome.

## Building a lock

The obvious attempt uses a variable `busy`, initially 0.

```text
lock:    while busy = 1: do nothing
         busy := 1
unlock:  busy := 0
```

It repeats the error it should cure. Two threads can both see 0 before either writes 1, and both enter. Testing and setting are separate steps, just as looking in the fridge and buying milk were.

Hardware provides the way out: an **atomic** instruction, which reads and writes a memory location with no other access to it in between, on any processor. One of them is *exchange*, which stores a value and returns the old one.

```text
lock:    repeat
             old := exchange(busy, 1)
         until old = 0
unlock:  busy := 0
```

Mutual exclusion follows. Since exchanges on `busy` take place one at a time, only one thread can be the one that turns a given 0 into 1. The others receive 1 and go on trying. The variable stays 1 until the holder unlocks, so between a successful `lock` and the matching `unlock` no other `lock` succeeds. There is progress as well: when `busy` is 0, the next exchange succeeds. Bounded waiting is missing, because an unlucky thread may keep arriving second.

A real implementation must also keep the compiler and processor from moving the protected accesses outside the lock. Library locks do so.

## Spinning or sleeping

The lock above is a **spinlock**: waiting consumes processor time. The alternative is to ask the kernel to block the thread and wake it when the mutex is released. That costs switches. Suppose blocking and resuming take $10\unit{\mu s}$ together. If the holder needs another $0.2\unit{\mu s}$, spinning is cheaper; if it needs $5\unit{ms}$, spinning wastes 500 times the cost of blocking. Spinning makes sense for very short sections with the holder running on another processor. With a single processor, spinning merely delays the holder, which cannot advance until the waiting thread is interrupted. Many library mutexes try briefly and then sleep.

Kernels on one processor have another option, disabling interrupts, which prevents preemption. It is not available to user programs, and does nothing about other processors.

## Common mistakes

- **Locking in some places only.** A mutex is a convention. It does not guard the data against code that never calls `lock`.
- **Different locks for the same data.** Two sections that hold different mutexes can overlap.
- **Protecting the steps instead of the operation.** If the balance is checked under the lock, the lock is released, and the withdrawal then takes the lock again, two threads may both pass the check. Test and action belong in one section.
- **Fixing timing with a delay.** A `sleep` makes the bad order rarer and does not exclude it.
- **Sections that are too long.** Work done while holding a lock is work that other threads cannot overlap if they need the lock too. Slow operations are better done outside.

A mutex answers the question of who may enter. It does not let a thread wait for a condition, such as "there is something in the buffer"; that is the task of [semaphores and monitors](semaphores-and-monitors.md). And as soon as a thread holds one lock while requesting another, a [deadlock](deadlock.md) becomes possible.
