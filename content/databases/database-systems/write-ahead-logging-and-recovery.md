---
id: databases/database-systems/write-ahead-logging-and-recovery
title: Write-ahead logging and recovery
summary: Surviving crashes by writing the log before the data, then redoing what was logged and undoing what was not committed.
prerequisites: [databases/database-systems/transactions, computer-architecture/memory-and-parallelism/storage-devices]
tags: [databases, transactions, recovery, logging]
aliases: [log write-ahead, giornale delle transazioni, "WAL"]
references:
  - title: "Operating Systems and Middleware, chapter Transactions"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/transactions.tex
    license: CC-BY-SA-3.0
    note: Checked the write-ahead rules, undo and redo entries, idempotent recovery, why a sequential log is faster than writing the data in place, and checkpoints.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A database promises that a committed [transaction](transactions.md) survives a crash and that an unfinished one leaves no trace. Keeping that promise would be easy if every change went straight to the right place on the disk in one indivisible step. It does not. Changes are made in main memory, which a crash erases. The disk writes one block at a time, and a transaction may touch many blocks in distant places.

The solution is a diary. Before changing anything on disk, the database writes in a **log** what it is about to change, with enough detail to repeat the change or to reverse it. The log is only ever extended at its end. After a crash, reading the diary tells the system which changes to repeat and which to reverse.

## Why the disk can hold a wrong state

The database keeps recently used pages in memory, in a **buffer pool**. Transactions read and change them there. Changed pages, called dirty, go to disk at times chosen for efficiency, and these have little to do with commits. So at the moment of a crash two things may be wrong:

- a page changed by a *committed* transaction has not reached the disk, and the change must be **redone**;
- a page changed by an *uncommitted* transaction has already reached it, for example because memory was needed for other pages, and the change must be **undone**.

One could forbid both. Writing all of a transaction's pages at commit makes redo unnecessary, and keeping uncommitted pages in memory makes undo unnecessary. The price is many scattered writes at each commit in the first case, and a limit on the size of transactions in the second. Most systems allow both situations and repair them from the log.

## The two rules

Each change adds a record to the log containing the transaction, the item, its **old value** and its **new value**. A commit adds a commit record. Records are numbered in order by a **log sequence number**. The log too is collected in memory first, then written to disk, always from the oldest record on. Two rules say when that must have happened:

1. **Log before data.** A changed page may be written to disk only after the log records of its changes are on disk.
2. **Log before answer.** A commit is reported to the user only after the commit record, and so every earlier record, is on disk.

The first rule guarantees that whenever a premature change is on disk, the old value needed to remove it is on disk as well. The second guarantees that the new values of every transaction reported as committed can be found again. Together they are called **write-ahead logging**.

The instant at which the commit record reaches the disk decides the fate of the transaction. If the crash comes just before, the transaction is undone; if just after, it survives, even if the user never received the answer.

## Recovery

After a crash the system reads the log on disk and works in two passes.

**Redo.** Go through the log from the oldest record to the newest and write each new value again, for *all* transactions, including those that did not finish. The data are then as they were in memory when the last surviving record was written. Meanwhile note which transactions have a commit record.

**Undo.** Go through the log from the newest record to the oldest and, for every change by a transaction without a commit record, write the old value back.

The directions matter. If an item was changed several times, the last write must win: in redo that is the newest value, and in undo the oldest of the values to be restored.

Here is an example with four items and three transactions, assuming that each item lives on its own page. The crash comes after record 6.

![The log of the example and the four items at each stage. At the crash the disk holds a mixture: B is too old, while A and C contain uncommitted changes. Redo brings every item to its last logged value, and undo then removes the changes of T2 and T3, which have no commit record.](../../../figures/databases/database-systems/log-recovery.svg)

The initial values are $A = 100$, $B = 50$, $C = 10$, $D = 5$. Transaction $T_1$ transferred 30 and committed; $T_2$ and $T_3$ were still running. Record 5 comes after $T_1$'s commit, as it must if $T_1$ kept $A$ locked until then. The disk holds $A = 60$, $B = 50$, $C = 15$, $D = 5$. Redo gives $A = 60$, $B = 80$, $C = 15$, $D = 6$. Undo treats record 6 ($D \leftarrow 5$), record 5 ($A \leftarrow 70$) and record 2 ($C \leftarrow 10$). The result, $A = 70$, $B = 80$, $C = 10$, $D = 5$, is exactly the effect of $T_1$ alone.

```python
start = {"A": 100, "B": 50, "C": 10, "D": 5}
log = [("T1", "A", 100, 70), ("T2", "C", 10, 15), ("T1", "B", 50, 80), ("T1", "commit"),
       ("T3", "A", 70, 60), ("T2", "D", 5, 6)]

def recover(log, disk):
    data = dict(disk)
    finished = {r[0] for r in log if r[1] == "commit"}
    for r in log:                                   # redo, oldest first
        if r[1] != "commit":
            data[r[1]] = r[3]
    for r in reversed(log):                         # undo, newest first
        if r[1] != "commit" and r[0] not in finished:
            data[r[1]] = r[2]
    return data

print(recover(log, {"A": 60, "B": 50, "C": 15, "D": 5}))
```

```output
{'A': 70, 'B': 80, 'C': 10, 'D': 5}
```

## Why it is correct, even if recovery crashes

Consider one item. Because of rule 1, its value on disk is the initial one or one written by a record that is in the log on disk. If the item was changed at all, redo ends by writing its last logged value, whatever was there before. So after redo the state no longer depends on which pages had happened to reach the disk.

For undo, assume that a transaction keeps each item it has changed locked until it ends. Then no other transaction changes the item in the meantime, so for each item the changes of an unfinished transaction are the last ones in the log. Undoing them from newest to oldest leaves the old value of the first, which is the value left by the last finished transaction.

Writing a value twice has the same effect as writing it once: the operations are **idempotent**. If the machine crashes during recovery, each item on disk again holds the initial value or one that appears in the log, so recovery can start from the beginning.

The argument covers every crash point and every combination of old and new pages. For the small example all of them can be tried:

```python
from itertools import product

tried = 0
for n in range(len(log) + 1):                       # n records reached the log on disk
    done = log[:n]
    right = dict(start)
    for r in done:
        if r[1] != "commit" and (r[0], "commit") in done:
            right[r[1]] = r[3]
    history = {x: [v] + [r[3] for r in done if r[1] == x] for x, v in start.items()}
    for values in product(*history.values()):       # any logged version may be on disk
        disk = dict(zip(start, values))
        once = recover(done, disk)
        assert once == right and recover(done, once) == right
        tried += 1
print(tried, "crash states recovered")
```

```output
59 crash states recovered
```

A transaction that is rolled back while the system runs needs one addition. Later transactions may then change the same items, so recovery must not undo it a second time. The rollback therefore logs its own restoring writes like any other change and ends with a record saying that the transaction is finished. Redo repeats both the changes and their reversal. For the same reason, recovery must record that the transactions it undid are finished, for example by logging its undo in this way, before new transactions begin. Otherwise a second crash would undo them again, over newer committed values.

## Why this is faster

It seems wasteful to write each change twice, once in the log and once in place. But only the log has to be written before the answer, and it is written sequentially. Suppose that a transaction changes 10 pages scattered on a [hard disc](../../computer-architecture/memory-and-parallelism/storage-devices.md) with 12.2 ms per random access. Writing them at commit takes about 122 ms. The log needs one short sequential write, and the pages can follow later, when several changes to the same page may be combined into one write.

On a disc at 7,200 revolutions per minute, a second small write next to the first must wait for almost a full turn, 8.33 ms, so commits forced out one by one are limited to about 120 per second. **Group commit** removes this limit: commits that arrive while a write is in progress wait and go out together in the next one. With 50 commits per write, the same disc completes about 6000 per second.

## Checkpoints

Without further measures, recovery would read the log from the first day of the database. A **checkpoint** limits this. In the simplest form, the system pauses, writes the log and then all dirty pages to disk, and records in the log that this has been done and which transactions are still running. Redo can start from the last checkpoint, since all earlier changes are in place. Undo may have to go further back, to the first record of the oldest transaction that was running at the checkpoint and never finished.

Pausing is unpleasant, so real systems write a list of dirty pages instead, and flush them gradually. Many also store in each page the number of the last log record applied to it. During redo, a record whose number is not larger than that of the page is skipped.

## Common mistakes

**Believing that a write is on disk because the call returned.** The operating system and the drive have buffers of their own. The database must ask for the data to be forced to the device, and rule 2 fails if a drive claims to have done it while the data are in volatile memory. Turning this step off makes a system fast and removes durability.

**Treating the log as a backup.** It repairs the tables after a loss of memory. If the disk itself is lost, one needs a copy of the database and all the log written since that copy, stored on another device.

**Deleting the log to save space.** Records older than the last checkpoint and than every running transaction may be dropped. The others are part of the data.

The same idea appears in journaling file systems, which log changes to their directories and tables of blocks. Replicated databases go further: the log is sent to other machines, which stay up to date by redoing it.
