---
id: computer-architecture/memory-and-parallelism/raid
title: Redundant arrays of discs
summary: Joining several drives for speed and to survive failures, with mirrors and parity.
prerequisites: [computer-architecture/memory-and-parallelism/storage-devices, computer-architecture/digital-logic/boolean-algebra-and-logic-gates]
tags: [computer-architecture, storage, reliability]
aliases: [RAID, insieme ridondante di dischi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'RAID Organizations for Improved Reliability and Performance: A Not Entirely Unbiased Tutorial'
    author: Alexander Thomasian
    url: https://arxiv.org/abs/2306.08763
    license: CC-BY-4.0
    note: 'Passages on striping and RAID5: RAID0 without redundancy, XOR parity, rotated parity, parity update from old and new data, four accesses per small write.'
---

One drive has a limited speed, a limited size, and will fail some day. Several drives together can offer more of the first two, but on their own they make the third worse: if data is spread over ten drives and all are needed, the failure of any one is enough to lose it. A redundant array, or **RAID**, joins the drives into one logical drive and stores some additional information, so that the content of a failed drive can be computed from the others. The arrangements are known by numbers called levels. They are not a ranking; each is a different exchange between capacity, speed and safety.

## Striping and mirroring

**RAID 0** is pure striping. The logical drive is cut into blocks, and block $i$ goes to drive $i \bmod n$. A long read uses all $n$ drives at once, and small independent requests are spread over them. There is no redundancy, in spite of the name. If each drive fails within a year with probability $p$, independently, the array survives the year with probability $(1-p)^n$. For $p = 0.02$ and $n = 6$ that is $0.98^6 = 0.886$, so data is lost with probability 11.4% instead of 2%.

**RAID 1** is mirroring: each block is written to two drives. A read can be served by either, so two reads can proceed at the same time, but every write is done twice and half the capacity is given up. Striping over mirrored pairs is called **RAID 10**. It survives one failure for certain, and more as long as no pair loses both members.

## Parity: one drive for many

Mirroring spends one drive for each drive protected. The exclusive or, written $\oplus$, does better. For blocks $D_0, \dots, D_{m-1}$ store the **parity block**

$$
P = D_0 \oplus D_1 \oplus \dots \oplus D_{m-1}
$$

computed bit by bit. If $D_j$ is lost, combine $P$ with all the surviving data blocks. Each surviving block occurs twice, once inside $P$ and once directly, and disappears because $a \oplus a = 0$. What remains is $D_j$:

$$
D_j = P \oplus \bigoplus_{i \ne j} D_i
$$

One extra block protects any number of others against one loss. The argument needs to know *which* block is missing. A drive that stops responding tells us that. If a drive silently returns wrong bits, the parity no longer agrees, but it doesn't say who is wrong.

**RAID 4** keeps all parity blocks on one drive, which takes part in every write and becomes the bottleneck. **RAID 5** moves the parity to a different drive in each stripe, so the load is shared.

## Worked example

Take four drives, and blocks of only four bits. One stripe holds the data 1011, 0110 and 1100. The parity is

$$
1011 \oplus 0110 \oplus 1100 = 1101 \oplus 1100 = 0001
$$

Suppose the drive with 0110 fails. The array computes $1011 \oplus 1100 \oplus 0001 = 0111 \oplus 0001 = 0110$, the lost block. It can answer reads in this way while the drive is missing, in **degraded mode**, and it rebuilds the content on a replacement by doing the same for every stripe.

![Four stripes of a RAID 5 array on four drives, with the parity block on a different drive in each stripe; drive 1 has failed, and the right-hand column shows its block recomputed as the exclusive or of the other three.](../../../figures/computer-architecture/memory-and-parallelism/raid5-layout.svg)

Now a program changes one block from 0110 to 0011. The parity must change as well, but the other data blocks are not needed. The new parity is

$$
P' = P \oplus D_\text{old} \oplus D_\text{new} = 0001 \oplus 0110 \oplus 0011 = 0100
$$

because $D_\text{old}$ cancels the old contribution. Directly, $1011 \oplus 0011 \oplus 1100 = 0100$, the same.

## The price of small writes

The last computation needs the old data and the old parity. A write of a single block done in this way costs **four** operations: read old data, read old parity, write new data, write new parity. A write that covers a whole stripe avoids this, since the parity follows from the new data alone. For this reason controllers and file systems try to collect small writes into large ones.

Take six drives of $10\unit{TB}$, each able to do 100 random operations per second (a round number, plausible for magnetic discs). The 600 operations per second are divided by the cost of one small write:

| level | usable capacity | certain to survive | operations per small write | small writes per second |
|---|---|---|---|---|
| RAID 0 | 60 TB | no failure | 1 | 600 |
| RAID 10 | 30 TB | 1 drive | 2 | 300 |
| RAID 5 | 50 TB | 1 drive | 4 | 150 |
| RAID 6 | 40 TB | 2 drives | 6 | 100 |

Small reads reach about 600 per second in every row, because a healthy array reads only the block it wants. In general RAID 5 with $n$ drives of equal size offers $n - 1$ drives of capacity, RAID 6 offers $n - 2$ and RAID 10 offers $n/2$. With $n = 2$, RAID 5 has one data block and $P = D_0$ in each stripe: it has turned into a mirror, as it should.

## Two failures

During a rebuild, RAID 5 has no protection left, and rebuilding means reading the other drives from beginning to end. With large drives this takes many hours, and a single unreadable sector is enough to lose a block. Suppose a drive specification allows one unreadable bit in $10^{15}$ read, and take it at face value with errors independent. Rebuilding one of the six drives reads $5 \times 10^{13}$ bytes, or $4 \times 10^{14}$ bits. The expected number of errors is $0.4$, and the probability of at least one is about $1 - e^{-0.4} = 33\%$. Real drives often do better than the specification, but the order of magnitude explains why a second redundant block is popular.

**RAID 6** adds a block $Q$ that must give information independent of $P$; a copy of $P$ would not help if two data blocks were lost. In a common construction bytes are treated as elements of a finite field with 256 elements, and

$$
Q = g^0 D_0 + g^1 D_1 + \dots + g^{m-1} D_{m-1}
$$

where $+$ is the exclusive or and $g$ is an element whose powers $g^0, \dots, g^{254}$ are all different. If $D_i$ and $D_j$ are lost, moving the known terms to the other side leaves two equations,

$$
D_i + D_j = A, \qquad g^i D_i + g^j D_j = B
$$

Multiplying the first by $g^j$ and adding it to the second removes $D_j$ and gives $(g^i + g^j) D_i = B + g^j A$. The factor is not zero because $g^i \ne g^j$, so one can divide by it. This works for up to 255 data drives. If a data block and $P$ are lost, $Q$ alone gives the data block. The idea is that of [Reed-Solomon codes](../../information-theory/channel-coding/reed-solomon-codes.md), used here for erasures.

## The write hole

Data and parity are on different drives, so they cannot be written at exactly the same instant. If the power fails between the two writes, the stripe is inconsistent. Nothing appears wrong until a drive fails later: then the reconstruction uses a parity that doesn't match and produces a wrong block, possibly one that nobody was writing at the time. In the example, if the new data 0011 was written but the parity stayed 0001, a later loss of the drive holding 1011 would give $0011 \oplus 1100 \oplus 0001 = 1110$. Remedies are a memory with a battery, a log of stripes being modified, or a file system that writes new stripes elsewhere and never modifies a live one.

## Common mistakes

**Treating RAID as a backup.** A deleted file is deleted on all drives at once, and so is one that a faulty program overwrites. Fire and theft take the whole array. RAID keeps a system running through a drive failure; a backup keeps old versions in another place.

**Assuming independent failures.** Drives bought together, used in the same way in the same box, tend to fail closer in time than independent ones. Calculations that multiply small probabilities are optimistic.

**Forgetting to read.** Sectors that nobody reads can decay unnoticed until a rebuild needs them. Arrays are therefore read through regularly, in an operation called scrubbing, while redundancy is still available to repair what is found.

**Never replacing the failed drive.** A degraded array works, more slowly, and may go unnoticed. Without monitoring, redundancy only postpones the loss.

## Connections

Parity across drives uses the algebra of the [exclusive or](../digital-logic/boolean-algebra-and-logic-gates.md), and the four operations of a small write are costly because of the access times described in [storage devices](storage-devices.md). [File systems](../../operating-systems/memory-and-storage/file-systems.md) are placed on top of the logical drive, and large distributed systems apply the same choice between copies and parity to whole machines.
