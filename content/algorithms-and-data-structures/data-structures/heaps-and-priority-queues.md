---
id: algorithms-and-data-structures/data-structures/heaps-and-priority-queues
title: Heaps and priority queues
summary: An array read as a tree whose parents are never larger than their children, giving the smallest element fast.
prerequisites: [algorithms-and-data-structures/data-structures/arrays-and-linked-lists, discrete-mathematics/graph-theory/trees]
tags: [data-structures, algorithms, trees]
aliases: [heap binario, code di priorità, coda con priorità]
references:
  - title: "Binary heap"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Binary_heap
    license: CC-BY-SA-4.0
    note: Checked the shape and heap properties, the index formulas, the costs of the operations and the two ways to build a heap.
  - title: "Dijkstra on sparse graphs"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/dijkstra_sparse.md
    license: CC-BY-SA-4.0
    note: Checked the technique of leaving outdated entries in the queue and skipping them when they come out.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A hospital waiting room does not serve people in order of arrival but in order of urgency, and new patients keep coming while others are being seen. A program in this position needs a collection that answers one question quickly, "which element comes first?", and that accepts additions and removals all the time. Keeping everything sorted would work, but it is more than the question asks for. A heap keeps just enough order: every element is ranked against the ones directly above and below it in a tree, and nothing is promised about the rest. The tree needs no links, because it is laid out in an array.

## The priority queue and simple ways to build it

A **priority queue** is a collection of elements with comparable priorities, called keys here, and these operations: insert an element, read an element with the smallest key, and remove it. This describes behaviour, not storage. (A version that serves the largest key first is obtained by reversing every comparison.)

An unsorted array inserts at the end in constant time but needs $\Theta(n)$ to find the minimum. An array sorted in decreasing order has the minimum at the end, ready to be removed in constant time, but an insertion may shift $\Theta(n)$ elements. The binary heap brings both costs down to $O(\log n)$.

## A tree stored in an array

A **binary min-heap** is a binary tree with two properties.

- **Shape.** All levels are full except possibly the last, which is filled from the left without gaps.
- **Heap order.** The key of every node is less than or equal to the keys of its children.

Because of the shape, writing the nodes level by level, left to right, into an array loses no information. With indices from 0,

$$
\text{children of } i:\; 2i+1 \text{ and } 2i+2, \qquad \text{parent of } i:\; \left\lfloor \frac{i-1}{2} \right\rfloor \; (i \ge 1),
$$

where a child exists if its index is less than $n$. To see why, note that in level order the nodes before $i$, numbered $0$ to $i-1$, have their children placed before those of $i$, two each. Together with the root, which is nobody's child, that makes $2i + 1$ nodes, so the left child of $i$ has index $2i+1$. Solving for $i$ gives the parent formula.

Heap order implies that **the smallest key is at the root**: going from any node up to the root, keys never increase, so the root's key is at most as large as every other. The [height](../../discrete-mathematics/graph-theory/trees.md) $h$ of the tree is $\lfloor \log_2 n \rfloor$ for $n \ge 1$, because levels $0$ to $h-1$ are full and the last has at least one node, which gives $2^h \le n \le 2^{h+1} - 1$.

The array 2, 5, 4, 9, 7, 8 is a heap: 2 is at most 5 and 4, 5 is at most 9 and 7, and 4 is at most 8. It is not sorted, and it does not need to be.

## Insertion and removal

**Insertion** must first respect the shape, so the new key goes into the next free cell at the end of the array. Heap order can now fail in one place only, between the new key and its parent. If the new key is smaller, swap the two and repeat one level up. This is called **sifting up**. A swap creates no new violation: the parent $p$ that moves down was already less than or equal to everything below it, and the new key $x < p$ is smaller than $p$'s other child as well.

Inserting 3 into the example puts it at index 6, whose parent is index 2 with key 4. Since $3 < 4$, they swap. At index 2 the parent is the root, with key 2, and $2 \le 3$, so the process stops after one swap.

**Removing the minimum** leaves a hole at the root, while the shape requires that the last cell disappear. So move the last key to the root and shrink the array by one. The moved key is probably too large for its new place. Compare it with the smaller of its children; if it is larger than that child, swap them and repeat one level down. This is **sifting down**. The smaller child must be chosen, because it becomes the parent of the other one.

Removing 2 from the array 2, 5, 3, 9, 7, 8, 4 moves 4 to the root. Its children are 5 and 3; 3 is smaller than 4, so they swap. At index 2 the only child of 4 is 8, at index 5, and $4 \le 8$ ends the process with 3, 5, 4, 9, 7, 8.

![A min-heap drawn as a tree and as an array, with array indices in small print. In (b) the key 3 entered at index 6 and moved up along the thick edge to index 2. In (c) the root 2 was removed, the last key, 4, was put in its place, and it moved down along the thick edge to index 2.](../../../figures/algorithms-and-data-structures/data-structures/binary-heap-operations.svg)

Both operations follow one path between the root and a leaf, so they make at most $\lfloor \log_2 n \rfloor$ swaps, where $n$ is the number of keys present while sifting. Sifting up uses one comparison per level and sifting down two. Appending to the array adds an amortised constant cost if the array has to grow. Reading the minimum takes constant time.

```python
def sift_up(a, i):
    while i > 0 and a[i] < a[(i - 1) // 2]:
        p = (i - 1) // 2
        a[i], a[p] = a[p], a[i]
        i = p

def sift_down(a, i):
    while True:
        c = 2 * i + 1                               # left child
        if c + 1 < len(a) and a[c + 1] < a[c]:
            c += 1                                  # the right one is smaller
        if c >= len(a) or a[i] <= a[c]:
            return
        a[i], a[c] = a[c], a[i]
        i = c

def insert(a, x):
    a.append(x)
    sift_up(a, len(a) - 1)

def remove_min(a):                                  # a must not be empty
    a[0], a[-1] = a[-1], a[0]
    smallest = a.pop()
    sift_down(a, 0)
    return smallest

a = [2, 5, 4, 9, 7, 8]
insert(a, 3)
print(a)
print(remove_min(a), a)
```

```output
[2, 5, 3, 9, 7, 8, 4]
2 [3, 5, 4, 9, 7, 8]
```

## Building a heap in linear time

Given $n$ keys in any order, inserting them one at a time takes $O(n \log n)$. If all the keys are present from the start, there is a faster way. Regard the array as a tree with the right shape but the wrong order, and sift down every node that has children, from the last such node back to the root:

```python
def build(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        sift_down(a, i)

b = [9, 4, 8, 2, 7, 5, 3]
build(b)
print(b)
```

```output
[2, 4, 3, 9, 7, 5, 8]
```

It is correct because when node $i$ is processed, the subtrees of its children are already heaps, and sifting down repairs the only faulty node.

The cost is smaller than "$n/2$ calls of $O(\log n)$ each" suggests, since most nodes are near the bottom and have little room to sink. Node $i$ sinks at most as many levels as the height of its subtree. That height is at least $j$ exactly when the node has a descendant $j$ levels below. The leftmost one, reached by going left $j$ times, has index $2^j(i+1) - 1$, so the condition is $2^j (i+1) \le n$. Hence the number of nodes of height at least $j$ is $\lfloor n/2^j \rfloor$. A node of height $k$ is counted once for each $j = 1, \dots, k$, so

$$
\text{total number of swaps} \;\le\; \text{sum of the heights} \;=\; \sum_{j \ge 1} \left\lfloor \frac{n}{2^j} \right\rfloor \;<\; n .
$$

With two comparisons per level the whole construction uses fewer than $2n$ comparisons, so it is $\Theta(n)$. For the seven keys above the sum is $3 + 1 = 4$. The run makes exactly 4 swaps: 8 with 3, then 4 with 2, then 9 with 2 and 9 with 4. That is the largest number possible for this size.

## Changing a priority

Some algorithms need to lower the key of an element already in the heap. If its index is known, write the new key and sift up, in $O(\log n)$. The catch is finding the index, since a heap gives no help in searching for a key. Two solutions are common. One is to keep a second table from element to index, updated at every swap. The other is to insert a second entry with the new key and leave the old one where it is; when an outdated entry later comes out, it is recognised and skipped. The second is simpler and makes the heap larger.

| Operation | Unsorted array | Array in decreasing order | Binary heap |
|---|---|---|---|
| insert | $\Theta(1)$ | $\Theta(n)$ | $\Theta(\log n)$ |
| read the minimum | $\Theta(n)$ | $\Theta(1)$ | $\Theta(1)$ |
| remove the minimum | $\Theta(n)$ | $\Theta(1)$ | $\Theta(\log n)$ |
| build from $n$ keys | $\Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n)$ |

The costs are worst cases with free space at the end of the array; the sorted array is assumed to be built with an efficient comparison sort.

## Common mistakes

**Treating the array as sorted.** In the heap of panel (a), 5 comes before 4. The second smallest key is a child of the root, but it may be either child, and the largest is somewhere among the leaves if the keys are distinct.

**Confusing a heap with a search tree.** Heap order relates parents to children and says nothing about left against right. Searching for an arbitrary key takes $\Theta(n)$ in the worst case.

**Mixing index conventions.** With the root at index 1, the children of $i$ are $2i$ and $2i+1$ and the parent is $\lfloor i/2 \rfloor$. Using these formulas with a root at 0 makes the root its own child.

**Expecting equal keys to come out in order of arrival.** A heap gives no such guarantee. If it matters, store pairs of key and arrival number and compare them in that order.

The word "heap" is also used for the region of memory from which programs allocate objects. The two have nothing to do with each other.

## Where this leads

Removing the minimum again and again yields the keys in sorted order, which is the idea of heapsort. Priority queues choose the next vertex in Dijkstra's and Prim's algorithms on graphs, the two rarest symbols in Huffman coding, and the next event in a simulation. A balanced search tree can also serve as a priority queue with the same logarithmic bounds, and it keeps all the keys in order, but it uses links and does more work per operation.
