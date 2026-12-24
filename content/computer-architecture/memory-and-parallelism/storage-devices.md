---
id: computer-architecture/memory-and-parallelism/storage-devices
title: Storage devices
summary: How magnetic discs and flash memory keep data without power, what an access costs on each, and why those costs lead software to read in large blocks and to write by appending.
prerequisites: [computer-architecture/memory-and-parallelism/memory-hierarchy]
tags: [storage, hard-disc, flash-memory, performance]
aliases: [memorie di massa, dischi magnetici e memorie flash, "hard disk e SSD"]
references:
  - title: "Operating Systems and Middleware, chapter Files and Other Persistent Storage"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked sectors, tracks and cylinders, seek time and rotational latency, disc cache buffers, request queues and the value of locality.
  - title: "Dive into Deep Learning, section Hardware"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computational-performance/hardware.md
    license: CC-BY-SA-4.0
    note: Checked 7,200 rpm, typical bandwidths and operations per second of discs and SSDs, flash block sizes and wear.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Main memory forgets when the power goes off. Something further down the [memory hierarchy](memory-hierarchy.md) has to keep programs and files, and it should be cheap enough to hold a great deal of them. Two technologies do most of this work today: magnetic discs, which move a reading head to the data, and flash memory, which has no moving parts but cannot overwrite what it has written without erasing it first.

Both are **block devices**. The computer sees a numbered array of fixed-size blocks and may ask to read or write some of them; a single byte cannot be requested. Both also share a pattern: starting an access is expensive, continuing it is cheap. Much of the design of file systems and databases follows from that one fact.

## The magnetic disc

A hard disc has one or more platters coated with magnetic material and spinning together at constant speed, often 7,200 revolutions per minute. A head floats over each surface, and normally all the heads move together on one arm. With the arm at rest, the part of a surface that passes under a head is a circle called a **track**. Each track is divided into **sectors** of 512 or 4,096 bytes, the smallest units the disc reads or writes. A bit is recorded as the direction of magnetisation of a tiny region, which stays as it is without power.

An access has three parts:

1. the **seek**, in which the arm moves to the right track;
2. the **rotational latency**, the wait until the wanted sector comes round;
3. the **transfer**, while the sectors pass under the head.

For a request of $s$ bytes, with average seek time $t_\text{seek}$, time per revolution $T$ and transfer rate $r$, the average time is

$$
t(s) = t_\text{seek} + \frac{T}{2} + \frac{s}{r}
$$

The term $T/2$ is an average. If requests arrive at moments unrelated to the rotation, the wanted sector is equally likely to be anywhere on the circle, so the wait is uniform between $0$ and $T$ and its mean is $T/2$.

## A worked example

Take a disc with $7200$ revolutions per minute, an average seek of $8\unit{ms}$ and a transfer rate of $150\unit{MB/s}$ (here $1\unit{MB} = 10^6$ bytes). These are round figures of a plausible size, not those of a particular product.

One revolution lasts $60/7200\unit{s} = 8.33\unit{ms}$, so the mean rotational latency is $4.17\unit{ms}$. Reading one block of $4096$ bytes at a random place takes

$$
t = 8 + 4.17 + \frac{4096}{150\times10^{6}}\times 10^3 = 8 + 4.17 + 0.027 = 12.19\unit{ms}
$$

Only $0.2\%$ of that time is spent transferring data. The disc completes $1/0.01219 \approx 82$ such reads per second, which is $0.34\unit{MB/s}$.

Now read a file of $100\unit{MB}$. Stored in one run, it needs one positioning and then the transfer: $12.17 + 100/150 \times 1000 \approx 679\unit{ms}$, neglecting the short moves between neighbouring tracks. Cut into $24\,415$ blocks scattered at random and read one at a time, it needs $24\,415 \times 12.19\unit{ms} \approx 298\unit{s}$, about 440 times as long. The bytes are identical; only their placement differs.

It is useful to ask how large a request must be for the transfer to take as long as the positioning. The answer is $s = 0.01217\unit{s} \times 150\unit{MB/s} \approx 1.8\unit{MB}$. Requests much smaller than this mostly pay for movement.

![Speed actually obtained when requests of a given size are made one at a time at random places, computed from the model for the disc and the flash drive of the examples. Both curves climb in proportion to the request size while the starting cost dominates and flatten at the transfer rate; dots mark the size at which the two costs are equal.](../../../figures/computer-architecture/memory-and-parallelism/storage-throughput.svg)

## Letting the disc choose the order

When several requests are waiting, serving them in order of arrival wastes movement. Suppose the head is at track 50 and the queue holds tracks 90, 10, 80, 20. In order of arrival the arm travels $40 + 80 + 70 + 60 = 250$ tracks. Sweeping downwards first and then upwards, in the order 20, 10, 80, 90, it travels $40 + 80 = 120$. This **elevator** order is a classic of operating systems. Drives now accept a queue of requests and order it themselves, since they also know the angle at which each sector lies. Software helps by handing over many requests together instead of waiting for each.

## Flash memory

A flash cell is a transistor with an electrically isolated layer in which charge can be trapped. The trapped charge alters the voltage at which the transistor starts to conduct, so the cell is read by testing whether it conducts at a chosen voltage. The insulation keeps the charge for a long time without power, though not for ever.

Cells may store more than one bit by distinguishing more levels of charge: $b$ bits need $2^b$ levels, so three bits need eight. The levels lie closer together, and such cells are slower to write and tolerate fewer rewrites.

In the NAND flash used in solid-state drives (SSDs), cells are grouped into **pages** of some kilobytes, the unit of reading and writing, and pages into **blocks** of hundreds of kilobytes or several megabytes. The rules are asymmetric:

- a page can be written only if it has been erased since it was last written;
- erasing works on a whole block, and takes much longer than writing a page;
- each block survives a limited number of erasures, often a few thousand.

With no arm to move, a random read costs perhaps $80\unit{\mu s}$ before the transfer starts. At $3\unit{GB/s}$, a page of 4,096 bytes adds only $1.4\unit{\mu s}$, so one request at a time gives about $12\,300$ reads per second, 150 times as many as the disc above. A drive has many flash chips working in parallel, and real SSDs reach hundreds of thousands of reads per second when many requests are outstanding.

## Never in place

Suppose a block has 256 pages and one page changes. Updating it in place would mean copying the block out, erasing it and writing 256 pages. If the page changed once a second and the block tolerated 1,000 erasures, it would be worn out in 1,000 seconds, about 17 minutes.

An SSD therefore writes the new version to an erased page elsewhere and marks the old one as stale. A table inside the drive, the **flash translation layer**, records where each logical block now lives, so the computer never notices the move. Two duties follow. **Garbage collection** picks a block with stale pages, copies its valid pages to a new place and erases it. **Wear levelling** spreads erasures over all the blocks.

![Three pages of a small flash device are rewritten. The new versions go to erased pages and the old ones become stale; then the remaining valid page D is copied out so that block 0 can be erased. Three writes by the computer have cost four page writes in flash.](../../../figures/computer-architecture/memory-and-parallelism/flash-update.svg)

The copying has a price. If a fraction $u$ of the pages in the collected block is still valid, collecting it costs $uN$ page writes for a block of $N$ pages and leaves room for $(1-u)N$ new ones. The flash performs $N$ writes for every $(1-u)N$ requested, a **write amplification** of

$$
W = \frac{1}{1-u}
$$

In the figure $u = 1/4$ and $W = 4/3$, as counted there. When whole blocks become stale together, $u = 0$ and nothing is copied. As $u \to 1$ the cost grows without bound, which is why drives keep spare capacity hidden and why a nearly full drive may write more slowly. The computer can also tell the drive which blocks belong to deleted files (the TRIM command), so that they need not be copied.

## What software does about it

Programs avoid small scattered accesses. File systems try to put a file in consecutive blocks and read ahead. Databases keep search trees whose nodes fill a whole block, so that each expensive access eliminates as many keys as possible. Logs are written by appending, which suits both technologies: the disc arm stays put, and in flash the data written together tend to become stale together.

Operating systems also collect writes in main memory and send them later. A program that must know its data are safe has to ask for them to be forced to the device, and even then a drive with a volatile write buffer must be told to empty it. The later pages on file systems and on write-ahead logging depend on this.

## Common mistakes

Bandwidth and access time are different quantities. Two discs in parallel can double the data delivered per second, but a single small read is no faster.

An SSD does not make layout irrelevant. In the example, one-at-a-time random page reads give $4096\,\text{bytes}/81.4\unit{\mu s} \approx 50\unit{MB/s}$, a sixtieth of the drive's $3\unit{GB/s}$. The penalty is smaller than on a disc and can be hidden by parallel requests, but it exists.

Overwriting a file on an SSD does not destroy the old contents at once: they may remain in stale pages until garbage collection.

Finally, persistent does not mean safe. Discs and SSDs fail, sometimes entirely and without warning, and a second copy elsewhere is the remedy.
