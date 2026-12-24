---
id: algorithms-and-data-structures/design-techniques/dynamic-programming
title: Dynamic programming
summary: Solving each overlapping subproblem once and storing the answer, illustrated by the knapsack problem.
prerequisites: [algorithms-and-data-structures/foundations/recursion, algorithms-and-data-structures/foundations/analysis-of-algorithms]
tags: [algorithms, optimisation, recursion]
aliases: [programmazione dinamica, problema dello zaino]
references:
  - title: "Introduction to Dynamic Programming"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/intro-to-dp.md
    license: CC-BY-SA-4.0
    note: Checked memoisation, the bottom-up order and the running time as work per subproblem times number of subproblems.
  - title: "Knapsack Problem"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/dynamic_programming/knapsack.md
    license: CC-BY-SA-4.0
    note: Checked the recurrence, the O(nW) time and the direction of the loop when a single row is kept.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some recursive solutions are correct and hopelessly slow because they answer the same question over and over. Dynamic programming keeps the recursive idea and adds a notebook: the first time a subproblem is solved, its answer is written down, and afterwards it is only looked up. If the number of *different* subproblems is small, an exponential computation can shrink to a modest one. The creative part is to choose the subproblems. After that, the algorithm nearly writes itself.

## Overlapping subproblems

The Fibonacci numbers are defined by $F(0) = 0$, $F(1) = 1$ and $F(n) = F(n-1) + F(n-2)$. Coded directly as a [recursion](../foundations/recursion.md), computing $F(5)$ calls $F(3)$ twice, $F(2)$ three times and $F(1)$ five times, and the number of calls grows exponentially with $n$. Yet only the $n+1$ subproblems $F(0), \dots, F(n)$ exist. Storing each result reduces the work to about $n$ additions:

```python
calls = 0

def fib(n, memo):
    global calls
    calls += 1
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]

print(fib(30, {}), calls)
```

```output
832040 59
```

Without the memo the same function needs 2,692,537 calls. This way of working, recursion with stored answers, is called **memoisation** or the top-down approach. The alternative is **bottom-up**: solve the smallest subproblems first and fill a table in an order in which everything needed is already there. For Fibonacci that is a loop from 2 to $n$.

In contrast, a recursion whose subproblems are all distinct, such as sorting separate halves of an array, gains nothing from a memo.

## The knapsack problem

There are $n$ items. Item $i$ has a weight $w_i$, a positive integer, and a value $v_i \ge 0$. A bag holds a total weight of at most $W$, a non-negative integer. Each item is taken whole or not at all, and at most once. Which choice has the largest total value?

Trying every subset means $2^n$ cases. To find better subproblems, look at the last decision, whether to take item $n$. If it is left out, the rest is the same problem with $n - 1$ items and capacity $W$. If it is taken, the rest is the problem with $n-1$ items and capacity $W - w_n$. The subproblems that arise are always "the first $i$ items, with capacity $j$". Let $f(i,j)$ be the largest value attainable there. Then

$$
f(0,j) = 0, \qquad
f(i,j) = \begin{cases} f(i-1,j) & \text{if } w_i > j,\\ \max\{\,f(i-1,j),\; f(i-1,j-w_i) + v_i\,\} & \text{if } w_i \le j. \end{cases}
$$

**Why this is right.** By induction on $i$. Take a best choice for $(i,j)$. If it omits item $i$, it is a choice for $(i-1,j)$, so its value is at most $f(i-1,j)$. If it contains item $i$, the other items weigh at most $j - w_i$, so they are a valid choice for $(i-1, j-w_i)$ and are worth at most $f(i-1,j-w_i)$. So the best value is no larger than the right-hand side. It is no smaller either, because both options on the right can be carried out: the best choice for $(i-1,j)$ is valid as it is, and the best choice for $(i-1,j-w_i)$ can be extended by item $i$.

The argument uses a property called **optimal substructure**: the part of an optimal solution that lies in a subproblem can be taken to be optimal there. It holds because the subproblem depends on earlier decisions only through the remaining capacity.

## A table by hand

Take $W = 8$ and four items with (weight, value) equal to $(2,3)$, $(3,4)$, $(4,6)$ and $(5,7)$.

```python
def knapsack(items, W):
    f = [[0] * (W + 1)]
    for w, v in items:
        prev = f[-1]
        f.append([max(prev[j], prev[j - w] + v) if w <= j else prev[j]
                  for j in range(W + 1)])
    chosen, j = [], W
    for i in range(len(items), 0, -1):
        if f[i][j] != f[i - 1][j]:
            chosen.append(i)
            j -= items[i - 1][0]
    return f, chosen[::-1]

f, chosen = knapsack([(2, 3), (3, 4), (4, 6), (5, 7)], 8)
for row in f:
    print(*[f"{x:2}" for x in row])
print("items", chosen)
```

```output
 0  0  0  0  0  0  0  0  0
 0  0  3  3  3  3  3  3  3
 0  0  3  4  4  7  7  7  7
 0  0  3  4  6  7  9 10 10
 0  0  3  4  6  7  9 10 11
items [2, 4]
```

Rows are $i = 0, \dots, 4$ and columns are $j = 0, \dots, 8$. Two entries as a check: $f(3,7) = \max\{f(2,7),\, f(2,3)+6\} = \max\{7, 10\} = 10$, and $f(4,8) = \max\{f(3,8),\, f(3,3)+7\} = \max\{10, 11\} = 11$.

The table gives the value 11. To recover the items, walk back from the last cell. If $f(i,j)$ equals the entry above it, item $i$ can be left out. Otherwise it was taken, and the walk continues in column $j - w_i$. Here $11 \ne 10$, so item 4 is in and $j = 3$. Then $f(3,3) = f(2,3)$, so item 3 is out. Next $f(2,3) = 4 \ne 3$, so item 2 is in and $j = 0$. Items 2 and 4 weigh 8 and are worth 11.

![The full table for the example. The shaded cells and arrows trace the optimal choice backwards from the lower right corner: a slanted arrow means that the item of that row is taken, and its length to the left is the weight of the item.](../../../figures/algorithms-and-data-structures/design-techniques/knapsack-table.svg)

Choosing by value per unit of weight, as a greedy method would, picks items 1 and 3, with the ratio $1.5$, for a value of 9. The remaining capacity of 2 is then too small for the others.

## Time and memory

The cost of a dynamic program is the number of subproblems times the work for each, not counting the recursive calls. Here there are $(n+1)(W+1)$ cells with a constant amount of work, so the time is $O(nW)$, plus $O(n)$ for the walk back.

This is not polynomial in the size of the input. The number $W$ is written with about $\log_2 W$ bits, so ten more bits can multiply the table by about a thousand. Such a running time is called **pseudo-polynomial**. For $n = 100$ and $W = 1000$ the table has about $10^5$ cells, against $2^{100}$ subsets. For $W = 10^{15}$ it is useless.

If only the value is wanted, one row is enough. Update it in place, with $j$ running **downwards** from $W$ to $w_i$, by $f[j] \leftarrow \max(f[j], f[j-w_i]+v_i)$. The entry at $j - w_i$ then still belongs to the previous row. Running upwards would read an entry that may already contain item $i$ and so allow several copies of it. That is a mistake here, and the correct algorithm for the variant with unlimited copies.

## Finding the subproblems

A dynamic program is specified by four things: what a subproblem is, in words; the recurrence with its base cases; an order in which every dependence points to something already computed; and where the final answer is. Most failures lie in the first. Suppose we define $g(i)$ as the best value using the first $i$ items within the full capacity $W$. Then $g(i)$ cannot be computed from $g(i-1)$, because whether item $i$ fits depends on what was used before. The cure is to add the missing information, here the remaining capacity, to the description of the subproblem.

The dependences must have no cycle. One can picture the subproblems as vertices of a directed graph with an arrow to each subproblem they need; the time is then proportional to the number of vertices and arrows, provided each arrow costs constant work.

Memoisation or table? The two have the same worst-case order of growth. Top-down visits only the subproblems that are needed, but it pays for calls and lookups and can exceed the recursion limit. Bottom-up has less overhead, and makes it possible to discard rows.

## Common mistakes

**Optimal substructure is assumed, not checked.** Shortest paths with non-negative lengths have it: a part of a shortest path is itself shortest. Longest simple paths, which repeat no vertex, do not have it in general, because the best routes for two parts may share vertices. A recurrence written without the argument above may be plainly false.

**The table is one cell short.** Capacities run from 0 to $W$, which is $W+1$ columns, and there is a row for "no items".

**Weights are not integers.** The capacity is an index, so the method needs integer weights, or weights that become integers after a change of unit, which enlarges $W$.

**Expecting it to be cheap.** Storing answers helps only if few distinct subproblems occur. If all subsets of the items had to be told apart, there would still be $2^n$ of them.

The page on [edit distance](edit-distance-and-sequence-alignment.md) uses the same steps with prefixes of two strings as subproblems. Later, the Floyd-Warshall algorithm applies them to shortest paths.
