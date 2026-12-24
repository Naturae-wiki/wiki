---
id: operating-systems/memory-and-storage/file-systems
title: File systems
summary: Organising numbered blocks of storage into files and directories, with inodes and indirect blocks, free-space bitmaps, links, and a journal that keeps the structure consistent after a crash.
prerequisites: [computer-architecture/memory-and-parallelism/storage-devices, operating-systems/processes-and-scheduling/operating-system-kernel]
tags: [operating-systems, file-systems, storage, journaling]
aliases: [file system, filesystem, archiviazione dei file]
references:
  - title: "Operating Systems and Middleware, chapter Files and Other Persistent Storage"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked inodes, indirect blocks, extents, bitmaps, block groups, directories, links, metadata integrity and journaling.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [disc or solid-state drive](../../computer-architecture/memory-and-parallelism/storage-devices.md) offers the computer something very bare: blocks numbered $0, 1, 2, \dots$, each of which can be read or written. It does not know which blocks belong together, what they are called or which are free. A **file system** supplies that knowledge. It turns the row of blocks into files with names and lengths, arranged in directories, and it stores the information needed to do so in blocks of the same device, so that everything is found again after the power has been off.

The part of the [kernel](../processes-and-scheduling/operating-system-kernel.md) that does this answers requests such as "read 100 bytes of this file from position 5,000". Everything on this page follows from three questions: where is a given byte of a file, which file has a given name, and what happens if the machine stops halfway through a change?

## Two kinds of content

The device holds **data**, the contents of the files, and **metadata**, the file system's own records about them. This page describes the traditional Unix design, which modern Linux file systems still resemble. Its main areas are:

- a table of **inodes**, one per file;
- the data blocks, usually of 4,096 bytes;
- two **bitmaps**, with one bit for each inode and for each data block, telling which are in use.

A bitmap is compact. One block of 4,096 bytes holds 32,768 bits and so describes 32,768 blocks, or $128\unit{MiB}$ of data.

Files occupy whole blocks. A file of 5,000 bytes takes two, and the unused 3,192 bytes of the second are lost to **internal fragmentation**. Larger blocks waste more in this way but need fewer entries to describe a large file.

## The inode

An **inode** (index node) is a small record of fixed size with what the system knows about one file: its length, owner, permissions and times, and the numbers of the blocks that hold its data. The name is missing from this list, for a reason given below.

A fixed-size record cannot list the blocks of an arbitrarily large file. The traditional solution is an unbalanced tree. Suppose blocks of 4,096 bytes and block numbers of 4 bytes, so one block can hold 1,024 numbers. The inode contains:

- 12 **direct** entries, giving data blocks 0 to 11 of the file;
- one **single indirect** entry, the number of a block that holds the next 1,024 numbers;
- one **double indirect** entry, the number of a block of 1,024 numbers of such indirect blocks;
- one **triple indirect** entry, with one level more.

The largest file this map can describe has

$$
12 + 1024 + 1024^2 + 1024^3 = 1\,074\,791\,436
$$

blocks, a little over $4\unit{TiB}$. The four terms correspond to $48\unit{KiB}$, $4\unit{MiB}$, $4\unit{GiB}$ and $4\unit{TiB}$. The tree is lopsided on purpose. Most files are small, and they need nothing beyond the inode; only the far end of a large file pays for the extra levels.

## Finding a byte

Where is byte 4,500,000 of a file of 5,000,000 bytes? Since $4\,500\,000 = 1098 \times 4096 + 2592$, it is byte 2,592 of the file's block 1098. The direct entries cover blocks 0 to 11 and the single indirect block covers 12 to 1035. Block 1098 is number $1098 - 1036 = 62$ after that, so it is reached through entry 0 of the double indirect block and then entry 62 of the indirect block found there.

```python
def locate(byte, block=4096, direct=12, per_block=1024):
    n, offset = divmod(byte, block)
    if n < direct:
        return "direct", [n], offset
    n -= direct
    for level, name in enumerate(("single", "double", "triple"), start=1):
        if n < per_block ** level:
            path = [n // per_block ** k % per_block for k in reversed(range(level))]
            return name, path, offset
        n -= per_block ** level

for byte in (5000, 100_000, 4_500_000):
    print(byte, locate(byte))
```

```output
5000 ('direct', [1], 904)
100000 ('single', [12], 1696)
4500000 ('double', [0, 62], 2592)
```

![The block map of the example file. The thick path leads from the inode through the double indirect block and one indirect block to block 1098, which holds byte 4,500,000.](../../../figures/operating-systems/memory-and-storage/inode-block-map.svg)

With the inode already in memory, this takes three block reads, two of metadata and one of data. The file has 1,221 data blocks and three indirect blocks, so the map costs about 0.25% extra. Reading the whole file in order does not triple the work, because an indirect block stays in memory once it has been read.

An alternative used by many newer file systems is to record **extents**: "file blocks 0 to 1220 are at device blocks 80,000 to 81,220" is a single entry. It pays off when files are stored in long consecutive runs, which file systems try to arrange anyway because sequential access is fast.

## Directories and names

A **directory** is a file whose contents are pairs of a name and an inode number. To open `/home/ada/notes.txt`, the kernel starts from the inode of the root directory, whose number is fixed, and works along the path. It reads the root directory to find the number for `home`, reads that inode and the directory contents to find `ada`, reads those to find `notes.txt`, and finally reads the inode of the file. If nothing were in memory and each directory fitted in one block, this would be 7 reads: four inodes and three directory blocks. Kernels cache recent results, so the usual cost is far lower.

Since the name is in the directory and not in the inode, one file can have several names. Each is a **hard link**, and none is more genuine than another. The inode counts them. Deleting a name reduces the count, and the blocks are released when the count is zero and no process has the file open. A **symbolic link** is different: a small file that contains a path. It can point to a directory or into another file system, but it is left dangling if its target is removed.

## A crash in the middle

Appending one block to a file changes three things on the device: the new data block, the inode (new length and block number) and the bitmap (block now in use). The device writes them one at a time, and power can fail between any two. If only some have been written, four of the possible outcomes are these.

| Written | State found |
|---|---|
| data only | the append is lost, nothing is damaged |
| bitmap only | the block is marked as used but belongs to no file: space is lost |
| inode only | the file points to a block with old contents that is still marked as free |
| bitmap and inode | structure consistent, but the file ends in old contents |

The third case is the dangerous one. The free block may be given to a second file, and then two files overwrite each other. One remedy is to check the whole structure after every crash, comparing all inodes with the bitmaps. It works, but its time grows with the size of the file system.

## Journaling

A **journal** makes the change of metadata all or nothing. It is a reserved area of the device in which the file system writes what it is about to do before doing it:

1. write the data block in its final place;
2. write the new versions of the inode and bitmap blocks to the journal;
3. write a **commit record** to the journal;
4. write the inode and the bitmap in their final places, at leisure;
5. release the space in the journal.

![The order of writes for an append, and the outcome of a crash. The commit record is a single small write, so the change either has happened or has not.](../../../figures/operating-systems/memory-and-storage/journal-recovery.svg)

After a crash, the system reads the journal. A group of changes without a commit record is ignored, and the file is as it was before. A group with one is written in place again. Doing so twice does no harm, because each step stores a complete value and does not add to an old one, so a crash during recovery is harmless too. The work is proportional to the length of the journal and not to the size of the file system.

The argument rests on order: the commit record must not reach the device before what it commits. The drive must be told to empty its write buffer between steps, or a checksum must reveal an incomplete group.

## Common mistakes

A successful `write` does not mean that the data are on the device. They are normally in main memory and will be written seconds later. A program that needs certainty calls `fsync` and waits.

A journal protects the structure, not necessarily the contents. In the scheme above only metadata go through it. A program that overwrites a file in place may find a mixture of old and new blocks after a crash.

Deleting a file is not erasing it. The name goes and the blocks are marked as free, but their contents normally stay until they are reused. (A solid-state drive that is told which blocks are free may erase them earlier.)

A journal is also not a backup, since it is on the same device. Databases use the same idea of writing the intention first, for changes that span many records; the later page on write-ahead logging develops it.
