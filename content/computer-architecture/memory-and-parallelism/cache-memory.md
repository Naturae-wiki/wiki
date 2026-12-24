---
id: computer-architecture/memory-and-parallelism/cache-memory
title: Cache memory
summary: How a cache finds, keeps and replaces blocks, the kinds of miss and the average access time.
prerequisites: [computer-architecture/memory-and-parallelism/memory-hierarchy, computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [memory, cache, performance]
aliases: [memoria cache, CPU cache, cache associativa]
references:
  - title: "CPU cache"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/CPU_cache
    license: CC-BY-SA-4.0
    note: Checked the address fields, placement policies, valid and dirty bits, write-through and write-back, and the Pentium 4 example (8 KiB, 4-way, 64-byte blocks, 21-bit tag).
  - title: "Operating Systems and Middleware: Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked set associativity, why full associativity is impractical for large caches, and conflict against capacity misses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A first-level cache holds copies of some hundreds or thousands of blocks out of the many millions in main memory, and the processor may ask for any address at all. Within a nanosecond or two the cache must answer a question that sounds like a search: do I have this one? Looking through every copy would be far too slow, or would need a comparator for each. The trick is to leave almost nothing to search. The address itself says where in the cache the block would be, and only that place is examined. The price is that blocks assigned to the same place compete for it, even if the rest of the cache is empty.

## Splitting the address

Memory is divided into blocks of $B$ bytes, and the cache is divided into $S$ **sets**, each with room for $E$ blocks. The number $E$ is the **associativity**, or number of ways, and the capacity is $S \times E \times B$ bytes. Let $B = 2^b$ and $S = 2^s$. The [binary](../digital-logic/binary-and-hexadecimal-numbers.md) address then falls into three fields:

- the lowest $b$ bits, the **offset**, give the position of the byte in its block;
- the next $s$ bits, the **index**, select the set;
- the remaining high bits are the **tag**.

In arithmetic terms, address $a$ lies in block $\lfloor a/B \rfloor$, and that block may be stored only in set $\lfloor a/B \rfloor \bmod S$. Division and remainder by a power of two need no circuit; they are a choice of wires.

Many blocks share a set, and the tag tells them apart. Each place in the cache stores a block, its tag, and a **valid** bit that says whether the place contains anything meaningful. A lookup reads the set selected by the index and compares the $E$ stored tags with the tag of the address, all at the same time. A valid place with an equal tag is a hit, and the offset picks out the bytes. If there is none, it is a miss: the block is fetched, and it replaces one of the $E$ blocks in the set.

For a real example, the first-level data cache of the Pentium 4 had 8 KiB in 4 ways with 64-byte blocks. That makes $8192/64 = 128$ blocks in $128/4 = 32$ sets, so $b = 6$, $s = 5$, and a 32-bit address leaves $32 - 6 - 5 = 21$ bits of tag. The address `12345678` in hexadecimal has offset 56, index 25 and tag `2468A`.

## Three organisations

- **Direct mapped**, $E = 1$: every block has one possible place. It needs one comparator and no decision about what to replace.
- **Set associative**, $1 < E < $ the number of blocks: a few possible places. Most processor caches are of this kind.
- **Fully associative**, $S = 1$: a block may go anywhere, and the index field disappears. Every tag must be compared, which is practical only for small caches.

When a set is full, a **replacement policy** chooses the victim. A common choice is to discard the *least recently used* block of the set (LRU), betting on temporal locality. With two ways, one bit for each set is enough to remember which was used last. With more ways, exact LRU has to track one of $E!$ orders, so hardware often uses an approximation.

## Worked example: eight accesses

Take a tiny cache of 64 bytes with 16-byte blocks, so 4 blocks. The offset is then the last hexadecimal digit of the address. Try it direct mapped (4 sets of 1) and two-way (2 sets of 2, LRU), starting empty, with the reads

`100`, `104`, `140`, `100`, `110`, `140`, `118`, `100`.

Dropping the last digit gives the block numbers `10`, `10`, `14`, `10`, `11`, `14`, `11`, `10`, in decimal 16, 16, 20, 16, 17, 20, 17, 16.

*Direct mapped.* The set is the block number modulo 4: block 16 goes to set 0, 20 to set 0, 17 to set 1. Blocks 16 and 20 keep evicting each other while sets 2 and 3 stay empty.

*Two-way.* The set is the block number modulo 2: 16 and 20 go to set 0 and 17 to set 1. Now 16 and 20 fit side by side.

![The eight reads in the two caches, with the contents of each place after every read, given as decimal block numbers. The direct-mapped cache has 2 hits because blocks 16 and 20 compete for set 0. The two-way cache of the same size has 5 hits.](../../../figures/computer-architecture/memory-and-parallelism/cache-trace.svg)

```python
def simulate(addresses, sets, ways, block=16):
    cache = [[] for _ in range(sets)]      # each set: least recently used first
    result = ""
    for a in addresses:
        number = a // block
        places = cache[number % sets]
        if number in places:
            places.remove(number)
            result += "H"
        else:
            if len(places) == ways:
                places.pop(0)
            result += "M"
        places.append(number)
    return result

reads = [0x100, 0x104, 0x140, 0x100, 0x110, 0x140, 0x118, 0x100]
print("direct mapped", simulate(reads, 4, 1))
print("two-way      ", simulate(reads, 2, 2))
```

```output
direct mapped MHMMMMHM
two-way       MHMHMHHH
```

## Why misses happen

Misses are usually sorted into three kinds, by asking which better cache would have avoided them.

- **Compulsory**: the block is being used for the first time. Any cache that waits to be asked would miss. Larger blocks, or fetching blocks in advance, reduce these.
- **Capacity**: the block was used before, but a fully associative LRU cache of the same size would also have lost it. More capacity is needed.
- **Conflict**: the fully associative LRU cache would have hit. The block was lost because too many others share its set. More ways, or a different placement of the data, help.

In the example three blocks are touched for the first time, so 3 misses are compulsory in either cache. The direct-mapped cache has 3 more, and all are conflict misses, since three blocks fit easily in four places. The matrix read by columns on the [previous page](memory-hierarchy.md) suffers from capacity misses instead: it cycles through 8 blocks with room for 4.

The classification has an odd corner. Read blocks 0, 1, 2, 3, 4 in turn, ten times over, with room for 4. Fully associative LRU always discards the block that will be needed soonest, and all 50 reads miss. The direct-mapped cache misses only 23 times, because only blocks 0 and 4 collide: 3 first uses of blocks 1, 2 and 3, and $2 \times 10$ misses for 0 and 4. Higher associativity helps on typical programs, but it is not a theorem.

## Average memory access time

Let the **hit time** be the time of a lookup, the **miss rate** the fraction of accesses that miss, and the **miss penalty** the extra time to bring the block. Then

$$
\text{AMAT} = \text{hit time} + \text{miss rate} \times \text{miss penalty}
$$

With a hit time of 1 cycle and a penalty of 20 cycles, figures invented for the example and taken to be the same for both caches, the eight reads average $1 + \tfrac68 \times 20 = 16$ cycles in the direct-mapped cache and $1 + \tfrac38 \times 20 = 8.5$ in the two-way cache.

Each factor has its own cures, and they interfere. A larger cache lowers the miss rate and tends to raise the hit time. More ways remove conflicts and also cost time, since the matching way must be selected. Larger blocks use spatial locality better, but they take longer to transfer, and for a given capacity there are fewer of them, so beyond some size the miss rate rises again. This is why processors have several levels: the first is made for a short hit time, the last for a low miss rate.

## Writes

A store that hits changes the copy, and main memory becomes out of date. In a **write-through** cache every store is also sent on to the next level. In a **write-back** cache the block is only marked with a **dirty** bit, and it is copied back when it is evicted. A loop that updates the same counter 1000 times causes 1000 writes to memory in the first case and, if the block stays in the cache meanwhile, one in the second. The cost of write-back is that a miss may have to save a dirty victim before the new block takes its place.

A store that misses raises another choice: fetch the block and then write in the cache (**write-allocate**), or send the store past the cache (**no-write-allocate**). Write-back caches usually go with the first, in the hope of further stores to the same block.

## Common mistakes

- **Taking the index from the top bits.** Then neighbouring blocks would fall in the same set, and reading an array in order would use a few sets while the others stood idle.
- **Counting only data in the size.** An "8 KiB" cache also stores tags and state bits. In the Pentium 4 example the tags add $128 \times 21 = 2688$ bits, or 336 bytes.
- **Forgetting the powers of two.** With 32 sets of 64-byte blocks, addresses 2048 bytes apart share a set. Walking down a matrix whose rows are 2048 bytes long uses a single set, and with more than 4 rows a 4-way LRU cache misses every time. Making each row one block longer spreads the accesses over all the sets.
- **Comparing miss rates alone.** A cache with a lower miss rate and a longer hit time can have the larger AMAT.

## Connections

The cache completes the picture of the [memory hierarchy](memory-hierarchy.md): it is the part of it managed almost entirely by hardware. The next step is to give each core of a processor its own cache. Two copies of a block can then disagree, and keeping them consistent is the task of coherence protocols. Virtual memory applies the same ideas between main memory and drives, where a miss costs so much more that full associativity pays.
