---
id: algorithms-and-data-structures/data-structures/skip-lists
title: Skip lists
summary: Linked lists with random express lanes, which search in logarithmic expected time without rebalancing.
prerequisites: [algorithms-and-data-structures/data-structures/arrays-and-linked-lists, algorithms-and-data-structures/design-techniques/randomised-algorithms]
tags: [data-structures, randomised-algorithms, algorithms]
aliases: [liste a salti, skip list]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Learning-Augmented Search Data Structures
    author: Chunkai Fu, Brandon G. Nguyen, Jung Hoon Seo, Ryan Zesch, Samson Zhou
    url: https://arxiv.org/abs/2402.10457
    license: CC-BY-4.0
    note: 'Introduction: levels as sorted linked lists, random promotion with fixed probability p, the search procedure and its expected O((1/p) log n) steps.'
---

A sorted linked list is easy to update, since inserting a node changes two pointers, but slow to search, because the only way to reach the middle is to walk there. A railway solves the same problem with express trains: ride the express until the next stop would be too far, then change to the local. A skip list adds such express lanes to a sorted [linked list](arrays-and-linked-lists.md). The new idea is how it decides which nodes the express stops at. It tosses coins, and the result is fast on average for every fixed set of keys, with no rebalancing.

## Structure

Every key sits in one node, and every node has a **height** $h \ge 1$. Level 1 is an ordinary sorted linked list of all the nodes. Level $k$ is a sorted linked list of the nodes with height at least $k$. A node of height $h$ therefore holds $h$ forward pointers, one for each level it takes part in. A header node, placed before all keys, holds the start of every level.

If every second node had height at least 2, every fourth height at least 3 and so on, a search would halve the remaining range at each level, as in [binary search](../searching-and-sorting/binary-search.md). Keeping that pattern exact is expensive: one insertion at the front shifts the position of every later node. A skip list keeps the pattern only on average. When a node is inserted, its height is drawn at random: start from 1, and while a fair coin shows heads, add 1. So

$$
P(\text{height} \ge k) = \left(\tfrac12\right)^{k-1}, \qquad k = 1, 2, 3, \dots
$$

The height is fixed when the node is created and does not depend on the key or on the other nodes. More generally a coin with probability $p$ of heads can be used, with $0 < p < 1$; this page takes $p = \tfrac12$.

## Search, insertion and deletion

To search for a key $x$, start at the header on the highest level. While the next node on the current level has a key smaller than $x$, move to it. When the next key is not smaller, or the list ends, go down one level. After level 1, the next node is the first one with key at least $x$, so $x$ is present exactly when that node holds it.

The search is correct because of one invariant: the current node is always the header or a node with key smaller than $x$. Moving right preserves it by the test, and moving down stays on the same node. At the end, the node reached on level 1 is followed by a key that is at least $x$, and the list is sorted, so $x$ cannot be anywhere else.

Insertion performs the same search and remembers, for each level, the node where it went down. These are the nodes whose pointers cross the new position. After drawing a height $h$, the new node is spliced into levels $1$ to $h$, just as in a linked list. Deletion removes the node from each level in which it appears, using the same remembered nodes. No other node changes height.

```python
import random

class SkipList:
    MAX = 32
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.head = [None, [None] * self.MAX]     # node = [key, forward pointers]

    def _path(self, key):
        """Last node before key on every level, and the number of moves right."""
        node, before, right = self.head, [None] * self.MAX, 0
        for level in reversed(range(self.MAX)):
            while node[1][level] and node[1][level][0] < key:
                node = node[1][level]
                right += 1
            before[level] = node
        return before, right

    def __contains__(self, key):
        node = self._path(key)[0][0][1][0]
        return node is not None and node[0] == key

    def insert(self, key):
        height = 1
        while height < self.MAX and self.rng.random() < 0.5:
            height += 1
        before = self._path(key)[0]
        node = [key, [before[k][1][k] for k in range(height)]]
        for k in range(height):
            before[k][1][k] = node
```

The code numbers levels from 0, caps the height at 32 and starts each search from the top of that fixed range, which keeps it short. It also assumes that keys are not inserted twice.

## Worked example

Insert the keys 3, 7, 12, 19, 21, 26, 31, 40 and suppose the coins give the heights 1, 2, 1, 4, 1, 2, 3, 1. The levels, from the top, are

```text
level 4:  19
level 3:  19 31
level 2:  7 19 26 31
level 1:  3 7 12 19 21 26 31 40
```

Search for 26. On level 4 the first key is 19, smaller than 26: move there. Nothing follows, so go down. On level 3 the next key is 31, not smaller: go down. On level 2 the next key is 26, which is not smaller than 26, so go down again. On level 1 the next key is 21: move. The next is 26: stop, found. The search made two moves right and three moves down, and compared 26 with five keys: 19, 31, 26, 21, 26. A plain list would compare it with six.

Now insert 23 with height 2. The search for 23 goes down at 19 on levels 4, 3 and 2, and stops at 21 on level 1. The new node is linked between 21 and 26 on level 1, and between 19 and 26 on level 2.

![Search for 26 in the skip list of the worked example. Each column is a node and each row a level. The thick path starts at the top of the header H, moves right while the next key is smaller than 26 and drops one level otherwise, ending just before 26.](../../../figures/algorithms-and-data-structures/data-structures/skip-lists.svg)

## Why a search takes logarithmic expected time

Read the search path backwards, from the final node on level 1 to the top of the header. At each point the path either goes up, if the current node also exists on the level above, or goes left, if it does not. Going forward, the search arrives at a node on its highest level, so backwards it must climb whenever it can.

Whether the current node reaches one level more is a coin toss that has not been looked at before, so each backward step goes up with probability $\tfrac12$. The expected number of steps needed to climb one level is that of tosses until the first head, which is 2: on average one move left and one move up. Meeting the header early only helps, since from there every step goes up.

Let $L = 1 + \log_2 n$, for $n$ a power of two. Climbing from level 1 to level $L$ takes at most $2\log_2 n$ expected steps. Above that point few nodes are left. The expected number of nodes of height at least $L$ is $n \cdot 2^{-(L-1)} = 1$, so the moves left there are at most 1 on average. The number of further levels has expected value at most $\sum_{j \ge 1} n\,2^{-(L-1+j)} = \sum_{j\ge1} 2^{-j} = 1$, because a level is non-empty with probability at most the expected number of its nodes. Altogether

$$
E[\text{steps}] \le 2\log_2 n + 2 .
$$

For $n = 1024$ the bound is 22 steps. The following experiment counts moves right, which should average at most $\log_2 n + 1 = 11$.

```python
n = 1024
s = SkipList(seed=1)
for k in range(n):
    s.insert(k)
mean = sum(s._path(k)[1] for k in range(n)) / n
print(500 in s, 2000 in s, round(mean, 1))
```

```output
True False 9.0
```

The measured mean of 9.0 is below the bound. The keys were inserted in increasing order, the case that turns a plain [binary search tree](binary-search-trees.md) into a chain. Here the order is irrelevant, since heights ignore it.

## Memory

The expected number of pointers per node is $\sum_{k\ge1} 2^{-(k-1)} = 2$, so the levels cost $2n$ pointers on average, plus the header. With a general $p$ the figure is $1/(1-p)$: for $p = \tfrac14$ it is $\tfrac43$, while the expected steps per level rise to 4, on half as many levels. The bound on the climb is then about the same, with a third less memory.

## Common mistakes and limits

The expectation is taken over the coins, not over the keys. It holds for each set of keys chosen without knowledge of the coins. An adversary who can see the heights could delete every tall node and leave a slow list, so the random generator should not be exposed. The worst case of a single search is linear, when unlucky heights leave no useful express lanes, but this is very improbable for large $n$.

Drawing the height again at each search or update of a neighbour is a mistake: the height belongs to the node. So is restarting from the header after moving down, which throws away the progress made above.

A skip list offers the same operations as a [balanced search tree](balanced-search-trees.md): search, insertion, deletion and listing the keys of a range in order, which a [hash table](hash-tables.md) does not support efficiently. The tree guarantees its logarithmic bound in the worst case; the skip list only in expectation, in exchange for updates that touch a few neighbouring pointers and need no rotations. That locality is one reason the idea is used in structures shared by several threads.
