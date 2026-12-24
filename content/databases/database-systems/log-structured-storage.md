---
id: databases/database-systems/log-structured-storage
title: Log-structured storage
summary: Turning random writes into sequential ones with sorted runs that are merged later, and what this costs in reads, space and repeated copying.
prerequisites: [algorithms-and-data-structures/data-structures/b-trees, databases/database-systems/write-ahead-logging-and-recovery, algorithms-and-data-structures/data-structures/bloom-filters]
tags: [databases, storage, data-structures]
aliases: [memorizzazione strutturata a log, albero LSM, log-structured merge-tree]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction (chapter on persistent storage)"
    author: Max Hailperin
    url: https://github.com/max-hailperin/Operating-Systems-and-Middleware--Supporting-Controlled-Interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked only the remark on log-structured file systems, which write new versions to free locations as a log instead of overwriting.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A B-tree keeps every key in its place. To change one row of 100 bytes, the database finds the page that holds it, modifies it in memory and sooner or later writes the whole page back, perhaps 8 kilobytes. If the changed keys are scattered, so are the pages. Storage devices handle this badly: a disk has to move its head for each page, and flash memory, which cannot overwrite in place, has to relocate data internally.

Log-structured storage never updates a file in place. New data is collected in memory, sorted, and written out in one long sequential piece. Old versions stay where they are until a background process merges the pieces and drops what is obsolete. Writing becomes cheap at once, and the bill arrives later, in the form of merging and of reads that have several places to look.

## The parts of an LSM tree

The usual form is the **log-structured merge-tree**, or LSM tree. It stores pairs of key and value.

- The **memtable** is a sorted structure in memory, such as a balanced search tree, that receives all writes.
- The **log** on disk receives each write as well, appended at the end. It exists to rebuild the memtable after a crash, as in [write-ahead logging](write-ahead-logging-and-recovery.md).
- **Sorted runs** are files of pairs in key order that are never modified. When the memtable is full, it is written out as a new run, and its part of the log can be discarded.

Each run carries a sparse index in memory, with the first key of every block. The index is small, because the run is sorted: to find a key, one looks for the last block whose first key is not greater, and reads that block alone.

An update is simply a new pair with the same key. A deletion cannot remove the key from older runs, so it writes a special marker, the **tombstone**, that says the key is gone.

## Reading: the newest version wins

To read a key, look in the memtable, then in the runs from the newest to the oldest, and stop at the first occurrence. A value found there is the answer, and a tombstone means that the key does not exist.

This is correct because of an invariant: for each key, every version in a newer place was written later than every version in an older place. Flushing the memtable preserves it, since the memtable is newer than all runs and becomes the newest run. Merging preserves it as long as the merged runs are adjacent in age and the newest of the merged versions is kept.

A lookup of a key that does not exist would search every run. For that reason each run usually has a [Bloom filter](../../algorithms-and-data-structures/data-structures/bloom-filters.md) in memory. If the filter says no, the run is skipped, which is safe because the filter has no false negatives. With 10 runs and a false positive rate of 1 per cent, looking up an absent key reads $10 \times 0.01 = 0.1$ blocks on average instead of 10. The filters do not help with a range such as all keys from `d` to `k`: there, all runs that overlap the range must be read and merged.

## A small tree by hand

Let the memtable hold three pairs, and write in this order: d = 1, a = 1, f = 1, a = 2, c = 1, delete d, f = 2.

The first three fill the memtable, which is flushed as run 1: a = 1, d = 1, f = 1. The next three become run 2: a = 2, c = 1, and a tombstone for d. The last write stays in memory.

Reading f finds 2 in the memtable. Reading a finds 2 in run 2 and never reaches run 1. Reading d meets the tombstone in run 2 and reports that the key is absent, although run 1 still contains d = 1.

![The small tree of the text. The memtable and two runs are searched from the newest to the oldest, and merging the two runs keeps the newest version of each key. The tombstone of d disappears because no older run exists.](../../../figures/databases/database-systems/lsm-tree.svg)

The program follows the same rules.

```python
GONE = "gone"                       # the tombstone

class LSM:
    def __init__(self, capacity=3):
        self.memtable, self.runs, self.capacity = {}, [], capacity

    def put(self, key, value):
        self.memtable[key] = value
        if len(self.memtable) == self.capacity:
            self.runs.insert(0, sorted(self.memtable.items()))  # newest first
            self.memtable = {}

    def get(self, key):
        for place in [self.memtable] + [dict(r) for r in self.runs]:
            if key in place:
                return None if place[key] == GONE else place[key]
        return None

    def compact(self):
        merged = {}
        for run in reversed(self.runs):   # oldest first, newer overwrite
            merged.update(run)
        self.runs = [sorted((k, v) for k, v in merged.items() if v != GONE)]

t = LSM()
for k, v in [("d", 1), ("a", 1), ("f", 1), ("a", 2), ("c", 1), ("d", GONE), ("f", 2)]:
    t.put(k, v)
print(t.runs)
print([t.get(k) for k in "acdf"])
t.compact()
print(t.runs)
print([t.get(k) for k in "acdf"])
```
```output
[[('a', 2), ('c', 1), ('d', 'gone')], [('a', 1), ('d', 1), ('f', 1)]]
[2, 1, None, 2]
[[('a', 2), ('c', 1), ('f', 1)]]
[2, 1, None, 2]
```

A dictionary and a full sort keep the program short. A real system searches blocks through the index, and it merges runs as streams.

## Compaction

Without merging, the number of runs would grow for ever and reads would slow down. **Compaction** reads several runs, merges them as [merge sort](../../algorithms-and-data-structures/searching-and-sorting/merge-sort.md) does, writes one new run and then deletes the old ones. Input and output are sequential, and only a block of each run has to be in memory.

For each key only the newest version is copied, unless an open transaction still needs an older one. A tombstone may be dropped only if no older run outside the merge can contain the key. If it is dropped earlier, the old value becomes visible again.

There are two basic policies. Let runs be organised in levels, each $T$ times as large as the one before.

In **levelled** compaction each level holds one sorted run, usually split into many files. When a level is full, part of it is merged into the next. A piece of data moving down is merged with up to about $T$ times as much data already there, so all of that is rewritten.

In **tiered** compaction a level collects about $T$ runs of similar size, which are then merged into one run on the next level. A pair is copied about once per level, but there are up to $T$ runs per level to search.

## Counting the cost

**Write amplification** is the number of bytes written to storage for each byte the user writes. Suppose the memtable holds 64 MB, $T = 10$, and the data amounts to 64 GB, taken as $64\,000$ MB. The levels have capacities of 640, 6400 and $64\,000$ MB, so there are 3, since $64 \times 10^3 = 64\,000$.

| Policy | Copies per pair, at most about | Runs to search, at most about |
|---|---|---|
| Levelled | $T \times 3 = 30$ | $3$ |
| Tiered | $3$ | $T \times 3 = 30$ |

These are rough upper estimates that ignore the log, the first flush and the memtable. They show the trade: what one policy saves in writing it pays in reading. The two columns differ by the factor $T$, so with $T = 2$ the policies are close, and as $T$ grows they move apart.

A B-tree that writes back an 8000-byte page for each changed row of 100 bytes has write amplification 80 in this simple count. If several changes fall on the same page before it is written, the figure drops accordingly. With keys inserted in increasing order, a B-tree fills page after page and the advantage of the LSM tree largely disappears.

There is also **space amplification**, the room taken by obsolete versions. A tiered tree may keep several versions of the same key, and it needs free space for the output of a merge before the inputs can be deleted.

## Common mistakes

**Calling the writes free.** Each pair is written again in later merges. If data arrives faster than compaction can absorb it, runs pile up, and the system has to slow down the writers.

**Believing that deletion frees space.** It first adds a tombstone. Space returns only when compaction brings the tombstone and the old value together.

**Skipping the log.** The memtable is lost in a crash. A write may be confirmed as durable only once its log record has reached storage.

**Comparing with a B-tree in general terms.** A B-tree has one place for each key, which favours point reads and range scans. The LSM tree favours heavy, scattered writing. The workload decides.

## Where it fits

A [B-tree](../../algorithms-and-data-structures/data-structures/b-trees.md) and an LSM tree offer the same operations: search, insertion, deletion and scans in key order. Many [non-relational databases](non-relational-databases.md) use LSM trees, and some relational systems can too. The same idea appears in log-structured file systems, which write new versions of blocks to free locations instead of overwriting. Column stores and search engines also collect changes in memory and merge immutable files in the background, because their compressed files are expensive to modify in place.
