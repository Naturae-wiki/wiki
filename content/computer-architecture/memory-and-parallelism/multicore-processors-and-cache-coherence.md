---
id: computer-architecture/memory-and-parallelism/multicore-processors-and-cache-coherence
title: Multicore processors and cache coherence
summary: Several cores sharing memory, the protocols that keep their private caches consistent, and the traffic that sharing data costs.
prerequisites: [computer-architecture/memory-and-parallelism/cache-memory]
tags: [memory, cache, parallelism]
aliases: [coerenza della cache, processori multicore, protocollo MESI]
references:
  - title: "MESI protocol"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/MESI_protocol
    license: CC-BY-SA-4.0
    note: Checked the four states, the transitions for local and snooped requests, the write-back of a modified block and the gain of the exclusive state over MSI.
  - title: "Operating Systems and Middleware: Synchronization and Deadlocks"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked invalidation on a write, the block moving back and forth between two writers, and waiting on a lock with reads only.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A multicore processor contains several complete processors, called **cores**, on one chip. Each fetches and executes its own instructions, and all of them use the same main memory. To run at full speed each core needs its own cache, and that creates a problem. If two cores hold a copy of the same block and one of them changes it, the other copy is out of date, although nothing in that core has happened to say so. The hardware must make the copies behave as if there were one memory. The rule that achieves it resembles a rule for a shared document: any number of people may read it at once, but whoever wants to edit it must first take back all the other copies.

## Why several cores, and which caches they share

Power and heat limit the clock rate, and the instructions of a single program offer only limited opportunities to run side by side. Additional transistors can instead be spent on additional cores. This does not make a program faster by itself. The work must be divided into several streams of instructions, or there must be several programs to run.

In a common arrangement each core has private first-level and second-level caches, and all share a large third-level [cache](cache-memory.md). Private caches are small and close, hence quick, and one core's accesses do not get in the way of another's. The shared level uses its capacity flexibly and serves as a meeting point for data that pass between cores.

## What coherence demands

Suppose core 0 and core 1 have both read the variable $x = 5$, and core 0 then stores 6 in its own write-back cache. Without further measures core 1 goes on reading 5, perhaps for ever. Writing through to memory would not help, because core 1 does not look at the memory as long as its cache hits.

A memory system is **coherent** if, for each single location, the operations of all cores can be put in one order such that

1. the operations of each core appear in the order in which that core issued them, and
2. every read returns the value of the latest write before it in that order.

Most protocols obtain this by enforcing two rules on each block. At any moment there is either one core that may write it, with no other core allowed to read it, or any number of cores that may only read it (**single writer or multiple readers**). And when the right to write passes on, the latest contents pass on with it. Writes to a block then happen one after another, and each reader has a copy obtained after the last write.

## The MESI protocol

MESI adds a state to every block in each private cache.

- **Modified (M)**: this is the only cached copy, and it differs from memory.
- **Exclusive (E)**: this is the only cached copy, and it equals memory.
- **Shared (S)**: memory is up to date, and other caches may hold copies too.
- **Invalid (I)**: there is no usable copy here.

A core may read in M, E and S. It may write only in M, or in E, which then turns into M without telling anyone. Everything else needs a request, which the other caches must see:

- *Reading in I.* A read request goes out. A cache with the block in M supplies the data, memory is updated, and both end in S. A cache in E goes to S. If no other cache has a copy, the reader enters E.
- *Writing in S.* The data are present but the permission is missing. An invalidation request moves all other copies to I, and the writer enters M.
- *Writing in I.* One request asks for the block and for the invalidation of the other copies. If one of them was in M, its contents are handed over first.

Why distinguish E from S? A program that reads a variable and then updates it, with nobody else interested, would need two requests if the first read led to S. With E the write is silent. Private data, which are the majority in most programs, therefore cost no extra traffic.

## Worked example

Three cores access one block, which initially is in no cache; the memory holds the value 5. Follow the figure row by row with the rules above.

![States and values of one block in three caches during eight accesses. A bold entry belongs to the core that makes the access. After core 0 writes 6, memory still holds 5; it is updated when core 1 reads and forces the modified copy to be shared.](../../../figures/computer-architecture/memory-and-parallelism/mesi-trace.svg)

There are seven requests for eight accesses, and only the write from state E is free. In every row at most one cache is in M or E, and if one is, the other two are in I. That is the invariant of the protocol, and it can be checked rule by rule: a core enters M or E only when all others are in I or are being sent there, and any read by another core moves it down to S.

## Who hears the requests

In a **snooping** protocol the requests travel over a medium that all caches observe, such as a bus. Each looks at every request and reacts if it has the block. The medium also settles the order of writes: of two cores that want to write at the same time, one gets the bus first. This is simple, but every cache must look at everybody's traffic, and the bus becomes a bottleneck as cores are added.

A **directory** protocol keeps for each block a record of which caches have it. A request goes to the directory, which contacts only those concerned. With one bit per core, a block of 64 bytes and 64 cores, the record takes 64 bits for 512 bits of data, an eighth more storage, apart from the state. Many designs save by recording only blocks that are in some cache.

## False sharing

Coherence works on blocks, not on variables. Let core 0 increment a counter $a$ and core 1 a counter $b$, each 1000 times, taking turns. The two have nothing to do with each other. If they lie in the same block, however, the protocol treats them as shared data. The program counts the requests, with each increment a read followed by a write.

```python
def requests(block_of, accesses, cores=2):
    state = {}                              # (core, block) -> M, E or S
    count = 0
    for core, variable, write in accesses:
        b = block_of[variable]
        mine = state.get((core, b), "I")
        others = [(c, b) for c in range(cores) if c != core and (c, b) in state]
        if mine == "I" or (write and mine == "S"):
            count += 1
        if write:
            for o in others:
                del state[o]
            state[core, b] = "M"
        elif mine == "I":
            for o in others:
                state[o] = "S"
            state[core, b] = "S" if others else "E"
    return count

steps = [(core, "ab"[core], write) for _ in range(1000)
         for core in (0, 1) for write in (False, True)]
print("same block     ", requests({"a": 0, "b": 0}, steps))
print("separate blocks", requests({"a": 0, "b": 1}, steps))
```

```output
same block      3999
separate blocks 2
```

In the same block each increment finds the copy invalid, so it needs one request to read and one to write; only the very first increment saves the second, through state E. That is $2 \times 2000 - 1 = 3999$. In separate blocks, the first read by each core is the only request. This is **false sharing**. The cure is to place data written by different cores in different blocks, for example by padding them to 64 bytes. Misses caused by invalidation are a fourth kind beside compulsory, capacity and conflict misses, and a larger cache does not remove them.

## Common mistakes

- **Thinking that coherence makes `x = x + 1` safe.** The statement reads and then writes. Two cores may both read 5 and both write 6. Coherence orders the individual reads and writes; making several of them indivisible takes atomic instructions or locks.
- **Extending the guarantee to several locations.** Let $x = y = 0$. Core 0 writes $x = 1$ and then reads $y$; core 1 writes $y = 1$ and then reads $x$. On many processors both can read 0, because a write may wait in a buffer while the following read goes ahead. What may happen across locations is the subject of the **memory consistency model**, and programs use fences or synchronisation to restrict it.
- **Believing that reading shared data is slow.** Any number of cores can read copies in S from their own caches. It is writing to shared data that costs.
- **Clearing caches by hand to exchange data between threads.** On ordinary multicore processors the caches of the cores are kept coherent by the hardware.

## Connections

Coherence traffic is one reason why $N$ cores rarely make a program $N$ times as fast. Another, the part of the work that cannot be divided, is described by [Amdahl's law](amdahl-law.md). The programs that run on several cores consist of [threads](../../operating-systems/processes-and-scheduling/threads.md), and their locks are themselves shared variables: threads that wait by repeatedly writing to a lock make its block travel between caches, whereas waiting with reads alone, and writing only when the lock looks free, keeps them in state S. [Graphics processors](graphics-processing-units.md) take a different course and restrict the sharing instead.
