---
id: computer-architecture/memory-and-parallelism/memory-consistency-models
title: Memory consistency models
summary: Which orders of reads and writes other cores may observe, and the fences that restore order.
prerequisites: [computer-architecture/memory-and-parallelism/multicore-processors-and-cache-coherence, operating-systems/concurrency/race-conditions-and-mutual-exclusion]
tags: [computer-architecture, concurrency, memory]
aliases: [modelli di consistenza della memoria, sequential consistency, barriere di memoria]
references:
  - title: "The RISC-V Instruction Set Manual: RVWMO Memory Consistency Model"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/rvwmo.adoc
    license: CC-BY-4.0
    note: Checked the definition of a memory model, the global memory order, preserved program order, fences, acquire and release.
  - title: "The RISC-V Instruction Set Manual: Memory Model Explanatory Material"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/mm-explanatory.adoc
    license: CC-BY-4.0
    note: Checked litmus tests, store buffers and the forwarding of a buffered store to a load of the same core.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program with several threads is usually imagined as one sequence of steps, in which the threads take turns in some unknown order. Real processors do not keep this promise. To avoid waiting for memory, a core may let a read overtake an earlier write, and another core that watches the shared variables can notice. A **memory consistency model** is the contract that says which results are possible: for each read, which values it may return. The programmer uses it to know where extra instructions are needed, the hardware designer to know which short cuts are allowed.

It is not the same as [cache coherence](multicore-processors-and-cache-coherence.md). Coherence concerns one location: all cores agree on the order of the writes to it. Consistency concerns the order of accesses to *different* locations, about which coherence says nothing.

## The reference: sequential consistency

A machine is **sequentially consistent** if the result of every execution is one that could be obtained by putting all the memory operations of all cores in a single order, in which

1. the operations of each core appear in the order of its program, and
2. each read returns the value of the last write to the same location before it.

This is the picture of threads taking turns. A small program used to test a model is called a **litmus test**. The best known is *store buffering*, with $x = y = 0$ at the start:

| core 0 | core 1 |
|---|---|
| write $x = 1$ | write $y = 1$ |
| read $y$ into $r_0$ | read $x$ into $r_1$ |

Under sequential consistency $r_0 = r_1 = 0$ is impossible. If $r_0 = 0$, the read of $y$ comes before the write $y = 1$ in the single order. By the order of the two programs,

$$
(x = 1) < (\text{read } y) < (y = 1) < (\text{read } x)
$$

so the read of $x$ comes after $x = 1$ and returns 1. The case $r_1 = 0$ is symmetrical.

## Why hardware breaks it

A write that misses in the cache can take a hundred cycles or more, because the core must first obtain the block for itself. The program does not need to wait: a write returns no value. The core therefore puts the write in a **store buffer**, a small queue, and goes on. Its own later reads look in the buffer first, so within a single thread nothing seems out of order. Other cores can't see the buffer.

Now the forbidden result appears. Both cores place their writes in their buffers, both read the other variable from the caches and find 0, and then the buffers are emptied. As seen from memory, each read has overtaken the write that precedes it.

![Store buffering in time: each core puts its write in a private buffer and reads the other variable before either write reaches memory, so both reads return 0; with a fence, each read waits until the buffer is empty.](../../../figures/computer-architecture/memory-and-parallelism/store-buffer-litmus.svg)

The caches are perfectly coherent throughout. The values have not entered them yet.

## Counting the outcomes

The example is small enough to explore completely. In the simulation below a write goes into the buffer of its core, and emptying the oldest entry is a separate step that may happen at any time. Without buffers, a write goes straight to memory. A fence `F` can be executed only when the buffer is empty.

```python
def outcomes(programs, buffered):
    results = set()
    def step(pcs, buffers, memory, regs):
        moved = False
        for c, program in enumerate(programs):
            if buffers[c]:                                  # oldest write reaches memory
                moved = True
                (var, val), *rest = buffers[c]
                b = buffers[:c] + (tuple(rest),) + buffers[c+1:]
                step(pcs, b, {**memory, var: val}, regs)
            if pcs[c] == len(program): continue
            op, *args = program[pcs[c]]
            if op == "F" and buffers[c]: continue           # the fence waits
            moved = True
            b, m, r = buffers, memory, regs
            if op == "W" and buffered:
                b = buffers[:c] + (buffers[c] + (tuple(args),),) + buffers[c+1:]
            elif op == "W":
                m = {**memory, args[0]: args[1]}
            elif op == "R":                                 # own buffer first, then memory
                r = {**regs, args[1]: {**memory, **dict(buffers[c])}[args[0]]}
            step(pcs[:c] + (pcs[c] + 1,) + pcs[c+1:], b, m, r)
        if not moved: results.add(tuple(v for _, v in sorted(regs.items())))
    step((0,) * len(programs), ((),) * len(programs), {"x": 0, "y": 0}, {})
    return sorted(results)

plain = [[("W", "x", 1), ("R", "y", "r0")], [("W", "y", 1), ("R", "x", "r1")]]
fenced = [[p[0], ("F",), p[1]] for p in plain]
print("no buffers    ", outcomes(plain, False))
print("store buffers ", outcomes(plain, True))
print("with fences   ", outcomes(fenced, True))
```

```output
no buffers     [(0, 1), (1, 0), (1, 1)]
store buffers  [(0, 0), (0, 1), (1, 0), (1, 1)]
with fences    [(0, 1), (1, 0), (1, 1)]
```

The pairs are $(r_0, r_1)$. Buffers add exactly the outcome $(0, 0)$, and the fences remove it again.

## Stronger and weaker models

The model of the simulation is close to **total store order**, or TSO, the model of x86 processors for ordinary memory. Of the four pairs of accesses to different locations in program order, read-read, read-write, write-write and write-read, TSO relaxes only the last.

ARM processors and the basic RISC-V model are **weaker**: by default all four pairs may be seen in another order when the locations differ and nothing else connects the two accesses. This allows more freedom, for example for a write that hits in the cache to finish before an older one that misses. Some orders are still kept. In RISC-V, for instance, a write remains behind an earlier access to the same address, and a read whose address was computed from an earlier read stays after it.

The difference shows in a second litmus test, *message passing*. One core writes the data and then a flag; the other waits for the flag and then reads the data.

| core 0 | core 1 |
|---|---|
| write data $= 42$ | read flag, repeat until it is 1 |
| write flag $= 1$ | read data |

Under TSO core 1 always gets 42, because the writes leave the buffer in order and the reads are performed in order. Under a weaker model it may get the old value, for either of two reasons: the flag may become visible before the data, or core 1 may read the data early, before it has seen the flag. Both sides have to be repaired. Repairing one is not enough.

## Fences, acquire and release

A **fence** orders the accesses before it with respect to those after it. In RISC-V the two kinds are written out: `fence w, w` keeps earlier writes before later writes, and `fence rw, rw` orders all. Message passing needs `fence w, w` between the writes and `fence r, r` between the reads. Store buffering needs the more expensive order from writes to reads, `fence w, r` or stronger.

Often it is clearer to attach the order to the access that carries the signal:

- a **release** write is seen only after everything that precedes it in the program;
- an **acquire** read comes before everything that follows it.

If the acquire read obtains the value written by the release, then whatever was written before the release is visible after the acquire. This is what a lock does: taking it is an acquire, freeing it a release, so that the changes made in one [critical section](../../operating-systems/concurrency/race-conditions-and-mutual-exclusion.md) are visible in the next. Accesses outside may move into the section, but none may move out. Acquire and release alone do not repair store buffering, since they leave a release write followed by an acquire read of another location unordered, unless the model gives them a stronger meaning.

## The compiler takes part

Compilers reorder too. A compiler that sees a loop reading an ordinary variable may read it once and keep it in a register. Languages therefore have a memory model of their own. In C, C++ and Java the central rule is this: if a program has no **data races**, meaning conflicting accesses by two threads without synchronisation, it behaves as if it were sequentially consistent, provided the synchronisation uses locks or the default atomic operations. The compiler inserts the fences that the target processor needs. In C and C++ a data race on ordinary variables makes the behaviour of the program undefined.

For most programmers this is the practical conclusion: use locks or atomic variables for all shared data, and the simple picture of threads taking turns is valid.

## Common mistakes

**"It works on my machine."** Message passing with plain accesses compiled as written is correct on x86 and may fail on ARM. Tests rarely show it, because the bad order needs unlucky timing.

**Taking a fence for a flush of the cache.** A fence orders the accesses of the core that executes it. It does not send data to other cores and does not make a write arrive sooner; coherence delivers the value.

**Using `volatile` in C for threads.** It makes the compiler perform each access, but creates neither atomicity nor an order for the hardware.

**Thinking that relaxed means unpredictable.** Even weak models give firm guarantees for a single thread, for a single location and across fences.

## Connections

Reordering is a natural product of [out-of-order execution](../processors/out-of-order-execution.md) and of write buffers. Lock-free data structures depend on the choice of fences, and [semaphores and monitors](../../operating-systems/concurrency/semaphores-and-monitors.md) hide it.
