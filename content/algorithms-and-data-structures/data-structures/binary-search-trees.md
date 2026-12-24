---
id: algorithms-and-data-structures/data-structures/binary-search-trees
title: Binary search trees
summary: Trees that keep keys in order, with search, insertion and deletion costing time proportional to the height.
prerequisites: [algorithms-and-data-structures/data-structures/arrays-and-linked-lists, algorithms-and-data-structures/foundations/recursion, discrete-mathematics/graph-theory/trees]
tags: [data-structures, algorithms, trees]
aliases: [alberi binari di ricerca, BST]
references:
  - title: "Binary search tree"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Binary_search_tree
    license: CC-BY-SA-4.0
    note: Checked the ordering property, the deletion cases with the in-order successor, traversal and the average and worst-case costs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sorted array is quick to search, because one comparison with the middle element rules out half of what is left, but inserting into it means shifting elements. A linked list is quick to change once the place is known, but slow to search. A binary search tree combines the two ideas. It is made of linked nodes, and each node plays the part of a middle element: smaller keys are reached through its left link, larger ones through its right link. A search walks down from the root and discards one side at every step. How much is discarded depends on the shape of the tree, and the shape depends on the order in which the keys arrived.

## The ordering property

A binary search tree is a [binary tree](../../discrete-mathematics/graph-theory/trees.md) whose nodes store keys that can be compared, such that for every node with key $k$

- every key in its left subtree is less than $k$, and
- every key in its right subtree is greater than $k$.

We assume that all keys are distinct. The property concerns whole subtrees, not just the two children. A node holding 30 with right child 60 looks correct by itself, but if that node is the left child of 50, the tree is not a search tree, because 60 lies to the left of 50.

**In-order traversal gives the keys in increasing order.** The in-order traversal of a tree visits its left subtree, then the root, then its right subtree, each subtree by the same rule. The claim follows by induction on the number of nodes. An empty tree gives an empty list. Otherwise the two subtrees have fewer nodes, so by hypothesis each of them is listed in increasing order. All keys of the first list are less than the root and all keys of the last are greater, so the whole list is increasing. The traversal visits each of the $n$ nodes once and takes $\Theta(n)$ time.

## Search and insertion

To search for $x$, start at the root. If the tree is empty, $x$ is absent. If the root holds $x$, stop. If $x$ is less than the root's key, continue in the left subtree, otherwise in the right one. The discarded side cannot contain $x$: when $x < k$, all the keys on the right exceed $k$ and therefore exceed $x$, and the other case is symmetric.

To insert $x$, search for it. If it is not present, the search ends at an empty place, and a new node is attached there. This is correct because the path to that place has already compared $x$ with every ancestor of the new node, and it is on the proper side of each.

Insert 50, 30, 70, 20, 40, 60, 80, 35, 45 in this order. The first key becomes the root, 30 goes to its left and 70 to its right. The key 35 is compared with 50 (left), 30 (right) and 40 (left), and becomes the left child of 40. Panel (a) of the figure shows the result, of height 3. A search for 65 passes through 50, 70 and 60 and ends at the empty right side of 60: three comparisons for an unsuccessful search among nine keys.

## Deletion

Deleting a node must not disturb the order of the others. There are three cases.

1. **The node has no children.** Remove it.
2. **The node has one child.** Put that child, with everything below it, in the node's place. All those keys were already on the correct side of every ancestor.
3. **The node has two children.** Let $s$ be the smallest key in its right subtree, found by going right once and then left as long as possible. Copy $s$ into the node and delete $s$ from the right subtree.

Case 3 works for two reasons. First, $s$ is a legal replacement: it is greater than every key in the left subtree, since it came from the right one, and less than every other key in the right subtree, since it was the smallest. It is the **in-order successor** of the deleted key. Second, the node that held $s$ has no left child, otherwise a smaller key would exist, so removing it falls under case 1 or 2 and the procedure ends.

In the example, 30 has two children. Its right subtree holds 40, 35 and 45, whose smallest key is 35. So 35 takes the place of 30, and the old node of 35, a leaf, is removed.

![Deleting 30, which has two children. In (a) the smallest key of its right subtree, 35, is found by going right to 40 and then left. In (b) 35 has taken the place of 30 and its old node is gone; read from left to right, the keys of both trees are in increasing order.](../../../figures/algorithms-and-data-structures/data-structures/bst-deletion.svg)

The code follows the description. Each function returns the root of the updated subtree, and the caller stores it back in the link it came from.

```python
class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

def insert(t, x):
    if t is None:
        return Node(x)
    if x < t.key:
        t.left = insert(t.left, x)
    elif x > t.key:
        t.right = insert(t.right, x)
    return t

def delete(t, x):
    if t is None:
        return None                      # x was not in the tree
    if x < t.key:
        t.left = delete(t.left, x)
    elif x > t.key:
        t.right = delete(t.right, x)
    elif t.left is None or t.right is None:
        return t.left or t.right         # cases 1 and 2
    else:                                # case 3
        s = t.right
        while s.left:
            s = s.left
        t.key = s.key
        t.right = delete(t.right, s.key)
    return t
```

```python
def keys(t):
    return keys(t.left) + [t.key] + keys(t.right) if t else []

def height(t):
    return 1 + max(height(t.left), height(t.right)) if t else -1

t = None
for x in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
    t = insert(t, x)
print(keys(t), height(t))
t = delete(t, 30)
print(keys(t), t.left.key)

chain = None
for x in range(1, 10):
    chain = insert(chain, x)
print(height(chain))
```

```output
[20, 30, 35, 40, 45, 50, 60, 70, 80] 3
[20, 35, 40, 45, 50, 60, 70, 80] 35
8
```

## Cost: everything depends on the height

Search, insertion and deletion each follow one downward path (a deletion in case 3 walks part of it twice) and do a constant amount of work per node on it. With height $h$ (counted in edges) a path has at most $h+1$ nodes, so each operation takes $O(h+1)$ time. For $n$ keys the page on trees proves

$$
\lceil \log_2(n+1) \rceil - 1 \le h \le n - 1 .
$$

For $n = 9$ the limits are 3 and 8. The example reaches the lower one. The last line of the output shows the upper one: inserting $1, 2, \dots, 9$ in increasing order always goes right and produces a chain, which is a linked list with an unused link in every node. Already sorted data is common in practice, so this worst case is not exotic.

**Random insertion order.** Suppose the $n \ge 2$ keys are inserted in an order chosen uniformly among all $n!$, with no deletions. Number the keys $1, \dots, n$ by rank. The depth of key $i$ is its number of ancestors, so consider when $j \neq i$ is an ancestor of $i$. Look at the keys with ranks from $i$ to $j$ inclusive. As long as none of them has been inserted, they all follow the same path, since no key in the tree separates them. The first of them to be inserted becomes an ancestor of all the others. If that first key is $j$, then $j$ is an ancestor of $i$. If it is $i$, then $i$ is above $j$. If it is a key strictly between, it sends $i$ and $j$ to different sides. So $j$ is an ancestor of $i$ exactly when $j$ comes first among these $|i-j|+1$ keys, which has probability $1/(|i-j|+1)$. Adding over all $j$,

$$
\mathbb{E}[\text{depth of } i] = \sum_{j \ne i} \frac{1}{|i-j|+1} = H_i + H_{n-i+1} - 2 \le 2H_n - 2 < 2\ln n ,
$$

where $H_n = 1 + \frac12 + \dots + \frac1n$, and the last step uses $H_n < 1 + \ln n$ for $n \ge 2$. Since $2 \ln n \approx 1.39 \log_2 n$, a random tree has typical depths within a modest constant factor of the best possible. For $n = 1000$ the bound is $13.8$. This is a statement about random orders; it promises nothing for a particular input.

## What order makes possible

A hash table finds a key in expected constant time, which beats a tree for that one task. The tree does more. The smallest key is found by going left until there is no left child. The smallest key greater than a given $x$ is found by one descent, turning right also at $x$ itself if it is met, and remembering the last node at which the walk turned left. All keys between $a$ and $b$ can be listed with a traversal that skips subtrees lying wholly outside the interval, in $O(h + 1 + r)$ time for $r$ keys reported. In the tree of panel (a), the keys from 33 to 48 are found by visiting only 50, 30, 40, 35 and 45.

## Common mistakes

**Quoting $O(\log n)$ without a condition.** The bound for a plain search tree is $O(h+1)$, and $h$ can be $n-1$.

**Checking a tree by comparing each node with its children.** As the example with 60 showed, that test accepts wrong trees. A correct test checks that the in-order traversal is increasing, or passes down the interval in which each subtree's keys must lie.

**Forgetting what to do with equal keys.** Here a second insertion of the same key changes nothing. A program that needs duplicates can keep a counter in the node, or choose one side for equal keys and use that rule in every operation.

**Recursion on a deep chain.** The recursive functions use one stack frame per level, so on a chain of many thousands of nodes they can exhaust the call stack. Search and insertion are easily written as loops.

## Where this leads

Everything here would be logarithmic in the worst case if the height were kept near $\log_2 n$. Balanced search trees do this by local rearrangements after each update. B-trees apply the same ordering idea to nodes with many keys, for data stored on disk.
