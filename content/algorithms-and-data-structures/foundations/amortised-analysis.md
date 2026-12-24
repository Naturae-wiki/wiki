---
id: algorithms-and-data-structures/foundations/amortised-analysis
title: Amortised analysis
summary: Averaging the cost of an operation over a sequence, by aggregate, accounting and potential arguments.
prerequisites: [algorithms-and-data-structures/data-structures/dynamic-arrays]
tags: [algorithms, analysis, data-structures]
aliases: [analisi ammortizzata, costo ammortizzato, amortized analysis]
references:
  - title: "Amortized analysis"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Amortized_analysis
    license: CC-BY-SA-4.0
    note: Checked the three methods, the difference from average-case analysis and the queue made of two lists.
  - title: "Minimum stack / Minimum queue"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/data_structures/stack_queue_modification.md
    license: CC-BY-SA-4.0
    note: Checked the queue simulated by two stacks and why each element is moved only once.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A railway ticket that costs 300 at once and nothing for the rest of the month is a bad deal for one journey and a good one for fifty. Some data structures charge in this way: most operations are cheap, and now and then one is expensive, but it leaves the structure in a state in which the next expensive one is far off. Multiplying the number of operations by the worst single cost then gives a bound that is true but often far too high. Amortised analysis bounds the cost of a whole sequence instead, and shares it out among the operations. The page on [dynamic arrays](../data-structures/dynamic-arrays.md) did this once by direct summation. Here are three general ways to do it.

## What an amortised bound says

Let operations $1, \dots, m$ be performed one after another on a structure in a given initial state, with actual costs $c_1, \dots, c_m$. Numbers $\hat c_1, \dots, \hat c_m$ are valid **amortised costs** if, for every possible sequence and every length $m$,

$$
\sum_{i=1}^{m} c_i \le \sum_{i=1}^{m} \hat c_i .
$$

An amortised cost of $O(1)$ thus means that any $m$ operations together cost $O(m)$. It is a worst-case statement about sequences. It contains no probability, in contrast to the average case, where the mean is taken over random inputs, and it promises nothing about a single operation.

## Aggregate method: the binary counter

Store a number in binary as an array of bits, with bit 0 the least significant, all zero at the start. To increment, go up from bit 0, turning ones into zeros, until a zero is found, and turn that into a one. The cost is the number of bits changed.

```python
def increment(bits):
    i = 0
    while i < len(bits) and bits[i] == 1:
        bits[i] = 0
        i += 1
    if i < len(bits):
        bits[i] = 1
        i += 1
    return i            # number of bits changed

bits = [0] * 8
costs = [increment(bits) for _ in range(16)]
print(costs, sum(costs))
```

```output
[1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1, 5] 31
```

With $k$ bits, one increment costs up to $k$, so $m$ increments cost at most $mk$. The **aggregate method** computes the total in a better way. Bit 0 changes every time, bit 1 every second time, and bit $i$ at every $2^i$-th increment, so $\lfloor m/2^i\rfloor$ times. Hence

$$
\sum_{i=0}^{k-1}\left\lfloor\frac{m}{2^i}\right\rfloor < m\left(1 + \frac12 + \frac14 + \cdots\right) = 2m .
$$

The amortised cost is less than 2 per increment, however long the counter is. For $m = 16$ the sum is $16 + 8 + 4 + 2 + 1 = 31$, as printed.

![A binary counter going from 0 to 16. The shaded bits are those changed by the last increment, and the bars show the number of changes and the number of ones afterwards. The expensive increments, at 8 and 16, are those that find many ones and leave a single one.](../../../figures/algorithms-and-data-structures/foundations/binary-counter-potential.svg)

## Accounting method: paying in advance

The **accounting method** charges each operation a chosen price. If the price exceeds the actual cost, the difference is stored as credit; if it is lower, credit pays the rest. The prices are valid amortised costs as long as the credit never becomes negative, because the total paid then covers the total cost.

For the counter, charge 2 per increment. Exactly one zero becomes a one (unless the counter overflows). One unit pays for that change, and the other is left on the new one. When this one is later turned into a zero, its own unit pays. So every one in the array always carries a unit of credit, all changes from one to zero are prepaid, and the credit equals the number of ones, which is never negative.

This explains more than the sum did. The cost of clearing a bit has been moved to the operation that set it.

## Potential method

The **potential method** turns the credit into a function of the state. Let $D_0$ be the initial state and $D_i$ the state after operation $i$. Choose a function $\Phi$ that assigns a number to each state, and define

$$
\hat c_i = c_i + \Phi(D_i) - \Phi(D_{i-1}) .
$$

When these are added, the potentials cancel in pairs and only the ends remain:

$$
\sum_{i=1}^m \hat c_i = \sum_{i=1}^m c_i + \Phi(D_m) - \Phi(D_0) .
$$

If $\Phi(D_m) \ge \Phi(D_0)$ for every $m$, the $\hat c_i$ are valid amortised costs. It is usual to arrange $\Phi(D_0) = 0$ and $\Phi \ge 0$. A good potential rises slowly during cheap operations and falls sharply during an expensive one.

For the counter let $\Phi$ be the number of ones. An increment that changes $t$ ones into zeros and one zero into a one costs $t + 1$ and changes the potential by $1 - t$. So $\hat c = 2$ each time, as long as the counter does not overflow. Nothing is lost here, and the method even gives the exact total: $2m$ minus the final number of ones. For $m = 16$ this is $32 - 1 = 31$.

Now the dynamic array that doubles when full, starting empty with capacity 1. The cost of an append is the number of elements written. With size $s$ and capacity $c$, take $\Phi = 2s - c$. An append with room costs 1 and raises $\Phi$ by 2, so $\hat c = 3$. An append when $s = c$ costs $s + 1$. Before it, $\Phi = 2s - s = s$; after it, the size is $s + 1$ and the capacity $2s$, so $\Phi = 2$. Again $\hat c = s + 1 + 2 - s = 3$. At the start $\Phi = -1$, and after each append $\Phi \ge 1$, so the total is at most $3m - 2$. For 17 appends the size is 17 and the capacity 32, so $\Phi = 2$ and the exact total is $3\cdot 17 - 1 - 2 = 48$, the number found by direct counting on the page about dynamic arrays.

## Worked example: a queue from two stacks

A queue must release elements in the order of arrival, while a stack releases the newest first. Two stacks make a queue. New elements are pushed on `inbox`. Elements leave from the top of `outbox`; if it is empty, all of `inbox` is first moved over, one element at a time, which reverses the order. We count each push and each pop as 1.

An `enqueue` costs 1. A `dequeue` costs 1 if `outbox` is not empty, and $2k + 1$ if $k \ge 1$ elements must be moved first. Take $\Phi$ to be twice the size of `inbox`. An `enqueue` has amortised cost $1 + 2 = 3$. A `dequeue` without a move has 1. One with a move has $2k + 1 - 2k = 1$. So $p$ enqueues and $q$ dequeues, starting from an empty queue and never dequeuing from an empty one, cost at most $3p + q$ in total.

Follow the sequence: enqueue A, B, C, dequeue, enqueue D, dequeue, dequeue, dequeue.

| operation | actual cost | `inbox` after | $\Phi$ | amortised |
|---|---|---|---|---|
| enqueue A | 1 | A | 2 | 3 |
| enqueue B | 1 | A B | 4 | 3 |
| enqueue C | 1 | A B C | 6 | 3 |
| dequeue A | 7 | empty | 0 | 1 |
| enqueue D | 1 | D | 2 | 3 |
| dequeue B | 1 | D | 2 | 1 |
| dequeue C | 1 | D | 2 | 1 |
| dequeue D | 3 | empty | 0 | 1 |

Both cost columns add up to 16, because the potential is 0 at the start and at the end. The accounting view is the same in other words: each element pays 3 when it arrives, 1 for its push and 2 for its single move.

## Common mistakes

**Reading the bound as a promise per operation.** One `dequeue` among a million may take time proportional to the size of the queue. For a program with a deadline on every step, the worst-case cost is what counts.

**Choosing a potential that falls below its starting value.** Then the amortised costs can add up to less than the actual ones, and the bound is false. A structure that does not start empty has $\Phi(D_0) > 0$, and this amount must be added: a counter that starts at 01111 pays 5 for its first increment.

**Adding an operation without redoing the analysis.** Give the counter a decrement. At $1000$ a decrement leads to $0111$ with 4 changes, and an increment leads back with 4 more. Alternating them costs $\Theta(k)$ every time, so no constant amortised bound exists for the pair.

**Reusing an old state.** The argument follows one line of history, in which credit is spent once. If a program can return to a saved state just before an expensive operation and repeat it, for example by undoing, the same credit is spent several times and the bound fails.

## Where this leads

Hash tables that grow when they fill up inherit the analysis of the dynamic array. Union-find has an amortised cost per operation that is almost constant, though not quite, and is the classic case where the choice of potential is difficult. In graph algorithms the aggregate method appears in a quiet form: the scan of all neighbours of all vertices is bounded by the total number of edges, not by the number of vertices times the largest degree.
