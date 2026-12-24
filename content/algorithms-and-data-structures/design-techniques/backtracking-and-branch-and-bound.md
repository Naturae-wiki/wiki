---
id: algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound
title: Backtracking and branch and bound
summary: Searching a tree of partial solutions and cutting the branches that cannot succeed or cannot improve.
prerequisites: [algorithms-and-data-structures/graph-algorithms/depth-first-search]
tags: [algorithms, search, optimisation]
aliases: [backtracking, ritorno sui propri passi, ramificazione e limite]
references:
  - title: "Branch and bound"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Branch_and_bound
    license: CC-BY-SA-4.0
    note: Checked the generic algorithm, the pruning condition, the order of exploration and the behaviour without useful bounds.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Someone filling in a sudoku by trial writes a digit, follows its consequences, and on reaching a contradiction rubs out the last digits and tries something else. Nobody fills the whole grid at random and checks it at the end. The gain comes from noticing early that a partial attempt is doomed, because then all its completions are discarded together. Backtracking is this procedure made systematic. Branch and bound applies the same idea when the goal is the best solution, not just a valid one: a partial attempt is also discarded if even its most optimistic completion cannot beat what has already been found.

## The tree of partial solutions

Suppose a solution is a sequence of choices $x_1, x_2, \dots, x_n$, each from a finite set. The partial solutions form a tree. The root is the empty sequence, and the children of $(x_1, \dots, x_k)$ are its extensions by one more choice. The leaves at depth $n$ are the complete candidates, and each appears exactly once.

**Backtracking** is a [depth-first search](../graph-algorithms/depth-first-search.md) of this tree in which a node is abandoned as soon as a test shows that it has no valid completion. The tree is never stored. The program generates children when it needs them and keeps only the current path, so the memory grows with the depth of the tree and not with its size.

The test must satisfy one condition: it may reject only nodes with no valid completion below them. Then no solution is lost, because every ancestor of a solution passes the test and the search reaches it. In the other direction the test may be weak. If it accepts a hopeless node, time is wasted but the answer stays right, provided that complete candidates are checked fully.

## Example: queens on a small board

Place $n$ queens on an $n \times n$ board so that no two share a row, a column or a diagonal. There must be one queen in each row, so a candidate is a list of columns, one per row. Two queens in rows $r$ and $s$ and columns $p$ and $q$ share a diagonal exactly when $|p - q| = |r - s|$.

```python
def queens(n):
    solutions, nodes = [], 0

    def extend(cols):
        nonlocal nodes
        nodes += 1
        r = len(cols)
        if r == n:
            solutions.append(cols[:])
            return
        for c in range(1, n + 1):
            if all(c != q and abs(c - q) != r - s for s, q in enumerate(cols)):
                cols.append(c)
                extend(cols)
                cols.pop()

    extend([])
    return solutions, nodes

print(queens(4))
for n in (3, 5, 6, 8):
    found, nodes = queens(n)
    print(n, len(found), nodes)
```

```output
([[2, 4, 1, 3], [3, 1, 4, 2]], 17)
3 0 6
5 10 54
6 4 153
8 92 2057
```

For $n = 4$ by hand: a queen in column 1 of the first row leaves columns 3 and 4 in the second. After 1, 3 every square of row 3 is attacked. After 1, 4 only column 2 is free in row 3, and then row 4 is blocked. So nothing begins with 1. The search goes back to the root and tries 2, which forces 4, then 1, then 3: a solution.

![Left: the nodes visited up to the first solution for four queens, each labelled with the column chosen in its row. Right: the board at the first dead end, where every square of the third row is attacked, and the solution found.](../../../figures/algorithms-and-data-structures/design-techniques/four-queens-tree.svg)

The full search for $n = 4$ visits 17 nodes. For $n = 8$ it visits 2057, whereas there are $8^8 = 16{,}777{,}216$ ways to choose a column in every row. The zero for $n = 3$ is a proof that the problem has no solution there, since the search was exhaustive.

The call `cols.pop()` undoes the choice after the recursive call returns. Forgetting it, or undoing only part of a change, is the classic bug of backtracking: later branches then start from a corrupted state. Note also `cols[:]`, which stores a copy. Without it, all recorded solutions would be the same list, empty at the end.

## Branch and bound

Now let every complete solution have a value to be **maximised**. The search keeps the best value found so far, the **incumbent** $B$. For each node $N$ it computes an **upper bound** $U(N)$, a number that no completion of $N$ can exceed. If $U(N) \le B$, the branch is cut.

This is safe for a simple reason. If a solution $x$ lies below a cut node $N$, its value is at most $U(N) \le B$, so the incumbent is already as good. When no node remains, every solution has been either examined or shown to be no better than the incumbent, which is therefore optimal. For a minimisation problem, use lower bounds and turn the inequalities round.

A bound usually comes from a **relaxation**: drop some of the constraints, so that the problem becomes easy and its optimum can only grow. A tighter relaxation cuts more, but it usually costs more at each node.

## Example: a knapsack with fractional bounds

A bag has capacity 10. Four items have (weight, value) equal to $(2,12)$, $(5,25)$, $(4,18)$ and $(3,12)$, and each is taken whole or left. Maximise the total value. The items are already in order of decreasing value per unit of weight: 6, 5, 4.5 and 4.

For the bound, allow the remaining items to be cut into pieces. Then the best filling takes them in this order until one does not fit, and takes a fraction of that one, since any other use of the space could be exchanged for material of a higher or equal ratio. At the root this gives $12 + 25 + \tfrac34 \cdot 18 = 50.5$: the first two items weigh 7, and 3 of the 4 units of the third fill the bag. No real choice can be worth more than 50.5.

At level $k$ the search decides on item $k$, trying "take" first. A partial choice is itself a valid choice, so its value can update the incumbent at every node.

![The branch and bound tree of the example. Each box shows the value of the items taken so far and the bound on all completions, with the order of the visits in brackets. Dashed boxes are cut because their bound does not exceed the best value 49.](../../../figures/algorithms-and-data-structures/design-techniques/knapsack-branch-and-bound.svg)

Taking items 1 and 2 gives 37. Item 3 no longer fits, and item 4 does, which gives 49 with a full bag. Leaving item 4 gives 37 again. The cuts follow. Without item 2 the bound is $12 + 18 + 12 = 42$, and without item 1 it is $25 + 18 + \tfrac13 \cdot 12 = 47$. Both are at most 49, so neither branch is opened. The optimum is 49, with items 1, 2 and 4. The search visits 8 nodes; testing only the capacity, as plain backtracking would, takes 27.

As the values here are integers, a bound can be rounded down before the comparison. A node with bound 49.8 could be cut at once.

## The order of the search

The order does not affect correctness, but it affects the time. Depth-first order uses little memory and reaches complete solutions soon, so it obtains an incumbent early. **Best-first** order opens the node with the highest bound next, taking it from a priority queue. It never opens a node whose bound is below the optimum, but the queue can grow very large. A good first incumbent from a fast heuristic helps in either case.

In backtracking the order of the *variables* matters as well. Deciding first the variable with the fewest remaining options tends to produce contradictions near the root, where a cut removes most. In sudoku this means filling the most constrained cell first.

## Limits and common mistakes

Neither method changes the worst case in general. If the test or the bound cuts nothing, the search visits the whole tree, with about $2^n$ leaves for $n$ yes-or-no decisions. How well they work depends on the instance, and predicting it is hard. They are used because for many problems, including knapsack, no algorithm is known that is polynomial in the length of the input, and because the instances met in practice are often much milder than the worst.

An **invalid bound** is the most dangerous error. If $U(N)$ can fall below the value of some completion, the optimum may be cut without any sign that something went wrong. In the example, filling the bag with whole items in order of ratio gives a value that can be reached, which is a *lower* bound on the optimum, and it must not be used in place of $U$. A good test on small inputs is to compare with exhaustive search.

**Visiting the same configuration many times** is a second problem. If the order in which items are chosen does not matter, fix an order, as done here, or each set will appear once per permutation. If different paths lead to the same subproblem, storing its answer may be better: that is [dynamic programming](dynamic-programming.md), which for the knapsack has a cost that depends on the size of the capacity, while branch and bound does not need integer weights.

Solvers for integer [linear programs](linear-programming.md) use branch and bound, with the linear program without the integrality condition as the relaxation. Solvers for the satisfiability of logical formulas grew out of backtracking.
