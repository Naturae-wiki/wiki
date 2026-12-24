---
id: computer-architecture/memory-and-parallelism/memory-hierarchy
title: Memory hierarchy
summary: Small fast memories in front of large slow ones, which works because programs have locality.
prerequisites: [computer-architecture/processors/von-neumann-architecture]
tags: [memory, performance, locality]
aliases: [gerarchia di memoria, gerarchia delle memorie, principio di località]
references:
  - title: "Dive into Deep Learning: Hardware"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computational-performance/hardware.md
    license: CC-BY-SA-4.0
    note: Checked the latencies and typical sizes of each level, and the cost of the first and the following transfers of a memory burst.
  - title: "Operating Systems and Middleware: Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked the definitions of temporal and spatial locality and the conflict between large and fast lookup tables.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A student writing an essay keeps three books open on the desk, a shelf of others within reach, and the rest in the library across town. Most of the time the page needed next is on the desk. Nobody would call the desk a large collection, yet the student works almost as if the whole library were on it. A computer does the same with its memories. The processor of a [von Neumann machine](../processors/von-neumann-architecture.md) wants a memory that is both huge and immediate, and no such device can be bought. A **memory hierarchy** approximates it by placing several memories in a row, small and fast ones near the processor and large, slow ones behind, and by keeping copies of the data in current use at the fast end.

## Why one memory is not enough

Large and fast pull against each other. Finding a word in a larger memory means selecting among more rows and driving longer wires, so with the same technology a larger memory takes longer to answer. The technologies differ too. The fast kind, static memory (SRAM), usually spends six transistors on each bit. Main memory is dynamic (DRAM), with one transistor and a tiny capacitor for each bit; it is denser and cheaper, but slower to read, and it must be refreshed because the charge leaks away. Flash memory and magnetic discs are cheaper again for each bit, slower by further orders of magnitude, and keep their contents without power.

The table gives typical figures for server hardware of the late 2010s. Exact values change with every model, but the ratios are what matter.

| Level | Typical size | Time to reach data |
|---|---|---|
| Registers | tens of words | within the clock cycle |
| First-level cache (L1) | 32 to 64 KB | 1.5 ns |
| Second-level cache (L2) | 256 to 512 KB | 5 ns |
| Third-level cache (L3) | 4 to 8 MB, sometimes far more | 16 ns |
| Main memory (DRAM) | gigabytes | about 75 ns |
| Flash drive (SSD) | hundreds of gigabytes and up | 120 µs |
| Magnetic disc | terabytes | 10 ms |

![Access times of the table on a logarithmic scale, where each vertical line is ten times the one before. From the first cache to main memory the factor is 50; from main memory to a flash drive it is 1600, the widest gap in the hierarchy.](../../../figures/computer-architecture/memory-and-parallelism/access-times.svg)

If an L1 access took one second, main memory would answer in 50 seconds and the magnetic disc after 77 days.

## Locality

Copies help only if the processor asks again for what has been copied. It usually does, because the addresses that programs use are far from random. Two habits are distinguished.

**Temporal locality**: an address used now is likely to be used again soon. The instructions of a loop are fetched in every pass, and so are its counter and its running total.

**Spatial locality**: addresses near one used now are likely to be used soon. Instructions follow one another in memory, and arrays are commonly read from one end to the other.

These are observations about programs, not laws. A program can be written with neither, and it will run at the speed of the slow memory.

The hierarchy exploits the first habit by keeping recently used data in the fast memory, and the second by copying in **blocks**: a request for one word brings along its neighbours, commonly 64 bytes in all between caches and main memory. A block costs little more than a word. In DRAM, finding the place takes of the order of 100 ns, and each further transfer of 8 bytes from the same burst about 0.2 ns. Eight transfers therefore take about $100 + 7 \times 0.2 = 101.4\unit{ns}$, against $800\unit{ns}$ for eight separate accesses.

## Average access time

A request that finds its data in the fast memory is a **hit**; otherwise it is a **miss**, and the block must be brought from the level behind. Let $t_1$ be the time to try the fast memory, $m$ the fraction of requests that miss, the **miss rate**, and $t_2$ the additional time to get the data from behind. Every request pays $t_1$, and a fraction $m$ pays $t_2$ as well. The average is

$$
t_\text{avg} = t_1 + m\, t_2
$$

With $t_1 = 1.5\unit{ns}$, $t_2 = 75\unit{ns}$ and $m = 0.05$, this gives $1.5 + 3.75 = 5.25\unit{ns}$, fourteen times better than the memory alone. The limits behave as they should: with $m = 0$ the memory looks as fast as its first level, and with $m = 1$ each request takes $t_1 + t_2$, worse than having no fast memory at all.

The formula is sensitive to $m$ near zero. With $m = 0.02$ the average falls to $3\unit{ns}$, so changing the hit rate from 95% to 98% makes access $1.75$ times as fast.

A second fast level softens each miss. Let the second level answer in a further $5\unit{ns}$, and let 20% of the requests that *reach* it miss again. The $t_2$ of the first level is now itself an average:

$$
t_\text{avg} = 1.5 + 0.05\,(5 + 0.20 \times 75) = 2.5\unit{ns}
$$

Only $0.05 \times 0.20 = 1\%$ of all requests go to main memory. The miss rates here are invented but not implausible; the real ones depend on the program.

## The same sum in two orders

Let an $8 \times 8$ matrix be stored row by row, with four elements to a block, so that each row fills two blocks. Let the fast memory have room for 4 blocks and, when full, discard the block that has gone unused for longest. Now add up the 64 elements.

*Row by row*, the first element of each block misses and the next three hit. There are 16 blocks, hence 16 misses.

*Column by column*, consecutive elements lie in different rows and so in different blocks. A column touches 8 blocks. By the time the program returns to the first row for the second column, that row's block has been discarded, because at least 4 others have been used since. All 64 accesses miss, and the spatial locality has been wasted.

![The accesses to the matrix that miss, marked M, when the elements are visited by rows and by columns, as counted by a simulation with a fast memory of 4 blocks. Thick lines enclose the blocks of 4 elements. By rows one access in four misses, by columns every access does.](../../../figures/computer-architecture/memory-and-parallelism/matrix-traversal.svg)

If a hit takes 1 unit of time and a miss 100 more, the averages are $1 + 0.25 \times 100 = 26$ and $1 + 1 \times 100 = 101$ units. The two programs execute the same additions, and one spends almost four times as long on memory accesses.

A few lines are enough to check the counts and to try other sizes:

```python
def misses(order, room, block=4):
    fast, count = [], 0                 # blocks held, least recently used first
    for address in order:
        b = address // block
        if b in fast:
            fast.remove(b)
        else:
            count += 1
            if len(fast) == room:
                fast.pop(0)
        fast.append(b)
    return count

n = 8
by_rows = [n * i + j for i in range(n) for j in range(n)]
by_columns = [n * i + j for j in range(n) for i in range(n)]
for room in (4, 7, 8):
    print(room, misses(by_rows, room), misses(by_columns, room))
```

```output
4 16 64
7 16 64
8 16 16
```

With room for 8 blocks the difference vanishes. The blocks a program is using during a stretch of its run form its **working set**. For the column order it is 8 blocks, and its performance does not decline gently when the memory is one block too small: it collapses.

## Who moves the data

The same scheme appears at every boundary, with a different manager. Between registers and memory, the compiler decides, with explicit load and store instructions. Between caches and main memory, hardware decides, and ordinary programs notice only the timing. Between main memory and the drive, the operating system decides, in units of pages, often 4 KiB. The manager can afford more thought the longer a miss takes: a cache has a nanosecond or so, while an operating system waiting for a drive has time for a hundred thousand instructions or more.

## Common mistakes

- **Adding up the sizes.** Lower levels commonly hold copies of what is in the upper ones, so the capacity a program sees is close to that of the largest level it uses, not the sum.
- **Confusing latency with bandwidth.** Latency is the wait for the first byte, bandwidth the rate at which bytes then arrive. A drive with great bandwidth can still be hopeless for small scattered reads.
- **Counting operations alone.** Usual analyses of algorithms charge the same for every memory access. Two methods with the same count can differ several times over in practice, as the matrix shows. An array is often faster to scan than a linked list of the same length for this reason.
- **Assuming that a larger fast memory is always better.** It lowers $m$ but raises $t_1$, which every request pays.

## Connections

The hierarchy answers the memory bottleneck of the von Neumann design without removing it. The [next page](cache-memory.md) opens the first box and shows how a cache finds a block in a nanosecond and decides which one to give up. The largest gap, between main memory and drives, returns in the pages on storage devices and on virtual memory.
