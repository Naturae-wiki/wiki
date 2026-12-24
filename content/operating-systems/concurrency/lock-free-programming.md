---
id: operating-systems/concurrency/lock-free-programming
title: Lock-free programming
summary: Sharing data between threads with atomic instructions instead of locks, so that a stopped thread cannot block the others.
prerequisites: [operating-systems/concurrency/race-conditions-and-mutual-exclusion, computer-architecture/memory-and-parallelism/memory-consistency-models]
tags: [concurrency, threads, atomic-operations]
aliases: [programmazione lock-free, sincronizzazione non bloccante, non-blocking synchronisation]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, chapter on synchronization"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/Operating-Systems-and-Middleware--Supporting-Controlled-Interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked the definition of compare-and-set, the motivation for avoiding blocking, and the role of garbage collection.
  - title: "The RISC-V Instruction Set Manual, unprivileged part, atomic instructions"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/zalrsc.adoc
    license: CC-BY-4.0
    note: Checked the ABA problem, the counter remedy and the comparison with load-reserved and store-conditional.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A lock protects shared data by making threads wait. If the thread that holds the lock is suspended by the scheduler, everybody who needs the lock waits with it, although the processor may be free. Lock-free programming avoids this by never entering a state in which one thread owns the data. A thread prepares its change privately and then publishes it with a single atomic instruction, on the condition that nobody else has changed the data in the meantime. If somebody has, the thread throws its preparation away and tries again.

## Compare-and-swap

The tool that makes this possible is the compare-and-swap instruction, CAS for short, also called compare-and-set or compare-and-exchange. Given a memory location, an expected value and a new value, it does the following as one indivisible step: it reads the location, and if the content equals the expected value it stores the new value and reports success; otherwise it changes nothing and reports failure. If two threads attempt a CAS on one location with the same expected value, and each new value differs from it, then the second finds the location already changed and fails, unless somebody has put the old value back in between.

Some processors offer a pair of instructions instead. A load-reserved reads a location and registers an interest in it, and the matching store-conditional succeeds only if no other processor has written there since. The pair can be used to build a CAS.

Most lock-free updates have the same shape: read the current value, compute the new one from it, and attempt the CAS; repeat from the start on failure. The following C function adds an amount to a counter but never lets it pass a limit, something a plain atomic addition cannot do in one step.

```c
#include <stdatomic.h>
#include <stdbool.h>
#include <stdio.h>

atomic_int sold = 97;

bool sell(int k, int limit) {
    int old = atomic_load(&sold);
    do {
        if (old + k > limit) return false;
        /* on failure, old is replaced by the value found in memory */
    } while (!atomic_compare_exchange_weak(&sold, &old, old + k));
    return true;
}

int main(void) {
    bool a = sell(2, 100), b = sell(2, 100), c = sell(1, 100);
    printf("%d %d %d, sold = %d\n", a, b, c, atomic_load(&sold));
}
```
```output
1 0 1, sold = 100
```

The test of the limit and the addition are safe together because the CAS confirms, at the moment of the write, that `sold` still has the value on which the test was made. The word `weak` means that the operation may also fail without a reason, which is harmless inside a loop.

## An interleaving by hand

Let the counter hold 97, with a limit of 100, and let threads P and Q both try to sell 2. Both read 97 and both find that 99 is allowed. Q runs its CAS first: the location holds 97, as expected, so it becomes 99. Now P runs its CAS with expected value 97. The location holds 99, so nothing is written, the attempt fails and P's `old` becomes 99. P repeats the test, finds that 101 exceeds the limit, and returns false. With a separate load and store instead of the CAS, P would have written 99 as well, and four units would have been sold while the counter recorded two. This is the lost update described in [race conditions and mutual exclusion](race-conditions-and-mutual-exclusion.md).

## What lock-free promises

The word has a precise meaning. An implementation is **lock-free** if, whenever threads keep taking steps, some operation completes after a finite number of steps in the whole system, no matter which threads are delayed or stopped. It is **wait-free** if every operation completes after a finite number of its own steps. Wait-freedom implies lock-freedom, and the converse fails.

The function `sell` is lock-free. Leave aside failures without a reason: a CAS in P then fails only if the location has changed since P last read it, and the location changes only through a successful CAS, that is, through a completed sale. So each failure of one thread is paid for by the success of another. It is not wait-free, because P could in principle lose every race while the others keep selling and, with a large limit, repeat for as long as they do.

A spinlock built from atomic instructions is not lock-free, even though it uses CAS and never calls the operating system. If its holder is stopped inside the critical section, the others spin without completing anything for as long as it is stopped. The absence of a lock object in the source code is therefore not the criterion; progress is. Lock-free code using no locks at all also cannot [deadlock](deadlock.md), since no thread waits for a resource held by another.

## The ABA problem

A CAS compares values. It cannot see that a location was changed and then changed back. Consider a stack kept as a linked list, with `head` pointing to node A, A to B and B to C. To pop, a thread reads `head`, reads the next node, and runs a CAS on `head` from A to B.

Suppose P has read A and B and is then suspended. Q pops A, pops B, frees B, and pushes A again. The stack is now A followed by C. When P resumes, `head` contains A, exactly as expected, so its CAS succeeds and sets `head` to B, a node that has been freed. Node C can now be reached only through this freed node, if at all, and the next pop reads memory that may have been given to another purpose.

![The stack before, during and after the failure: thread P plans to move the head from A to B, thread Q meanwhile leaves A followed by C, and P's compare-and-swap still succeeds and points the head to the freed node B.](../../../figures/operating-systems/concurrency/aba-problem.svg)

One remedy stores a version counter beside the pointer, increments it at every change, and compares both with a double-width CAS. In the example P expects (A, 7) but finds (A, 10), after three changes, and fails correctly. A counter of finite width can wrap around, so it must be wide enough for this to be out of the question in practice. Load-reserved and store-conditional avoid the problem differently, since they watch for writes and not for values. In a language with garbage collection, a node is not reused while P still holds a reference to it, which removes the problem if each push creates a new node. Without a collector, the program needs its own rule for when a removed node may be freed.

## Memory order

Atomicity alone is not enough when a pointer publishes other data. A thread that fills in a node and then links it must ensure that a reader who sees the link also sees the contents. In C this requires at least release order on the publishing write and acquire order on the read. The atomic operations used above default to sequentially consistent order, which includes both guarantees and is the right starting point. Weaker orders are an optimisation that needs an argument from the memory model.

## Common mistakes

Two atomic operations in a row are not one atomic operation: if `sell` had tested the limit and then called an atomic addition, two threads could both pass the test. Another mistake is to change data in place and use the CAS only as a final signal, because other threads can see the half-finished change; the change must be prepared in private memory.

It is also wrong to expect that lock-free code is faster by nature. Under heavy contention many attempts fail and their work is wasted, while the cache line holding the location travels between the cores. A mutex with a short critical section is often simpler and quick enough. Lock-free structures are worth their difficulty where a delayed thread must not hold up the rest, for instance when an interrupt or signal handler shares data with the code it interrupts. For most programs the best use of this page is to choose a tested library queue or counter and to understand what it guarantees. Where threads need to wait for a condition, [semaphores and monitors](semaphores-and-monitors.md) remain the natural tool.
