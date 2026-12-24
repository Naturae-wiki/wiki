---
id: computer-networks/distributed-systems/mapreduce
title: MapReduce
summary: Processing large data sets on many machines by writing two functions, map and reduce, while the system handles the shuffle between them, scheduling and recovery from failures.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/merge-sort, computer-networks/network-foundations/packet-switching]
tags: [distributed-systems, parallel-computing, big-data]
aliases: [modello MapReduce, elaborazione distribuita dei dati]
references:
  - title: "MapReduce"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/MapReduce
    license: CC-BY-SA-4.0
    note: Checked the types of map and reduce, partitioning, sorting, combiners, atomic renaming, communication cost, history and limits.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Reading one terabyte from a single disc at 100 megabytes per second takes $10^{12}/10^8 = 10\,000$ seconds, almost three hours. A hundred discs in a hundred machines, each holding a hundredth of the data, can do it in 100 seconds. The arithmetic is simple, the program is not. Someone must divide the work, bring together results computed in different places, and cope with the machine that breaks down halfway.

**MapReduce** is a way of writing such programs in which the difficult part is written once, by the authors of the system. The user supplies two ordinary functions that know nothing of machines or networks. It became widely known through a paper by Jeffrey Dean and Sanjay Ghemawat of Google in 2004, and through Hadoop, an open-source implementation.

Think of counting votes by hand. Each polling station sorts its own ballots into piles by candidate. Then all the piles for one candidate are carried to one table, where someone adds them up. The stations work independently, and so do the tables. The carrying in the middle is the only step in which everybody depends on everybody.

## Two functions

Data are pairs of a key and a value. The user writes

$$
\begin{aligned}
\text{map}&: (k_1, v_1) \to \text{list of } (k_2, v_2)\\
\text{reduce}&: (k_2, \text{list of } v_2) \to \text{list of results}
\end{aligned}
$$

The system calls map once for each input pair. It then collects all intermediate pairs with the same key $k_2$, wherever they were produced, and calls reduce once for each distinct key, with the list of its values.

To count words, map receives a document and emits the pair (word, 1) for each word in it. Reduce receives a word and a list of numbers and returns their sum.

Two properties make the parallelism possible. Each call of map depends only on its own pair, so the calls may run anywhere and in any order. Each call of reduce depends only on the values for one key, so different keys can be handled by different machines.

## From input to output

The system cuts the input into $M$ pieces, each processed by one **map task**, and divides the keys among $R$ **reduce tasks**. A coordinator, often called the master, assigns tasks to idle machines (workers).

1. **Map.** A worker reads its piece, applies map to every pair, and puts each output pair in one of $R$ partitions, chosen by a function of the key such as $\text{hash}(k_2) \bmod R$. It writes the partitions, each sorted by key, to its own disc.
2. **Shuffle.** Reduce task $r$ fetches partition $r$ from all $M$ map outputs over the network.
3. **Sort.** It merges the $M$ sorted lists into one, as in the last stage of [merge sort](../../algorithms-and-data-structures/searching-and-sorting/merge-sort.md). Equal keys are now adjacent.
4. **Reduce.** It goes through the sorted list once, calls reduce for each group of equal keys and writes the results to a file.

The partition function ensures correctness: since the same key gives the same $r$ on every machine, all the values for a key meet in one place. Sorting is what groups them without needing all keys in main memory at once.

## A worked example

Take three documents, "rain falls on rain", "snow falls on hills" and "rain on snow", with $M = 3$ and $R = 2$. As a toy hash function that can be computed by eye, use the number of letters of the word. Words with an even number of letters (rain, snow, on) go to reduce task 0, the others (falls, hills) to task 1.

![Word count on the three documents. Solid boxes and arrows belong to partition 0, dashed ones to partition 1. Each reduce task receives one partition from every map task and sees each of its words with all its ones.](../../../figures/computer-networks/distributed-systems/mapreduce-word-count.svg)

The map tasks emit $4 + 4 + 3 = 11$ pairs, one per word. Eight go to task 0 and three to task 1. The sums are rain 3, on 3, snow 2, falls 2 and hills 1, and $3 + 3 + 2 + 2 + 1 = 11$ as it should be.

This sequential program does the same with the same division of labour:

```python
from itertools import groupby

def map_words(name, text):
    for word in text.split():
        yield word, 1

def reduce_sum(word, counts):
    return sum(counts)

def mapreduce(inputs, mapper, reducer, R, hash_key):
    partitions = [[] for _ in range(R)]
    for key, value in inputs:                      # map tasks
        for k, v in mapper(key, value):
            partitions[hash_key(k) % R].append((k, v))
    for r, pairs in enumerate(partitions):         # reduce tasks
        pairs.sort(key=lambda kv: kv[0])
        result = {k: reducer(k, [v for _, v in group])
                  for k, group in groupby(pairs, key=lambda kv: kv[0])}
        print("reduce task", r, result)

docs = [(1, "rain falls on rain"), (2, "snow falls on hills"), (3, "rain on snow")]
mapreduce(docs, map_words, reduce_sum, R=2, hash_key=len)
```

```output
reduce task 0 {'on': 3, 'rain': 3, 'snow': 2}
reduce task 1 {'falls': 2, 'hills': 1}
```

## Moving less data

Inside a data centre the shuffle is often the expensive step. Two ideas reduce the traffic.

The first is to bring the program to the data. The input lies on the discs of the same machines that compute, so the coordinator tries to give a map task to a machine that holds its piece, or to one nearby.

The second is the **combiner**, a function applied to the output of each map task before it is sent. In word count it is the same addition as in reduce: the first document can send (rain, 2) in place of (rain, 1) twice. In the example this saves one pair of 11, but in long texts, where common words occur thousands of times, it saves most of the traffic.

A combiner must not change the result, whatever the way in which the pairs are grouped. Addition and maximum are safe. The mean is not: for values 1 and 2 on one machine and 6 on another, the mean is 3, but the mean of the means 1.5 and 6 is 3.75. The remedy is to send pairs (sum, count), here (3, 2) and (6, 1), and divide only at the end.

## When a machine fails

If one machine fails on average once in three years, ten thousand of them produce about nine failures a day. A long job must expect them.

The coordinator contacts every worker at intervals. If one stays silent too long, it is considered dead and its unfinished tasks are given to others. This is possible because a task has no effect other than its output, and its input still exists. Map tasks that the dead machine had *completed* must also be repeated if their output is still needed, since it lay on that machine's disc. Finished reduce tasks need not be, if their output was written to a file system that keeps copies on several machines.

A silent worker may only be slow, and then two workers execute the same task. No harm is done if each writes to a temporary file and renames it at the end in a single atomic step, so that readers see one complete output. This argument needs map and reduce to be **deterministic**. If they use random numbers or the time of day, a repeated task may produce something different from the first attempt.

The same mechanism helps against machines that are merely slow. Near the end of a job, the coordinator can start second copies of the tasks still running and accept whichever finishes first.

## How fast can it be

Suppose the map output is $1\unit{TB}$, spread evenly over 100 machines that each receive at most $10\unit{Gbit/s} = 1.25\unit{GB/s}$. Every reduce worker must receive about $10\unit{GB}$, which takes 8 seconds. Now let a single key account for 20% of the data. All of it must go to one worker: $200\unit{GB}$, or 160 seconds, while the other 99 wait. This is **skew**, and more machines do not cure it, because the values for one key cannot be divided without changing the algorithm. A combiner often can cure it, when the operation allows one.

There is also a barrier: no reduce call can start before the last map task has finished, since that task might still emit a pair with the same key.

## Common mistakes

Reduce is called once per distinct key, not once per machine. One reduce task usually handles many keys.

The order of the values within a list is normally not defined. A reduce function whose result depends on it is wrong, even if it passes a test on one machine.

MapReduce suits a single pass over a large set. An algorithm that repeats many rounds must be written as a chain of jobs, each reading its input from storage and writing its output there. Later systems keep intermediate data in memory or allow more general graphs of operations, and have replaced it for many uses. They kept its central lesson: if the pieces of a computation have no side effects, any piece can be run again.

For small data, all this machinery costs more than it saves. If the input fits on one computer, a sequential program is often faster. The general limit on what extra machines can bring is the subject of the page on [Amdahl's law](../../computer-architecture/memory-and-parallelism/amdahl-law.md).
