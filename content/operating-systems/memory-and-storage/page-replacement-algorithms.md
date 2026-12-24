---
id: operating-systems/memory-and-storage/page-replacement-algorithms
title: Page replacement algorithms
summary: Choosing which page to evict when memory is full, from the optimal rule, which needs the future, to first in first out, LRU and the clock algorithm that approximates it.
prerequisites: [operating-systems/memory-and-storage/virtual-memory-and-paging]
tags: [operating-systems, virtual-memory, paging, algorithms]
aliases: [algoritmi di sostituzione delle pagine, rimpiazzamento delle pagine, LRU]
references:
  - title: "Operating Systems and Middleware, chapter Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked OPT, FIFO, LRU, stack algorithms, Belady's anomaly, clock replacement, local and global policies, thrashing.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Under [paging](virtual-memory-and-paging.md), a program can use more pages than there are page frames, because the pages that do not fit are kept on disc. When a program touches a page that is not in memory, a page fault occurs and the kernel brings the page in. If every frame is occupied, some other page has to leave first. Which one?

The choice matters because a wrong one is paid for later. If the evicted page is needed again soon, it causes another fault, and a fault that reads from storage is far slower than an ordinary access. Suppose that a memory access takes $100\unit{ns}$ and a fault adds $100\unit{\mu s}$, plausible round numbers for a system with a solid-state drive. If one access in a thousand faults, the mean time is $100 + 100\,000/1000 = 200\unit{ns}$. One fault in a thousand halves the speed of memory.

A **page replacement algorithm** is the rule that picks the victim. To compare rules, we record the sequence of pages a program refers to, the **reference string**, and count the faults each rule causes with a given number of frames. Frames start empty here, and a page is loaded only when it is referenced (**demand paging**).

## The optimal rule

If the whole reference string were known in advance, the best rule would be: **evict the page whose next use lies furthest in the future**, or one that will not be used again. This rule is called OPT.

It is plausible, but why can no cleverer plan beat it? Take any plan $S$ that behaves like OPT up to some fault, where OPT evicts $f$ and $S$ evicts a different page $e$. We build a plan $S'$ that evicts $f$ at this fault and never needs more loads than $S$. Afterwards the two memories are equal except that $S$ holds $f$ where $S'$ holds $e$. Let $S'$ copy $S$ until one of two things happens.

- $S$ evicts $f$ to load some page. Then $S'$ evicts $e$ to load the same page, and the memories are equal again.
- $e$ is referenced. Then $S$ must load it and $S'$ need not. If $S$ evicts $f$, the memories are now equal. If $S$ evicts another page $g$, let $S'$ replace $g$ by $f$. Both have made one load, and the memories are equal.

The case that would hurt $S'$, a reference to $f$ while $e$ has not been used, cannot come first: OPT chose $f$ because its next use is no earlier than that of $e$. So $S'$ makes no more loads than $S$ and agrees with OPT for one decision longer. (It may load $f$ before it is needed. Postponing that load until the page is referenced, if it ever is, adds none.) Repeating the step at each later disagreement turns $S$ into OPT without increasing the count.

OPT cannot be used by a real kernel, which does not know the future. It serves as a yardstick: no policy, however ingenious, can cause fewer faults on the same string.

## FIFO and LRU

**First in, first out** (FIFO) evicts the page that has been in memory longest. It needs only a queue, but it ignores use: a page that every part of the program needs is thrown out when its turn comes.

**Least recently used** (LRU) evicts the page that has gone longest without being referenced. It is OPT with the direction of time reversed. It works when the recent past resembles the near future, which is what locality of reference means, and most programs show it.

Here is the string 1 2 3 4 1 2 5 1 2 3 4 5 with three frames. The first four references cause faults under each rule. At the fourth, FIFO and LRU evict page 1, while OPT looks ahead: 1 returns after one step, 2 after two and 3 only after six, so 3 leaves.

![Contents of the three frames after each reference of the example string. A shaded cell with a bold number is a page just loaded. FIFO causes 9 faults, LRU 10 and OPT 7.](../../../figures/operating-systems/memory-and-storage/page-replacement-frames.svg)

FIFO beats LRU here, 9 faults to 10, a reminder that LRU is a good habit and not a theorem. Its worst case is a loop. A program that cycles through 4 pages with 3 frames makes LRU fault on every reference, since the page about to be needed is always the one used longest ago.

## More frames, more faults

The following program counts the faults for different amounts of memory.

```python
def faults(refs, frames, policy):
    memory, count = [], 0              # first element = next victim (FIFO, LRU)
    for t, page in enumerate(refs):
        if page in memory:
            if policy == "LRU":        # move it to the safe end
                memory.remove(page)
                memory.append(page)
            continue
        count += 1
        if len(memory) == frames:
            victim = memory[0]
            if policy == "OPT":
                rest = refs[t + 1:]
                victim = max(memory, key=lambda p: rest.index(p) if p in rest else len(rest))
            memory.remove(victim)
        memory.append(page)
    return count

refs = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
for policy in ("FIFO", "LRU", "OPT"):
    print(policy, [faults(refs, n, policy) for n in (1, 2, 3, 4, 5)])
print("loop", [faults([1, 2, 3, 4] * 25, 3, p) for p in ("FIFO", "LRU", "OPT")])
```

```output
FIFO [12, 12, 9, 10, 5]
LRU [12, 12, 10, 8, 5]
OPT [12, 9, 7, 6, 5]
loop [100, 100, 36]
```

With five frames, one per distinct page, each page faults once and the rule is irrelevant. The surprise is in the first line: FIFO causes 9 faults with three frames and **10 with four**. This is **Belady's anomaly**.

LRU cannot behave so. After any reference, the memory of LRU with $n$ frames contains the $n$ most recently used distinct pages (or all pages used so far, if fewer). The $n+1$ most recent include the $n$ most recent. So a page found in the smaller memory is also found in the larger, and each hit remains a hit. Policies with this inclusion property are called **stack algorithms**; OPT is another. FIFO lacks the property, because which page is oldest depends on earlier faults, and these differ with the number of frames.

## The clock algorithm

Exact LRU would require updating an ordered list at every memory access, which costs far too much. Many processors offer one cheap piece of information instead: a **reference bit** in each page table entry, set to 1 by the hardware when the page is accessed and cleared by the kernel.

The **clock algorithm** arranges the frames in a circle with a hand pointing at one of them. To find a victim, it inspects the frame under the hand. If the bit is 1, it clears the bit and advances: the page gets a second chance. If the bit is 0, it evicts that page, loads the new one there and advances.

Take four frames with pages A, B, C, D, bits 1, 1, 0, 1 and the hand at A. A fault on E clears the bits of A and B, finds 0 at C and evicts it. Now suppose that B is used, which sets its bit again, and then F causes a fault. The hand is at D: its bit is cleared, and the next frame, A, has bit 0 and is evicted. B, used since the hand passed, was not touched.

![The clock algorithm on the example, frames in clockwise order from the top. The shaded frame has just been loaded, and the hand points to the frame that will be inspected first at the next fault.](../../../figures/operating-systems/memory-and-storage/clock-replacement.svg)

The search ends after at most one full turn plus one step, provided no bit is set meanwhile, because after a turn every bit has been cleared. If all bits were 1 at the start, the victim is the frame where the hand began, and the clock has behaved like FIFO. The evicted page is not always the least recently used, only one not used since the hand last passed.

A second bit matters too. A **dirty** page has been modified since it was loaded and must be written to storage before its frame can be reused; a clean one can simply be dropped. A refined clock therefore starts the writing of an unreferenced dirty page and moves on in search of a clean one.

## In a real kernel

Kernels usually do not wait for memory to be full. They keep a reserve of free frames and refill it in the background, so that a fault finds a frame ready and dirty pages can be written in groups.

They must also decide whose pages compete. Under **local** replacement a faulting process loses one of its own pages; under **global** replacement the victim can belong to any process. The second adapts to changing needs, but lets one greedy process take frames from the others.

No rule helps when the pages in active use by all processes together exceed the frames. Each process then evicts what another is about to need, and the machine spends its time on faults instead of computing. This is **thrashing**. The remedy is to run fewer processes at a time or add memory, not to choose victims more cleverly.

## Common mistakes

FIFO and LRU differ in what they do on a hit. A hit changes nothing for FIFO, whereas for LRU it makes the page the safest one.

Belady's anomaly does not say that more memory usually hurts FIFO. It says that it can, for some strings.

A fault rate has no meaning without the number of frames and the reference string. Comparisons on one short string, like the one above, illustrate the rules but do not rank them.

The same question arises in [cache memory](../../computer-architecture/memory-and-parallelism/cache-memory.md), where the victim must be chosen in hardware within a few cycles and usually only among the few blocks of one set. The kernel has more time, since the fault itself is so slow.
