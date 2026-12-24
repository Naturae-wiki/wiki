---
id: algorithms-and-data-structures/design-techniques/greedy-algorithms
title: Greedy algorithms
summary: Building a solution from locally best choices, and the exchange argument that shows when this is optimal.
prerequisites: [algorithms-and-data-structures/searching-and-sorting/elementary-sorting-algorithms]
tags: [algorithms, optimisation, scheduling]
aliases: [algoritmi golosi, algoritmi greedy]
references:
  - title: "Interval scheduling"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Interval_scheduling
    license: CC-BY-SA-4.0
    note: Checked the earliest finishing time rule, its running time, the rules that fail and the weighted version.
  - title: "Scheduling jobs on one machine"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/schedules/schedule_one_machine.md
    license: CC-BY-SA-4.0
    note: Checked the exchange of adjacent jobs and the ordering by weight over duration for linear penalties.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To pay 68 cents with coins of 50, 10, 5, 2 and 1, most people take the largest coin that fits, subtract, and repeat: 50, 10, 5, 2, 1. A **greedy algorithm** works in this way. It builds a solution piece by piece, at each step takes the piece that looks best by some fixed rule, and never reconsiders. Such algorithms are short and fast. The difficulty is not in writing them but in knowing whether they are right, since a choice that looks best now may spoil everything later. This page is mostly about how to tell.

## A greedy choice can be wrong

Change the coins to 1, 3 and 4, and pay 6. The rule takes 4, then 1, then 1: three coins. Two coins of 3 would do. Nothing in the code signals the error, since the algorithm runs normally and returns a valid payment, only not the smallest.

The lesson is that a greedy rule is a conjecture. One counterexample refutes it, and it is worth looking for one among very small inputs before trying a proof. Agreement on many examples, on the other hand, proves nothing.

## Interval scheduling

A room is requested for several time intervals. Request $i$ occupies the time from $s_i$ to $f_i$, with $s_i < f_i$, and two requests are compatible if one ends no later than the other starts. Accept as many mutually compatible requests as possible.

Several rules look sensible. *Earliest start first* fails if a request that starts first lasts all day. *Shortest first* fails too: with the requests from 0 to 5, 4 to 6 and 5 to 10, it accepts the middle one and blocks the other two. The rule that works is **earliest finish first**: scan the requests in order of finishing time and accept each one that is compatible with those already accepted. Intuitively, it leaves the room free as early as possible.

```python
def schedule(requests):
    accepted, free = [], float("-inf")
    for name, start, finish in sorted(requests, key=lambda r: r[2]):
        if start >= free:
            accepted.append(name)
            free = finish
    return accepted

requests = [("A", 1, 4), ("B", 3, 5), ("C", 0, 6), ("D", 5, 7),
            ("E", 3, 9), ("F", 6, 10), ("G", 8, 11)]
print(schedule(requests))
```

```output
['A', 'D', 'G']
```

It is enough to compare with the last accepted finishing time `free`, because the accepted requests are in order and all the earlier ones end before it. By hand: A ends first, at 4. B and C start before 4 and are rejected. D starts at 5 and is accepted, so the room is free again at 7. E and F start too early, and G is accepted. On the same data, earliest start first would take C and then F, and stop with two.

![The seven requests in order of finishing time. Solid boxes are accepted and dashed ones are rejected, with the reason on the right. The dotted lines mark the moments when the room becomes free again.](../../../figures/algorithms-and-data-structures/design-techniques/interval-greedy.svg)

The time is $O(n \log n)$ for sorting $n$ requests with a fast method, plus $O(n)$ for the scan. With one of the [elementary sorting algorithms](../searching-and-sorting/elementary-sorting-algorithms.md) it would be $O(n^2)$ in the worst case.

## The exchange argument

Why is earliest finish first optimal for *every* input? The standard proof takes an optimal solution and changes it, one piece at a time, into the greedy one without making it worse.

**Theorem.** Earliest finish first accepts the largest possible number of compatible requests.

*Proof.* Let the greedy solution be $g_1, \dots, g_k$ in order of time, and among all optimal solutions choose one, $o_1, \dots, o_m$, that agrees with it on as many initial requests as possible. Say they agree on exactly the first $r$, and suppose $r < k$.

Optimality gives $m \ge k$, so $o_{r+1}$ exists. It is compatible with $o_r = g_r$ and starts after it, so it was available when the greedy algorithm chose $g_{r+1}$. The algorithm took the available request that ends first, hence $g_{r+1}$ ends no later than $o_{r+1}$. Replace $o_{r+1}$ by $g_{r+1}$. The new request does not overlap the ones before it, since it was compatible with them in the greedy solution, nor those after it, since it ends no later than $o_{r+1}$ did. The result is still valid and has $m$ requests, so it is optimal, and it agrees with greedy on $r+1$ requests. This contradicts the choice.

So $r = k$: the optimal solution begins with the whole greedy solution. If $m > k$, the request $o_{k+1}$ would be compatible with everything greedy accepted, and greedy would not have stopped. Hence $m = k$. $\blacksquare$

Two ingredients carry the proof, and they are what to look for in a new problem. The **greedy choice property**: some optimal solution contains the first greedy choice. And **optimal substructure**: after that choice, what remains is a smaller problem of the same kind, and an optimal answer to it completes an optimal answer to the whole.

## Exchanging neighbours: weighted waiting

In other problems everything must be done and only the order is free. One machine processes jobs one after the other without pauses. Job $i$ takes time $t_i > 0$ and has importance $w_i \ge 0$. If it finishes at time $C_i$, minimise $\sum_i w_i C_i$.

Consider two neighbouring jobs, $i$ and then $j$, in some order, and swap them. No other job is affected, since the pair occupies the same stretch of time. Job $i$ now finishes $t_j$ later and $j$ finishes $t_i$ earlier, so the cost changes by

$$
w_i t_j - w_j t_i .
$$

This is negative exactly when $w_i / t_i < w_j / t_j$. The swap therefore pays whenever the job with the smaller ratio stands first. In an order that is not sorted by decreasing ratio, some neighbouring pair is out of order, and swapping it lowers the cost. So every optimal order is sorted by decreasing $w/t$. Orders sorted in this way differ only in the placement of equal ratios, whose swaps cost nothing, and so all of them are optimal. Swapping neighbours until none is out of order is bubble sort, used here as a method of proof.

For a small check take P with $t = 2$, $w = 1$, Q with $t = 1$, $w = 2$, and R with $t = 3$, $w = 3$. The ratios are $\tfrac12$, $2$ and $1$, so the order is Q, R, P. They finish at 1, 4 and 6, and the cost is $2 \cdot 1 + 3 \cdot 4 + 1 \cdot 6 = 20$. The reverse order P, R, Q finishes at 2, 5 and 6 and costs $2 + 15 + 12 = 29$. If all weights are equal, the rule becomes shortest job first.

## When the conditions change

A proof covers the problem it was written for and no more. Give each request in the first problem a profit and maximise the total profit, and earliest finish first fails: a request from 0 to 2 with profit 1 blocks one from 1 to 3 with profit 10. The exchange step breaks because replacing $o_{r+1}$ by $g_{r+1}$ keeps the number of requests but not their profit.

The knapsack problem shows the same boundary. Items have weights and values, the bag has a capacity, and the total value is to be maximised. If items can be divided, filling the bag in order of value per unit of weight is optimal, because any optimal filling can be changed into this one by trading small equal weights of a poorer item for a richer one. If items are indivisible, the trade is not possible and the rule can fail. With capacity 10, suppose one item has weight 6 and value 9 and two others have weight 5 and value 7 each. The rule takes the first, with ratio $1.5$ against $1.4$, and then nothing else fits, for a value of 9. The other two are worth 14.

Both of these problems yield to [dynamic programming](dynamic-programming.md), which compares the alternatives instead of committing to one. It costs more time and memory, and it is the usual next attempt when no greedy rule survives testing.

## Common mistakes

Checking a rule on a few examples and calling it proved is the first. The second is a proof that says "greedy takes the best at each step, so the total is best", which assumes what has to be shown and would also prove the coin rule for 1, 3 and 4. A third is to forget ties. If the proof relies on a particular way of breaking them, the code must do the same; in interval scheduling any order among equal finishing times works, because the proof uses only "no later than".

Greedy algorithms with full proofs appear in later pages: the algorithms of Kruskal and Prim for minimum spanning trees, Dijkstra's algorithm for shortest paths with non-negative weights, and Huffman coding. Where a greedy method is not optimal, it can still come with a guaranteed distance from the optimum, which is the starting point of approximation algorithms.
