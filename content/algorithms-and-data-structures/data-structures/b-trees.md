---
id: algorithms-and-data-structures/data-structures/b-trees
title: B-trees
summary: Balanced search trees with many keys per node, designed for storage read in blocks.
prerequisites: [algorithms-and-data-structures/data-structures/balanced-search-trees]
tags: [data-structures, algorithms, databases]
aliases: [alberi B, B-alberi, B+ tree]
references:
  - title: "B-tree"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/B-tree
    license: CC-BY-SA-4.0
    note: Checked the definition by order, insertion with splitting, deletion with borrowing and merging, the B+ variant, the inventors and the uses.
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked why large nodes suit disks, half-full nodes, median splitting, B+ trees and the use in the XFS file system.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A disk or a solid-state drive does not deliver single numbers. It delivers whole blocks, often of a few thousand bytes, and fetching a block takes far longer than examining its contents once they are in memory. A binary tree uses this badly. Each step down the tree may need a new block, of which it looks at one key. A B-tree makes the node as large as the block. One access then brings in many keys, which divide the search range into many parts, and the tree becomes very shallow. The balance is kept by a simple device: nodes may be partly empty, and the tree grows at the root instead of at the leaves.

## Definition

Fix an integer $m \ge 3$, the **order**, and let $t = \lceil m/2\rceil$. A **B-tree** of order $m$ is a rooted tree in which

1. every node holds its keys in increasing order, at most $m - 1$ of them;
2. every node except the root holds at least $t - 1$ keys, and the root of a non-empty tree at least 1;
3. an internal node with $k$ keys has exactly $k + 1$ children;
4. the keys $x_1 < \dots < x_k$ of an internal node separate its children: all keys below the first child are less than $x_1$, those below the second lie between $x_1$ and $x_2$, and so on;
5. all leaves have the same depth.

So an internal node has at most $m$ children, and at least $t$ if it is not the root. For $m = 5$ a node holds 2 to 4 keys and has 3 to 5 children, except that the root may have fewer. With each key goes the associated value, or a pointer to it. Some texts fix the minimum degree $t$ instead and allow $2t$ children.

**Search** works as in a [binary search tree](binary-search-trees.md). In each node find the position of the key among the keys of the node, by [binary search](../searching-and-sorting/binary-search.md) for instance. If the key is there, stop. Otherwise go down to the child between its two neighbours. If the node is a leaf, the key is absent.

## How high can it be?

Let $h$ be the height, counted in edges, so a search reads at most $h + 1$ nodes. A tree with few keys for its height has one key in the root and $t - 1$ keys in every other node. The root then has 2 children, and each further level has $t$ times as many nodes, so there are $2t^{i-1}$ nodes at depth $i \ge 1$. The number $n$ of keys satisfies

$$
n \;\ge\; 1 + (t-1)\sum_{i=1}^{h} 2t^{i-1} = 1 + 2(t^h - 1) = 2t^h - 1 ,
\qquad\text{so}\qquad
h \le \log_t \frac{n+1}{2} .
$$

At the other extreme every node is full, there are $m^i$ nodes at depth $i$, and $n = (m-1)(1 + m + \dots + m^h) = m^{h+1} - 1$.

**Example.** Suppose that a block has 4096 bytes, and that each key, each pointer to a child and each pointer to a record takes 8 bytes. A node with $m$ children and $m - 1$ keys needs $8m + 16(m-1) \le 4096$ bytes, which allows $m = 171$ and $t = 86$. A height of 5 would need at least $2\cdot 86^5 - 1 \approx 9.4\times 10^9$ keys. So with $n = 10^9$ keys the height is at most 4, and a search reads at most 5 blocks. It is not less than 4 either, since height 3 has room for only $171^4 - 1 \approx 8.6\times 10^8$ keys. A binary tree with $10^9$ keys has a height of at least 29. The upper levels of the B-tree are usually kept in memory: here the root and its children are at most 172 blocks, and with those in memory three accesses remain.

The number of *comparisons* is not reduced. With binary search inside the nodes it is about $\log_2 n$, as in a well-balanced binary tree. What the B-tree saves is block transfers.

## Insertion: split and pass the median up

A new key always goes into a leaf, the one where the search for it ends. If the leaf now has $m$ keys, one too many, it is **split**. The median key moves up to the parent, the keys on its left form one node and those on its right another. The parent gains one key and one child. If this makes the parent too full, it is split in the same way. If the root is split, its median becomes a new root with two children, and the tree is one level higher.

The rules survive. Of the $m$ keys one moves up and $m - 1$ remain, and the two halves get $\lceil m/2\rceil - 1$ and $\lfloor m/2\rfloor$ keys, in one order or the other, so each has at least $t - 1$. All leaves keep the same depth, because depth changes in one place only, at the root, and there it changes for all of them together. At most $h + 1$ nodes are split, and all of them lie on the search path.

**Example.** Insert 1, 2, 3, …, 17 into an empty tree with $m = 5$. The first four keys fill the root, which is also a leaf. Key 5 splits it: 3 becomes the root above 1 2 and 4 5. From here on every third insertion splits the last leaf, at the keys 8, 11 and 14, and sends 6, 9 and 12 up. After 16 keys the root is full with 3 6 9 12 (panel (a)). Key 17 makes the last leaf 13 14 15 16 17. Its median 15 goes up, the root has five keys and is split in turn, and 9 becomes the new root (panel (b)).

![A B-tree of order 5, in which a node holds at most 4 keys. (a) After inserting 1 to 16 the root and the last leaf, shaded, are full. (b) Inserting 17 splits both, and the tree gains a level at the top; deleting 17 merges the nodes again and leads back to (a). (c) Deleting 10 from (a): the leaf borrows through the parent, 12 comes down and 13 goes up.](../../../figures/algorithms-and-data-structures/data-structures/b-tree-split-and-borrow.svg)

Tree (b) has height 2 and 17 keys, exactly the minimum $2\cdot 3^2 - 1$ for that height. The maximum is $5^3 - 1 = 124$.

```python
from bisect import bisect_left

M = 5

class Node:
    def __init__(self, keys, kids=()):
        self.keys, self.kids = list(keys), list(kids)

def add(node, x):
    """Insert x below node; return (median, new right node) if node was split."""
    i = bisect_left(node.keys, x)
    if node.kids:
        up = add(node.kids[i], x)
        if up:
            node.keys.insert(i, up[0])
            node.kids.insert(i + 1, up[1])
    else:
        node.keys.insert(i, x)
    if len(node.keys) == M:
        c = M // 2
        right = Node(node.keys[c + 1:], node.kids[c + 1:])
        median = node.keys[c]
        node.keys, node.kids = node.keys[:c], node.kids[:c + 1]
        return median, right

def insert(root, x):
    up = add(root, x)
    return Node([up[0]], [root, up[1]]) if up else root

root = Node([])
for x in range(1, 18):
    root = insert(root, x)
print(root.keys, [kid.keys for kid in root.kids])
print([leaf.keys for kid in root.kids for leaf in kid.kids])
```

```output
[9] [[3, 6], [12, 15]]
[[1, 2], [4, 5], [7, 8], [10, 11], [13, 14], [16, 17]]
```

The program assumes that the keys are distinct.

## Deletion: borrow or merge

If the key to be deleted is in an internal node, replace it with the next larger key, which is the first key of a leaf, and delete that one from its leaf. So every deletion ends in a leaf. If the leaf still has $t - 1$ keys, all is well. If it has one key fewer:

- **Borrow.** If a sibling next to it has more than $t - 1$ keys, move the separating key from the parent down into the leaf, and the nearest key of the sibling up in its place. The parent keeps its number of keys, so the repair is over.
- **Merge.** Otherwise the leaf has $t - 2$ keys and the sibling $t - 1$. Join them with the separating key into one node, which has $2t - 2 \le m - 1$ keys. The parent loses a key and a child, and may in turn have too few.

Repairs at internal nodes are the same, except that a child moves along with a borrowed key. If the root loses its last key, its only child becomes the root and the tree is one level lower.

Two cases from the figure. Deleting 10 from tree (a) leaves 11 alone. The left sibling 7 8 has nothing to spare, but the right one has four keys: 12 comes down, 13 goes up, and the result is (c). Deleting 17 from tree (b) leaves 16 alone, and its sibling 13 14 is at the minimum. Merging gives 13 14 15 16. The parent now has the single key 12, and its sibling 3 6 is at the minimum too. Merging these with the separator 9 gives 3 6 9 12, which becomes the root. We are back at (a).

Insertion and deletion each touch a constant number of nodes per level, so both cost $O(\log_t n)$ block transfers.

## B+ trees

Databases and file systems mostly use a variant, the **B+ tree**. All records, or the pointers to them, are in the leaves, and the internal nodes hold only copies of keys to guide the search. Without the record pointers more children fit into a node, so the tree may be lower. The leaves are often linked in a list, and an interval of keys is then read by finding its first leaf and following the links. The price is that every search goes down to a leaf.

B-trees were introduced by Rudolf Bayer and Edward McCreight around 1970. They, or variants of them, serve as indexes in most relational databases and as directories and maps of free space in file systems such as NTFS, XFS and Btrfs. Compared with a [hash table](hash-tables.md), they keep the keys in order, so they can also answer "which is the next key after $x$?".

## Common mistakes

**Splitting a node that is full but not overfull.** With the rule used here a node with $m - 1$ keys is legal. Some implementations do split full nodes on the way down, so as never to come back up. This is safe with minimum degree $t$ and up to $2t$ children, that is with even $m$. With $m = 5$ it would split four keys into parts of 1 and 2, and 1 is too few.

**Choosing a huge order for a tree in memory.** Inserting into a node shifts up to $m - 1$ keys. The order should match the unit of transfer: a disk block, or a few cache lines for data in main memory.

## Where this leads

A B-tree of order 4 is a 2-3-4 tree, the structure behind [red-black trees](balanced-search-trees.md). Database indexes are its main use, and the height computed here is the number of block reads that such an index needs, less one.
