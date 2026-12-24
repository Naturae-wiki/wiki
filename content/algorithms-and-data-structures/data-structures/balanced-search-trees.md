---
id: algorithms-and-data-structures/data-structures/balanced-search-trees
title: Balanced search trees
summary: AVL and red-black trees, which use rotations to keep the height logarithmic after every update.
prerequisites: [algorithms-and-data-structures/data-structures/binary-search-trees]
tags: [data-structures, algorithms, trees]
aliases: [alberi di ricerca bilanciati, alberi AVL, alberi rosso-neri]
references:
  - title: "Red–black tree"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Red%E2%80%93black_tree
    license: CC-BY-SA-4.0
    note: Checked the colour rules, the insertion cases, the number of rotations per update, the height ratio with AVL trees and the link to 2-3-4 trees.
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/scheduling.tex
    license: CC-BY-SA-3.0
    note: Checked the use of a red-black tree as the run queue of the Linux CFS scheduler.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A [binary search tree](binary-search-trees.md) does everything in time proportional to its height, and its height depends on the order of the insertions. Sorted input turns it into a chain. Keeping the tree perfectly balanced would cure this, but a single insertion could then force most nodes to move. Balanced search trees settle for less. They allow a limited, precisely stated amount of imbalance, enough to make repairs cheap and little enough to keep the height proportional to $\log n$. This page treats the two best-known versions: AVL trees, which limit the difference in height between siblings, and red-black trees, which limit it indirectly by colouring the nodes.

## Rotations

Both versions repair the tree with the same local operation. Let $x$ be a node with a left child $y$, and let $A$, $B$, $C$ be the subtrees shown below. A **right rotation** at $x$ makes $y$ the root of this part of the tree and $x$ its right child. The subtree $B$ changes parent, from $y$ to $x$. A **left rotation** is the reverse.

```text
      x      right rotation at x        y
     / \    -------------------->      / \
    y   C                             A   x
   / \      <--------------------        / \
  A   B      left rotation at y         B   C
```

The keys satisfy $A < y < B < x < C$ in both drawings, where $A < y$ means that all keys of $A$ are less than $y$. So the in-order sequence, and with it the search-tree property, is unchanged. Keys outside this part of the tree are not affected, because the set of keys below their link is the same as before. Only a constant number of links change, so a rotation takes constant time. Its effect on depth is what we want: $A$ rises by one level and $C$ sinks by one, while $B$ stays where it was.

## AVL trees and their height

As before, height is counted in edges, and an empty tree has height $-1$. The **balance** of a node is the height of its left subtree minus the height of its right subtree. An **AVL tree** is a binary search tree in which every node has balance $-1$, $0$ or $+1$.

To bound the height, ask for the smallest number $N(h)$ of nodes in an AVL tree of height $h$. One subtree of the root must have height $h-1$, the other at least $h-2$, so

$$
N(0) = 1, \qquad N(1) = 2, \qquad N(h) = 1 + N(h-1) + N(h-2) \quad (h \ge 2) .
$$

The values are $1, 2, 4, 7, 12, 20, \dots$, each one less than a Fibonacci number: $N(h) = F_{h+3} - 1$ with $F_1 = F_2 = 1$. This holds for $h = 0$ and $h = 1$, and if it holds for the two previous values then $1 + (F_{h+2} - 1) + (F_{h+1} - 1) = F_{h+3} - 1$. Fibonacci numbers grow exponentially: with $\varphi = (1+\sqrt5)/2$, which satisfies $\varphi^2 = \varphi + 1$, the same kind of induction gives $F_k \ge \varphi^{k-2}$. Hence a tree with $n$ nodes and height $h$ has $n + 1 \ge \varphi^{h+1}$, that is

$$
h \le \log_\varphi (n+1) - 1 \approx 1.44 \log_2(n+1) - 1 .
$$

For $n = 1000$ this gives $h \le 13$, against a minimum of 9 for any binary tree and a maximum of 999 for an unbalanced one. The bound is attained here, since $N(13) = 986 \le 1000$.

## Insertion in an AVL tree

Insert the key as in a plain search tree, then walk back up the path and update the heights. Heights change by at most one, so the first node $z$ found out of balance has balance $+2$ or $-2$. Take $+2$; the other case is the mirror image. Let $y$ be the left child of $z$, whose subtree has just grown.

- **Outer case:** the left subtree of $y$ is the taller one. Rotate right at $z$.
- **Inner case:** the right subtree of $y$ is the taller one. Rotate left at $y$, which turns the inner case into the outer one, then rotate right at $z$.

**One repair is enough after an insertion.** Let the right subtree $C$ of $z$ have height $c$. Before the insertion $y$ had height $c+1$, so $z$ had height $c+2$. In the outer case, the left subtree $A$ of $y$ now has height $c+1$ and the right subtree $B$ has height $c$, because $y$ itself is in balance and has just grown. After the rotation $z$ has the subtrees $B$ and $C$, both of height $c$, so its height is $c+1$, equal to that of $A$. The new root $y$ therefore has balance 0 and height $c+2$. In the inner case the final root is the right child $w$ of $y$. Its two subtrees have height at most $c$ and are shared out between $y$ and $z$, whose other subtrees have height exactly $c$. Both end with height $c+1$, and $w$ has height $c+2$. Either way this part of the tree is as high as before the insertion, so no ancestor notices any change.

**Example.** Insert 50, 30, 70, 20, 40 and then 35. The first five keys need no repair. The key 35 goes below 40. Walking up, 40 has balance $+1$, 30 has balance $-1$, and 50 has balance $+2$: its left side has height 2 and its right side height 0. The child 30 is taller on the right, so this is the inner case. Rotating left at 30 and right at 50 makes 40 the root, and the height returns to 2.

![Inserting 35 after 50, 30, 70, 20, 40. In the AVL tree of the top row, with the balance beside each node, (a) node 50 reaches +2; (b) and (c) two rotations bring 40 to the root. In the red-black tree of the bottom row, (d) the red node 35 has a red parent; (e) recolouring 20, 30 and 40 repairs it with no rotation.](../../../figures/algorithms-and-data-structures/data-structures/avl-and-red-black-insertion.svg)

```python
class Node:
    def __init__(self, key):
        self.key, self.left, self.right, self.h = key, None, None, 0

def h(t):
    return t.h if t else -1

def update(t):
    t.h = 1 + max(h(t.left), h(t.right))
    return t

def rotate_right(x):
    y = x.left
    x.left, y.right = y.right, x
    update(x)
    return update(y)

def rotate_left(y):
    x = y.right
    y.right, x.left = x.left, y
    update(y)
    return update(x)
```

```python
def rebalance(t):
    if h(t.left) > h(t.right) + 1:
        if h(t.left.left) < h(t.left.right):      # inner case
            t.left = rotate_left(t.left)
        return rotate_right(t)
    if h(t.right) > h(t.left) + 1:
        if h(t.right.right) < h(t.right.left):
            t.right = rotate_right(t.right)
        return rotate_left(t)
    return update(t)

def insert(t, x):
    if t is None:
        return Node(x)
    if x < t.key:
        t.left = insert(t.left, x)
    elif x > t.key:
        t.right = insert(t.right, x)
    return rebalance(t)

t = None
for x in [50, 30, 70, 20, 40, 35]:
    t = insert(t, x)
print(t.key, t.left.key, t.right.key, t.h)
t = None
for x in range(1, 1001):
    t = insert(t, x)
print(t.h)
```

```output
40 30 50 2
9
```

Inserting 1 to 1000 in increasing order, which gives a plain search tree height 999, here gives 9, the least possible.

Deletion starts as in a plain search tree and applies the same `rebalance` on the way up. Now the two subtrees of $y$ may be equally high, a case that an insertion does not produce; a single rotation at $z$ repairs it, and the code does this. After a deletion a rotation may leave its part of the tree one level lower than before, so an ancestor can go out of balance in turn. Up to one repair per level may be needed, which is still $O(\log n)$.

## Red-black trees

A **red-black tree** is a binary search tree whose nodes are coloured so that

1. the root is black;
2. a red node has no red child;
3. every path from the root down to an empty link passes through the same number $b$ of black nodes.

Rule 3 says that the tree is perfectly balanced if only black nodes are counted. Rule 2 limits how much the red nodes can add.

**Height bound.** Consider a subtree in which every path from its root to an empty link has $b$ black nodes. It contains at least $2^b - 1$ keys. This is true for an empty subtree, with $b = 0$. Otherwise the paths in each of its two subtrees have at least $b - 1$ black nodes, so by induction there are at least $2(2^{b-1} - 1) + 1 = 2^b - 1$ keys. Now take a longest path of the whole tree, with $h + 1$ nodes. It starts with a black node and never has two reds in a row, so at least half of its nodes are black and $b \ge (h+1)/2$. Combining the two facts,

$$
n \ge 2^{(h+1)/2} - 1 \quad\Longrightarrow\quad h \le 2\log_2(n+1) - 1 .
$$

For $n = 1000$ this gives $h \le 18$.

**Insertion.** A new node is coloured red, which keeps rule 3. If its parent is black, nothing more is needed. If the parent is red, rule 2 is broken; the grandparent exists and is black. If the parent's sibling is also red, colour both of them black and the grandparent red. The number of black nodes on each path stays the same, and the conflict, if there still is one, has moved two levels up. If the sibling is black or missing, one or two rotations, chosen as in the AVL cases, together with an exchange of colours, end the repair. If the root has become red, colour it black. In the example, 35 has the red parent 40, whose sibling 20 is red too. Recolouring is enough, and the tree stays at height 3, which the AVL rules do not allow with six keys, since $N(3) = 7$.

## Choosing between them

Both guarantee $O(\log n)$ time for search, insertion and deletion in the worst case. The AVL condition is stricter: its height bound has the factor 1.44 in place of 2, which favours programs that mostly search. A red-black tree needs at most two rotations for an insertion and three for a deletion, whereas an AVL deletion may need rotations at many levels. The colour also takes only one extra bit per node. In real workloads the difference is often small. Ordered maps in standard libraries are commonly red-black trees, and Linux used one in its CFS scheduler to keep the runnable threads sorted by the processor time they had received, suitably weighted.

## Common mistakes

**Believing that balanced means of minimum height.** An AVL tree with 7 nodes can have height 3, although 7 nodes fit in height 2.

**Looking only at the root.** The balance condition applies to every node. A root whose two subtrees are chains of equal length has balance 0 and is still a bad tree.

**Using one rotation in the inner case.** A right rotation at 50 in panel (a) would put 30 at the root with a left subtree of height 0 and a right one of height 2, which is just as unbalanced the other way.

**Forgetting to store the new root of a subtree.** A rotation changes which node is on top, so the parent's link must be updated. In the code this is why each function returns a node.

## Where this leads

Red-black trees correspond closely to 2-3-4 trees, in which a node holds up to three keys and all leaves have the same depth: merge each black node with its red children. B-trees extend that idea to hundreds of keys per node, to suit storage that is read in blocks.
