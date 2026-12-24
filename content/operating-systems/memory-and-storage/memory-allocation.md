---
id: operating-systems/memory-and-storage/memory-allocation
title: Dynamic memory allocation
summary: Serving requests of any size from the heap, with headers, free lists, splitting and coalescing, and the two kinds of fragmentation that waste memory.
prerequisites: [operating-systems/memory-and-storage/virtual-memory-and-paging, algorithms-and-data-structures/data-structures/arrays-and-linked-lists]
tags: [operating-systems, memory-management, heap, data-structures]
aliases: [allocazione dinamica della memoria, gestione dello heap, malloc]
references:
  - title: "Operating Systems and Middleware, chapter Files and Other Persistent Storage"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked internal and external fragmentation, how gaps arise, and first fit and best fit (stated there for disc space).
  - title: "Operating Systems and Middleware, chapter Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked that paging removes external fragmentation of physical memory but contiguous allocation suffers from it.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Local variables live on the stack, where memory is released in the reverse of the order in which it was taken. Many objects do not follow that order. A web server creates a record when a request arrives and discards it when the reply has been sent, and requests do not end in the order in which they began. Such objects go on the **heap**, a region from which a program may take a piece of any size and give it back at any time.

The **allocator** manages this region. It answers two calls, named here as in C: `malloc(n)` returns the address of at least $n$ consecutive free bytes, and `free(p)` gives back the piece at address $p$. It resembles a car park without marked bays: cars of all lengths arrive and leave in any order, and the attendant may not move a parked car.

That last rule is the root of the difficulty. The program holds addresses into its pieces, possibly in many places, and the allocator does not know where. So a piece, once handed out, must stay where it is.

## Who does the work

The allocator is normally a library inside the process, not part of the [kernel](../processes-and-scheduling/operating-system-kernel.md). It obtains large runs of pages from the kernel by a system call and cuts them up itself, so most calls of `malloc` never enter the kernel.

[Paging](virtual-memory-and-paging.md) solves a similar problem one level below. Physical frames all have the same size, and pages that are neighbours in virtual memory may lie in frames far apart, so any free frame will do. Inside the heap this trick is not available. An array of 100 bytes needs 100 consecutive *virtual* addresses, and a page of its own would waste nearly all of the usual 4,096 bytes.

## Blocks, headers and the free list

The heap is divided into **blocks**, each allocated or free, which fill it without gaps. Every block starts with a small **header** that records its size and whether it is in use. This is why `free(p)` needs no length: the header lies just before address $p$.

Block sizes are rounded up to a multiple of 8 or 16 bytes, so that every piece starts at an address suitable for any basic type. With multiples of 8, the last three bits of the size are always 0, and one of them can hold the flag "in use".

The free blocks are linked into a **free list**. The links need no extra memory, because they are stored in the free blocks themselves, whose contents nobody needs. It follows that a block must be large enough to hold them when it becomes free.

With a header of 8 bytes and multiples of 8, a request for $n$ bytes needs a block of

$$
b(n) = 8\left\lceil \frac{n + 8}{8} \right\rceil
$$

bytes. For $n = 24, 40, 16$ this gives 32, 48 and 24. For $n = 17$ it gives 32, with 15 bytes of overhead.

## Allocating and freeing

**Allocation** searches the free list for a block of at least $b(n)$ bytes. The rule **first fit** takes the first one found. If the block is larger than needed, it is **split**: the front part is handed out and the rest becomes a smaller free block, unless the rest would be too small to be a block at all, in which case it is handed out too.

**Freeing** marks the block as free and then **coalesces** it: if the block before or after it is free, they are merged into one. Without this step the heap would be ground down into small pieces, and a large request would fail next to a row of adjacent small free blocks.

The next block is easy to find, at the address of this one plus its size. The previous block is harder, since its size is in its header, which is what we are looking for. The usual solution, the **boundary tag**, is to repeat the size of a free block in its last bytes, just before the header of the next. A flag in that next header says whether the tag is there. Merging both neighbours then takes constant time, if the free list is doubly linked so that a block can be removed without a search.

## A worked example

Take a heap of 128 bytes, headers of 8 bytes, a smallest block of 16 bytes, and first fit. (With two links of 8 bytes and a boundary tag, a free block would need at least 32 bytes; the small limit keeps the numbers small.) The program requests A (24 bytes), B (40), C (16) and D (16). The blocks have 32, 48, 24 and 24 bytes, exactly 128 together.

![The heap after each step. Shaded blocks are in use and begin with a header; dashed ones are free. The numbers are block sizes with the header included.](../../../figures/operating-systems/memory-and-storage/heap-blocks.svg)

Now A and C are freed. There are $32 + 24 = 56$ free bytes. A request E for 40 bytes needs a block of 48, and it fails, because the two free blocks are separated by B.

Then B is freed. Both its neighbours are free, so all three merge into one block of $32 + 48 + 24 = 104$ bytes. The request for E now succeeds: 48 bytes are cut off the front and $104 - 48 = 56$ remain free.

The following model, which keeps the blocks in a Python list instead of real memory, repeats the steps.

```python
heap = [[128, None]]                      # blocks in address order: [size, owner]

def malloc(name, n):
    need = (n + 8 + 7) // 8 * 8           # header, rounded up to a multiple of 8
    for i, (size, owner) in enumerate(heap):
        if owner is None and size >= need:
            heap[i][1] = name
            if size - need >= 16:         # split
                heap[i][0] = need
                heap.insert(i + 1, [size - need, None])
            return True
    return False

def free(name):
    i = next(i for i, b in enumerate(heap) if b[1] == name)
    heap[i][1] = None
    for j in (i, i - 1):                  # merge with the next, then the previous
        if 0 <= j < len(heap) - 1 and heap[j][1] is heap[j + 1][1] is None:
            heap[j][0] += heap.pop(j + 1)[0]

for name, n in ("A", 24), ("B", 40), ("C", 16), ("D", 16):
    malloc(name, n)
free("A"); free("C")
print(malloc("E", 40), heap)
free("B")
print(malloc("E", 40), heap)
```

```output
False [[32, None], [48, 'B'], [24, None], [24, 'D']]
True [[48, 'E'], [56, None], [24, 'D']]
```

## Two kinds of waste

**Internal fragmentation** is space inside allocated blocks that the program did not ask for: headers (counted by some authors separately), rounding, and remainders too small to split off. It is known as soon as the block is handed out.

**External fragmentation** is free space that cannot be used because it is in pieces, like the 56 bytes above. It depends on the requests still to come: for a request of 16 bytes, which needs a block of 24, either of those free blocks was good enough.

The two pull against each other. If all blocks had one size, there would be no external fragmentation, since any free block would serve any request, but small requests would waste most of their block.

## Which block to choose

**Best fit** takes the smallest free block that is large enough, hoping to keep the large ones intact. Neither rule is better for every sequence. In both cases below the free blocks are given in list order, and the requests are block sizes.

| Free blocks | Requests | First fit | Best fit |
|---|---|---|---|
| 48, 32 | 32, 48 | takes 32 from the 48, then fails | serves both |
| 56, 40 | 24, 32, 32 | serves all three | 24 from the 40, 32 from the 56, then fails |

In the second row, first fit cuts 24 from 56 and leaves 32, which fits the next request exactly. Best fit is left with remainders of 16 and 24.

Searching one long list also takes time proportional to its length. Practical allocators therefore keep **segregated lists**, one for each size or range of sizes, and look first in the list that matches the request. For small common sizes, allocation then amounts to taking the first block of a list.

The **buddy system** goes further and uses only sizes that are powers of two. A block of size $2^k$ starts at a multiple of $2^k$ from the beginning of the region and can be split into two halves, its *buddies*. The buddy of the block at offset $a$ is at offset $a \oplus 2^k$, where $\oplus$ is the bitwise exclusive or: at size 32, the blocks at 64 and 96 are buddies. Finding the neighbour to merge with is thus one operation. The price is internal fragmentation: a block of 33 bytes becomes 64, and in general just under half of a block can be lost.

## Common mistakes

Freeing memory rarely makes the process smaller at once. The block returns to the allocator, which usually keeps the page for later requests, and must keep it if another block on it is in use.

The contents of a new block are not zero in general. They may be the remains of an earlier object, or of free-list links.

Errors by the program damage the allocator's own data. Writing past the end of a piece can overwrite the next header; using a piece after freeing it, or freeing it twice, can corrupt the free list. The failure often appears much later, in an innocent call of `malloc`. The opposite error, forgetting to free, is a **memory leak**.

Many languages take `free` out of the programmer's hands: a **garbage collector** finds the objects that can no longer be reached and reclaims them. Some collectors also know where every reference is, so they can move objects together and remove external fragmentation, which an allocator for C cannot do. The same questions of free space, contiguity and fragmentation return on the page about [file systems](file-systems.md), with blocks of storage in place of bytes.
