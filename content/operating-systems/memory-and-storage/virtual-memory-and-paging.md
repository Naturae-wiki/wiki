---
id: operating-systems/memory-and-storage/virtual-memory-and-paging
title: Virtual memory and paging
summary: Giving each process its own address space, mapped to physical memory by page tables, with the TLB that makes it fast and the page faults that let the kernel step in.
prerequisites: [operating-systems/processes-and-scheduling/processes, computer-architecture/memory-and-parallelism/memory-hierarchy, computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [operating-systems, memory, paging, address-translation]
aliases: [memoria virtuale, paginazione, tabella delle pagine]
references:
  - title: "Operating Systems and Middleware, chapter Virtual Memory"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/vm.tex
    license: CC-BY-SA-3.0
    note: Checked pages and frames, page faults, linear and two-level tables, the TLB, address space identifiers, sharing and demand loading.
  - title: "The RISC-V Instruction Set Manual, Volume II, Supervisor-Level ISA"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/priv/supervisor.adoc
    license: CC-BY-4.0
    note: Checked the Sv32 format (10 + 10 + 12 bits, 1024 entries of 4 bytes), the translation steps, the permission bits and the levels of Sv39.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a large hotel every guest can call reception by dialling 9, and every guest may write "my room" on a form without causing confusion, because the front desk knows who is asking. Names that are private and simple for the user are translated by someone who keeps the list.

**Virtual memory** does this with addresses. The addresses that a [process](../processes-and-scheduling/processes.md) uses are not positions in the memory chips. They are *virtual* addresses, and on every access the processor translates them into *physical* ones by means of a table that the kernel has prepared for that process. Two processes can both store something at address 0x2ABC without disturbing each other. A process cannot reach another's data either, since no address it can form leads there unless the kernel has put it in the table.

## Pages and frames

A table with an entry for every byte would be larger than the memory it describes. Addresses are therefore translated in blocks. Virtual memory is divided into **pages** of a fixed size, commonly 4 KiB $= 2^{12}$ bytes, and physical memory into **page frames** of the same size. The **page table** of a process says which frame holds each page.

With pages of $2^k$ bytes, the lowest $k$ bits of an address are the **offset** inside the page, and the remaining bits are the page number. Translation replaces the page number $p$ by the frame number $f(p)$ and copies the offset:

$$
\text{physical address} = f(p) \cdot 2^k + \text{offset}
$$

The offset can stay unchanged because pages and frames have the same size and both start at multiples of it. For $k = 12$ the offset is the last three [hexadecimal](../../computer-architecture/digital-logic/binary-and-hexadecimal-numbers.md) digits, and the calculation can be done by eye. If page 2 is in frame 5, then 0x2ABC becomes 0x5ABC.

![Two processes with four pages each and a memory of eight frames. The same virtual address leads to different frames; page 1 of both leads to the same one, which is shared. Page 3 of P is on the drive for the moment, and page 3 of Q does not exist.](../../../figures/operating-systems/memory-and-storage/page-mapping.svg)

Neighbouring pages need not lie in neighbouring frames. Any free frame will serve any page, so the kernel does not have to find a long contiguous stretch of memory for a large process. The cost is that memory is given out in whole pages. A region of 9000 bytes takes 3 pages, 12288 bytes, and the last 3288 are unused.

Each entry also contains a few bits. The *valid* bit says whether the translation can be used. The *permission* bits say whether the page may be read, written or executed, and whether user programs may access it at all.

## A table in two levels

With 32-bit addresses and 4 KiB pages there are $2^{32}/2^{12} = 2^{20}$ pages. With entries of 4 bytes, a table listing them all takes $2^{22}$ bytes $= 4$ MiB for each process, however small. Most of it would say "not valid", since a process normally uses a few scattered regions.

The remedy is to cut the table into pieces of one page each, 1024 entries, and to omit the pieces that are entirely empty. A **root** table, also with 1024 entries, says where the existing pieces are. The 20 bits of the page number are split into two indices of 10 bits. This is the scheme of the RISC-V format Sv32 and of the classic 32-bit x86 processors.

Translate the virtual address 0x00402ABC, with the root table in frame 0x80.

1. The offset is 0xABC and the page number 0x402, which is 1026. Since $1026 = 1 \times 1024 + 2$, the root index is 1 and the second index is 2.
2. Entry 1 of the root is at physical address $\text{0x80000} + 1 \times 4 = \text{0x80004}$. Suppose it says that the second-level table is in frame 0x93.
3. Entry 2 of that table is at $\text{0x93000} + 2 \times 4 = \text{0x93008}$. Suppose it contains frame 0x1D7.
4. The physical address is 0x1D7ABC.

![The translation of 0x00402ABC. The first ten bits choose an entry of the root table, which gives the second-level table; the next ten choose the entry with the frame; the last twelve bits are copied.](../../../figures/operating-systems/memory-and-storage/two-level-walk.svg)

Each second-level table covers $1024 \times 4\text{ KiB} = 4$ MiB of addresses. A process with 8 MiB of code and data at the bottom, starting at address 0, and a stack of 1 MiB at the very top needs two such tables for the first region, one for the second, and the root: 4 pages, 16 KiB instead of 4 MiB. In the limiting case of a process that uses all its addresses, two levels take one page *more* than the flat table. The saving depends on the empty regions.

Larger address spaces use more levels. The RISC-V format Sv39, with 39-bit addresses and entries of 8 bytes, has three levels of 512 entries each: $9 + 9 + 9 + 12 = 39$.

The same walk in Python, with dictionaries that hold only the valid entries:

```python
class PageFault(Exception):
    pass

def translate(root, address, access):
    offset = address & 0xFFF
    page = address >> 12
    second = root.get(page >> 10)
    entry = second.get(page & 0x3FF) if second else None
    if entry is None:
        raise PageFault(f"{address:#x}: page not mapped")
    frame, allowed = entry
    if access not in allowed:
        raise PageFault(f"{address:#x}: '{access}' not allowed")
    return frame << 12 | offset

root = {1: {2: (0x1D7, "rw"), 3: (0x0A0, "r")}}
for address, access in [(0x402ABC, "w"), (0x403000, "r"),
                        (0x403000, "w"), (0x404000, "r")]:
    try:
        print(hex(translate(root, address, access)))
    except PageFault as fault:
        print("page fault at", fault)
```

```output
0x1d7abc
0xa0000
page fault at 0x403000: 'w' not allowed
page fault at 0x404000: page not mapped
```

## Making it fast: the TLB

Taken literally, the scheme is ruinous. With two levels, each access would need two others to read the tables. The processor therefore keeps recent translations in a small associative memory, the **translation lookaside buffer** (TLB). It works because of [locality](../../computer-architecture/memory-and-parallelism/memory-hierarchy.md): a program that has touched a page is likely to touch the same page again.

Let a memory access take $75\unit{ns}$, let 99% of the translations be found in the TLB, and neglect the time to consult it. Ignoring data caches, the average is

$$
75 + 0.01 \times 2 \times 75 = 76.5\unit{ns}
$$

instead of $3 \times 75 = 225\unit{ns}$. A TLB with 64 entries for 4 KiB pages covers 256 KiB at a time. A program that jumps about over a much larger area will miss often, and larger pages help by letting one entry cover more.

The TLB contains copies, and copies can become out of date. When the kernel changes a table entry, it must remove the old translation from the TLB. When it switches to another process it changes the register that points to the root table. It then either empties the TLB or relies on a process identifier stored with each entry, if the hardware has one.

## Page faults

When no valid translation exists, or the access is not permitted, the hardware raises a **page fault**, a trap into the kernel. This is not necessarily an error. The kernel consults its own records, which say what each region of the address space is meant to contain, and decides.

- The address belongs to no region, or the access is forbidden: the process has made a mistake and is normally terminated. Unix reports a *segmentation fault*.
- The page is on the drive: the kernel finds a free frame, starts the transfer and blocks the process. When the data arrive it updates the table, and the instruction that faulted is executed *again*, this time with success.
- The page has been promised but never used: the kernel supplies a frame filled with zeros.
- The page is shared by two processes after a `fork` and one of them writes to it: the kernel makes a private copy first. This is copy on write.

The second case is **demand paging**. Programs start without being read in full, and the processes together may have more pages than there are frames. The danger is in the cost. If reading a page from a flash drive takes $120\unit{\mu s}$ and a fraction $q$ of accesses faults, the average access time is about $75 + 120\,000\,q$ nanoseconds. To keep the slowdown below 10%, $q$ must be less than $7.5/120\,000 = 6.25 \times 10^{-5}$, one fault in 16,000 accesses. When the pages in active use do not fit in memory, a system may spend most of its time moving them, a condition called **thrashing**.

## Common mistakes

- **Thinking that virtual memory means using the disc as memory.** That is one application. A machine without any drive for this purpose still uses it for isolation, sharing and flexible allocation.
- **Confusing a TLB miss with a page fault.** After a TLB miss the translation is looked up in the page table, usually by hardware, in nanoseconds. A page fault means that the table gives no usable answer, and the kernel must act.
- **Expecting a fault on every wrong address.** Protection works by pages. An index slightly past the end of an array usually falls in a page that is mapped, and silently reads or damages other data of the same process.
- **Comparing pointers from different processes.** The same number means different things in each.

When all frames are occupied, loading a page requires giving up another; the page on page replacement algorithms deals with that choice. The heap of a process is built from the pages described here, and the page on dynamic memory allocation shows how they are divided into pieces of any size.
