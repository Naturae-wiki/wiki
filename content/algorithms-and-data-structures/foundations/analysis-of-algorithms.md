---
id: algorithms-and-data-structures/foundations/analysis-of-algorithms
title: Analysis of algorithms
summary: Counting steps and memory as functions of input size, in the worst, average and best case.
prerequisites: [algorithms-and-data-structures/foundations/asymptotic-notation]
tags: [algorithms, complexity, running-time]
aliases: [analisi degli algoritmi, complessità computazionale di un algoritmo]
references:
  - title: "Analysis of algorithms"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Analysis_of_algorithms
    license: CC-BY-SA-4.0
    note: Checked the uniform and logarithmic cost models, step counting, the three cases and the empirical order of growth.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A stopwatch tells you how long one program took, on one input, on one machine. It does not tell you what happens when the input is a hundred times larger, or whether a slow run was the fault of the method or of the computer. The analysis of algorithms replaces the stopwatch by a count. We decide what a step is, count the steps as a function of the size of the input, and look at how that function grows. The result is a prediction that holds on any ordinary machine, up to a constant factor.

## What counts as a step

The usual model is an idealised computer, the **random access machine**. It executes one instruction at a time, and each of these takes one unit of time: an arithmetic operation, a comparison, an assignment, a jump, and reading or writing one memory cell at a known address. This is also called the uniform cost model.

The model is fair as long as the numbers fit in a machine word. If they grow with the input, as in cryptography, adding two $b$-bit numbers cannot count as one step, and one charges a cost that depends on the number of bits.

The **size** $n$ of an input is whatever makes the count meaningful: the number of elements of a list, the numbers of vertices and edges of a graph, the number of digits of an integer. The **running time** $T(n)$ is the number of steps on inputs of size $n$. Real operations do not all take the same time, but each takes at most some constant multiple of the cheapest one. That is why $T(n)$ is reported in [asymptotic notation](asymptotic-notation.md), where constant factors disappear.

It follows that we need not count every step. It is enough to count one kind of operation, provided that the total work is at most a constant times that count. For loops, this is typically an operation in the innermost body.

## Counting a nested loop

Does a list contain the same value twice? The direct method compares every pair:

```python
def has_duplicate(a):
    comparisons = 0
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            comparisons += 1
            if a[i] == a[j]:
                return True, comparisons
    return False, comparisons

print(has_duplicate([4, 8, 1, 9, 5]))
print(has_duplicate([4, 8, 1, 8, 5]))
print(has_duplicate([4, 4, 1, 9, 5]))
```

```output
(False, 10)
(True, 6)
(True, 1)
```

If all values differ, the inner loop runs to its end every time. For $i = 0$ it makes $n-1$ comparisons, for $i = 1$ it makes $n-2$, and so on down to 0. The total is

$$
C(n) = (n-1) + (n-2) + \dots + 1 + 0 = \frac{n(n-1)}{2} .
$$

To see the last equality, write the sum twice, once in reverse order: the $n$ columns each add up to $n - 1$, so twice the sum is $n(n-1)$. For $n = 5$ this gives 10, as printed. The other steps, such as advancing $i$ and $j$, add at most a constant amount per comparison and per round of the outer loop, so $T(n) = \Theta(n^2)$ on such inputs.

In the second list the duplicate is the pair of 8s at positions 1 and 3. The search makes 4 comparisons with $i = 0$ and 2 more with $i = 1$, hence 6.

## Worst, best and average case

The three lists have the same size and very different costs. So "the running time for size $n$" needs a rule for choosing among the inputs.

The **worst case** is the largest number of steps over all inputs of size $n$. It is a guarantee, and it is the usual meaning when nothing else is said. For the duplicate test it is $\Theta(n^2)$.

The **best case** is the smallest number. Here it is $\Theta(1)$, when the first two elements are equal. It is seldom useful alone, since many bad algorithms are fast on some lucky input.

The **average case** is the mean over the inputs of size $n$, each weighted by its probability. It therefore depends on an assumption about how inputs arise, and a statement about the average is incomplete without it.

Consider **linear search**, which looks for a value $x$ in a list of $n$ elements by examining them from left to right. If $x$ is at position $i$, counting from 1, the search makes $i$ comparisons. Assume that $x$ is present once and is equally likely to be at each position. The mean is

$$
\frac{1 + 2 + \dots + n}{n} = \frac{n(n+1)/2}{n} = \frac{n+1}{2} .
$$

If $x$ is present only with probability $p$, an unsuccessful search costs $n$ comparisons, and the mean becomes $p\,\frac{n+1}{2} + (1-p)\,n$. With $n = 8$ this is $4.5$ for $p = 1$ and $6.25$ for $p = \tfrac12$. The check $p = 0$ gives $n$, as it must. For every fixed $p$ the average is $\Theta(n)$, the same order as the worst case, though up to twice as small.

![Comparisons made by linear search in a list of 8 elements, computed for each position of the value sought and for a value that is absent. The best case is 1, the worst case is 8 and the average over the eight positions is 4.5, shown by the dashed line.](../../../figures/algorithms-and-data-structures/foundations/linear-search-cases.svg)

## Counting memory

**Space** is measured in the same way: the number of memory cells in use at the moment when most are in use. One usually reports the auxiliary space, beyond the input itself. The duplicate test needs only a few variables, so it uses $\Theta(1)$ auxiliary space.

Time and space can often be exchanged. Suppose the values are integers from 0 to $m - 1$. Prepare a table of $m$ marks, all off, and go through the list once. If the mark of the current value is already on, there is a duplicate; otherwise turn it on. The worst case is now $\Theta(n + m)$ time, with $\Theta(m)$ auxiliary space. For a million values below a million this means a few million table accesses, including those that prepare the table, instead of the $5\times10^{11}$ comparisons of the pairwise method when there is no duplicate. If $m$ is astronomically large the table is useless, which shows why the bound must mention $m$.

## Reading the cost from the code

A few patterns cover most simple programs. Steps in sequence add, so the largest term wins. A loop costs the sum of the costs of its rounds, which is the number of rounds times the cost of one round only if all rounds cost the same. A loop whose counter doubles, $1, 2, 4, \dots$, until it exceeds $n$ makes $\lfloor\log_2 n\rfloor + 1$ rounds, because $2^k \le n$ holds exactly for $k = 0, \dots, \lfloor\log_2 n\rfloor$. A call to a function costs whatever that function costs, even if it occupies one line.

A count can be checked against experiment. If $T(n) \approx c\,n^a$, doubling $n$ multiplies $T$ by $2^a$. For the duplicate test without duplicates, $C(100) = 4950$, $C(200) = 19900$ and $C(400) = 79800$, with ratios $4.02$ and $4.01$. They approach $4 = 2^2$, which points to $a = 2$. The same experiment with measured times is useful, but it suggests an exponent and does not prove one.

## Common mistakes

**Trusting the look of the code.** In Python, `x in a` for a list is a linear search in one line. Placed inside a loop over $n$ elements it can give $\Theta(n^2)$ time. In the other direction, two nested loops are not automatically quadratic: what counts is how many times the inner body runs in total.

**Measuring an integer by its value.** Testing whether $N$ is prime by trying all divisors up to $\sqrt N$ takes at most about $\sqrt N$ divisions. The input, however, is written with $b \approx \log_2 N$ bits, so the bound is about $2^{b/2}$, exponential in the size of the input.

**Confusing the average case with a random input to a real program.** Real data are often nearly sorted, repetitive or chosen by an adversary. An average over uniformly random inputs says little about them.

**Forgetting the constants at the end.** For small inputs a simple $\Theta(n^2)$ method can beat a complicated $\Theta(n\log n)$ one, and practical libraries exploit this by switching methods for short lists.

## Where this leads

Everything here assumed that the number of rounds of each loop can be read off directly. For [recursive algorithms](recursion.md) the count satisfies a recurrence instead. Amortised analysis, treated later, averages the cost over a sequence of operations and not over random inputs. The first use of these counts is to compare two ways of storing a sequence, [arrays and linked lists](../data-structures/arrays-and-linked-lists.md).
