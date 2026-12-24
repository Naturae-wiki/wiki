---
id: computer-architecture/processors/out-of-order-execution
title: Superscalar and out-of-order execution
summary: Starting several instructions per cycle, in the order their data is ready, with register renaming to remove false dependences and a reorder buffer to keep results in program order.
prerequisites: [computer-architecture/processors/branch-prediction]
tags: [processors, parallelism, performance]
aliases: [esecuzione fuori ordine, processori superscalari, ridenominazione dei registri]
references:
  - title: "Out-of-order execution"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Out-of-order_execution
    license: CC-BY-SA-4.0
    note: Checked the steps from renaming to retirement, the reorder buffer and precise exceptions, and that the IBM 360/91 (Tomasulo) renamed its floating-point registers to remove WAR and WAW.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program is written as a list, and the list suggests that each instruction needs the one before it. Often it does not. If an instruction waits for data from memory, the next one may have nothing to do with that data and could run at once. A processor can exploit this in two steps. A **superscalar** processor has the hardware to start several instructions in the same cycle. An **out-of-order** processor may also let an instruction overtake an earlier one that is still waiting. The difficulty is to do this while the program sees results identical to those of execution one instruction at a time.

## Which orders are allowed

Take two instructions, the first earlier in the program than the second. Three relations between their registers can matter.

- **Read after write (RAW)**: the second reads what the first writes. This is a true dependence, because a value flows from one to the other.
- **Write after read (WAR)**: the second writes a register that the first reads. If the second went ahead, the first would read a value from its future.
- **Write after write (WAW)**: both write the same register. If they finished in the wrong order, the old value would survive.

In the last two no value passes between the instructions. They collide only because the same register name is used for two different values, as two unrelated notes might collide on one sheet of paper. They are therefore called **false dependences**, or name dependences. With more sheets of paper they vanish.

## Register renaming

The processor has more **physical registers** than the names the instruction set offers, and a table that gives the current physical register for each name. When an instruction passes through the rename stage, in program order,

1. each source name is replaced by the physical register that the table holds for it;
2. the destination receives a physical register from the list of free ones, and the table is updated.

A physical register is thus written by one instruction only between being allocated and being freed. That removes WAW, since two writers never share a destination, and WAR, since a later writer gets a register different from the one the earlier reader uses. RAW survives, as it must: the reader has been given exactly the register that its producer will fill.

The program below renames six instructions that add `x5` to three array elements and use `x1` each time as temporary storage. At the start name `xi` is held in physical register `pi`, and those from `p32` on are free.

```python
program = [("lw",  "x1", ["x10"]), ("add", "x2", ["x1", "x5"]),
           ("lw",  "x1", ["x10"]), ("add", "x3", ["x1", "x5"]),
           ("lw",  "x1", ["x10"]), ("add", "x4", ["x1", "x5"])]
table = {f"x{i}": f"p{i}" for i in range(32)}
free = [f"p{i}" for i in range(32, 64)]

for operation, destination, sources in program:
    sources = [table[s] for s in sources]       # first read the old mapping
    table[destination] = free.pop(0)            # then change it
    print(operation, table[destination], "<-", *sources)
```

```output
lw p32 <- p10
add p33 <- p32 p5
lw p34 <- p10
add p35 <- p34 p5
lw p36 <- p10
add p37 <- p36 p5
```

The three uses of `x1` have become `p32`, `p34` and `p36`. What was a chain is now three independent pairs.

## A worked schedule

Run these instructions on a small machine. Two instructions enter per cycle, and at most two may start per cycle. An `add` takes 1 cycle; a load is taken to need 3, so an instruction that uses a value loaded from cycle 1 can start in cycle 4. Any two instructions may start together.

*In order.* An instruction may not start before an earlier one. The first load starts in cycle 1 and its `add` in cycle 4. The second load may start in cycle 4 as well, its `add` in 7, the third load in 7 and the last `add` in 10. The total is 10 cycles.

*Out of order, without renaming.* The second load has all its operands in cycle 2, but it would overwrite `x1`, which the first `add` has not read yet. It must wait until cycle 4, and the same happens to the third. Permission to reorder has gained nothing here.

*Out of order, with renaming.* The loads start as soon as they enter, in cycles 1, 2 and 3, and the additions in cycles 4, 5 and 6. The total is 6 cycles. In cycle 3 the third load starts while two earlier additions are still waiting.

![The six instructions on the two-wide machine, computed under the three rules. Reordering alone leaves the schedule as it was, because every load writes the same register; with renaming the loads overlap and the total falls from 10 to 6 cycles.](../../../figures/computer-architecture/processors/out-of-order-timeline.svg)

Two lower bounds tell how far such gains can go. Following RAW dependences from producer to consumer, the longest chain here is a load and an addition, $3 + 1 = 4$ cycles; no machine with these latencies does better. And $N$ instructions on a machine of width $w$ need at least $N/w = 3$ cycles to start. The schedule takes 6 rather than 4 because the last pair enters only in cycle 3, and $2 + 4 = 6$. If all six could enter and start together, 4 cycles would be reached.

## The machinery

After renaming, instructions wait in a **scheduler**, also called an issue queue or a set of reservation stations. When a result is produced, its physical register number is announced to all the waiting instructions. One whose sources are all available may be issued to a functional unit, whatever its position in the program.

Each instruction also occupies a place in the **reorder buffer**, a queue in program order. It leaves the queue, or **commits**, only when it has finished and all earlier ones have committed. Commit is the moment when its effect becomes official: stores, which until then are held in a store queue, are allowed to change the cache, and the physical register that previously held the destination name can be freed, since every instruction that might read it is older and has committed.

Thus execution is out of order, but instructions enter and leave in order. This solves two problems with one device.

- **Exceptions.** Suppose the second load above refers to an invalid address, and the third has already run. The error is only noted in the buffer. When the second load reaches the head of the queue, the first two instructions have committed and nothing after them has. The operating system sees a state that sequential execution would have produced, called a **precise** exception.
- **Wrong predictions.** Instructions after an undecided branch are executed **speculatively**, following the [prediction](branch-prediction.md). If it was wrong, all the younger entries are discarded and the rename table is restored.

## Memory and its limits

Renaming works because register names are known when the instruction is decoded. Memory addresses are not: a load may or may not read the location written by an earlier store whose address is still being computed. Processors commonly predict that the two are different, let the load go ahead, check later, and repeat the load if the guess was bad. If the addresses are found to match in time, the load takes its value directly from the store queue.

The reorder buffer sets the reach of the whole scheme. If a load at its head takes 200 cycles to come from main memory, a machine that accepts 4 instructions per cycle fills 800 places in the meantime. A buffer of, say, 400 is full after 100 cycles, and then nothing new can enter. Short delays, such as a miss that is served by the second-level cache, can be hidden completely if there is enough independent work; a long one only in part.

Width is costly too. Within a group renamed in one cycle, each instruction must compare its sources with the destinations of the earlier ones in the group. With two sources each this is $2 \cdot w(w-1)/2 = w(w-1)$ comparisons: 12 for $w = 4$ and 56 for $w = 8$. Programs, meanwhile, have only so much independence to offer. Following a linked list is one long RAW chain through memory, and no width helps.

## Common mistakes

- **Treating superscalar and out-of-order as synonyms.** A processor can start two instructions per cycle strictly in order, and one that starts a single instruction per cycle can still reorder. In the example, a one-wide machine with renaming needs 8 cycles, fewer than the two-wide one in order.
- **Believing that renaming removes all dependences.** It leaves every RAW, and these set the shortest possible time.
- **Expecting the CPI to be $1/w$.** That is a lower limit. Mispredictions, cache misses and dependence chains keep the average above it.
- **Thinking that other observers see nothing.** One thread sees its own operations in order. Another core that shares the memory may see the reads and writes in an unexpected order, and speculative work leaves traces in the caches.

## Connections

Renaming came early: the IBM System/360 Model 91 of the 1960s did it for its floating-point registers, with an algorithm due to Robert Tomasulo. In the [performance equation](processor-performance.md) these techniques push the CPI below 1 without any change to the program. A compiler can do part of the same work by reordering instructions in advance, but it cannot know which loads will miss. When the parallelism within one stream of instructions runs out, the remaining road is to run several streams, on [several cores](../memory-and-parallelism/multicore-processors-and-cache-coherence.md).
