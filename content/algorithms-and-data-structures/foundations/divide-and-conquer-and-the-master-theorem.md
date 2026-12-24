---
id: algorithms-and-data-structures/foundations/divide-and-conquer-and-the-master-theorem
title: Divide and conquer and the master theorem
summary: Splitting a problem into parts, solving them and combining, with the theorem that gives the running time of the recurrence.
prerequisites: [algorithms-and-data-structures/foundations/recursion, algorithms-and-data-structures/foundations/analysis-of-algorithms, discrete-mathematics/combinatorics/recurrence-relations]
tags: [algorithms, divide-and-conquer, recurrences]
aliases: [divide et impera, teorema principale, teorema dell'esperto]
references:
  - title: "Master theorem (analysis of algorithms)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Master_theorem_(analysis_of_algorithms)
    license: CC-BY-SA-4.0
    note: Checked the three cases, the regularity condition, the logarithmic extension of the second case and the recurrences not covered.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A large problem can often be cut into smaller problems of the same kind, whose answers are then put together. If the parts are a fixed fraction of the whole, the sizes fall fast: 30 halvings reduce even a billion items to single ones. Whether this makes the algorithm fast depends on a contest between two effects: the parts get smaller, but there are more of them. The master theorem settles the contest by comparing two exponents. This page explains the method on the multiplication of long numbers and then derives the theorem.

## The method and its recurrence

A divide and conquer algorithm has three stages. **Divide** the input into parts. **Conquer** each part by calling the algorithm itself, or directly if the part is small enough. **Combine** the partial answers. It is a form of [recursion](recursion.md), and its correctness is proved in the same way, by induction on the size.

Suppose an input of size $n$ gives $a$ parts, each of size $n/b$, and that dividing and combining together cost $f(n)$. The running time then satisfies

$$
T(n) = a\,T(n/b) + f(n), \qquad T(1) = \Theta(1),
$$

with constants $a \ge 1$ and $b > 1$. The two numbers mean different things. Binary search cuts the array in two, but continues in one half only, so it has $a = 1$ and $b = 2$. The parts may also overlap, or be new objects computed from the input, so $a$ can exceed $b$.

## Example: multiplying long numbers

The school method multiplies each digit of one number with each digit of the other. For two numbers of $n$ digits this takes $n^2$ digit products, plus additions, so $\Theta(n^2)$ steps.

Now cut each number in the middle, for $n$ even. With $m = n/2$, write $x = x_1 10^m + x_0$ and $y = y_1 10^m + y_0$. Then

$$
xy = x_1y_1\,10^{2m} + (x_1y_0 + x_0y_1)\,10^m + x_0y_0 .
$$

This needs four products of numbers half as long. Multiplying by a power of 10 is a shift, and additions take $\Theta(n)$, so $T(n) = 4T(n/2) + \Theta(n)$. As we shall see, the solution is $\Theta(n^2)$ again, and nothing is gained.

Karatsuba's method saves one product. The middle bracket can be obtained from products needed anyway:

$$
x_1y_0 + x_0y_1 = (x_1 + x_0)(y_1 + y_0) - x_1y_1 - x_0y_0 .
$$

Expanding the right side confirms it. For $1234\cdot 5678$ the three products are $12\cdot 56 = 672$, $34\cdot 78 = 2652$ and $46\cdot 134 = 6164$. The middle term is $6164 - 672 - 2652 = 2840$, and

$$
672\cdot 10^4 + 2840\cdot 10^2 + 2652 = 6720000 + 284000 + 2652 = 7006652 .
$$

```python
def multiply(x, y):
    if x < 10 or y < 10:
        return x * y
    m = max(len(str(x)), len(str(y))) // 2
    x1, x0 = divmod(x, 10**m)
    y1, y0 = divmod(y, 10**m)
    high = multiply(x1, y1)
    low = multiply(x0, y0)
    middle = multiply(x1 + x0, y1 + y0) - high - low
    return high * 10**(2 * m) + middle * 10**m + low

print(multiply(1234, 5678))
```

```output
7006652
```

The recurrence is now $T(n) = 3T(n/2) + \Theta(n)$. The sums such as $134$ can have one digit more than $n/2$, which we ignore; it does not change the order of growth. Going from 4 to 3 may look like a saving of a quarter, but it is made again at each level of the recursion.

## Adding up the levels

Draw the tree of calls. The root has size $n$. At depth $j$ there are $a^j$ calls, each of size $n/b^j$, so the work done there, outside the recursive calls, is $a^j f(n/b^j)$. If $n = b^k$, the calls of size 1 are at depth $k = \log_b n$.

Take $f(n) = n^d$ with $d \ge 0$. The work at depth $j$ is

$$
a^j\left(\frac{n}{b^j}\right)^d = n^d\rho^j, \qquad \rho = \frac{a}{b^d} .
$$

The levels form a geometric progression, and everything depends on whether its ratio $\rho$ is below, equal to or above 1.

![Work on each level of the recursion for T(n) = a T(n/2) + n with T(1) = 1 and n = 16. With one part the work halves at each level and the top dominates; with two parts all levels cost 16; with three parts it grows by a factor 1.5 and the bottom dominates.](../../../figures/algorithms-and-data-structures/foundations/recursion-tree-levels.svg)

The number of calls at the bottom is $a^k = a^{\log_b n} = n^{\log_b a}$, because both sides have the same logarithm to base $b$, namely $k\log_b a$. The total is therefore

$$
T(n) = \Theta\bigl(n^{\log_b a}\bigr) + n^d\sum_{j=0}^{k-1}\rho^j .
$$

If $\rho < 1$, that is $d > \log_b a$, the sum lies between 1 and the constant $1/(1-\rho)$, and $n^{\log_b a}$ is smaller than $n^d$, so $T(n) = \Theta(n^d)$. The root dominates. If $\rho = 1$, the sum is $k = \log_b n$, so $T(n) = \Theta(n^d\log n)$. If $\rho > 1$, the sum is $(\rho^k - 1)/(\rho - 1)$, a constant times $\rho^k$ in order of growth, and $n^d\rho^k = n^d a^k/b^{dk} = a^k = n^{\log_b a}$. The bottom dominates.

The figure can be checked by hand. For $a = 3$ the levels are $16, 24, 36, 54, 81$, with sum 211; computing $T(2) = 3 + 2 = 5$, $T(4) = 19$, $T(8) = 65$ and $T(16) = 3\cdot 65 + 16 = 211$ from the recurrence gives the same.

## The master theorem

The general statement allows other functions $f$ and compares them with $n^{\log_b a}$, the number of calls at the bottom. Let $c^* = \log_b a$.

1. If $f(n) = O(n^c)$ for some $c < c^*$, then $T(n) = \Theta(n^{c^*})$.
2. If $f(n) = \Theta(n^{c^*}(\log n)^p)$ for some $p \ge 0$, then $T(n) = \Theta(n^{c^*}(\log n)^{p+1})$.
3. If $f(n) = \Omega(n^c)$ for some $c > c^*$, and $a f(n/b) \le \kappa f(n)$ for some constant $\kappa < 1$ and all large $n$, then $T(n) = \Theta(f(n))$.

The extra condition in case 3 says that the work really decreases by a constant factor from level to level. For $f(n) = n^d$ it holds automatically with $\kappa = \rho$. We proved the theorem for powers $n^d$ and for $n$ a power of $b$. It also holds, as is shown in textbooks, when the sizes are rounded to $\lfloor n/b\rfloor$ or $\lceil n/b\rceil$.

| Algorithm | $a$, $b$, $f(n)$ | $\log_b a$ | case | $T(n)$ |
|---|---|---|---|---|
| binary search, worst case | $1, 2, \Theta(1)$ | 0 | 2 | $\Theta(\log n)$ |
| merge sort | $2, 2, \Theta(n)$ | 1 | 2 | $\Theta(n\log n)$ |
| long multiplication, 4 products | $4, 2, \Theta(n)$ | 2 | 1 | $\Theta(n^2)$ |
| Karatsuba | $3, 2, \Theta(n)$ | $\approx 1.585$ | 1 | $\Theta(n^{\log_2 3})$ |
| one half, linear work | $1, 2, \Theta(n)$ | 0 | 3 | $\Theta(n)$ |

To see what Karatsuba's saving amounts to, count the products at the bottom for $n = 1024 = 2^{10}$: $4^{10} = 1048576$ against $3^{10} = 59049$, about 18 times fewer. Each call makes more additions and subtractions than the version with four products, so for short numbers the school method wins, and practical programs switch to it below a certain length.

## Common mistakes

**Applying the theorem to the wrong recurrence.** It needs parts of size $n/b$. For $T(n) = 2T(n-1) + 1$ the size decreases by subtraction, and the solution is exponential; the methods for [linear recurrences](../../discrete-mathematics/combinatorics/recurrence-relations.md) apply. Two parts of different sizes, as in $T(n) = T(n/3) + T(2n/3) + n$, are not covered either. There, every level costs at most $n$ and there are $\Theta(\log n)$ levels, which gives $O(n\log n)$ directly.

**Overlooking the gaps between the cases.** For $T(n) = 2T(n/2) + n/\log n$, the function $f$ is smaller than $n$, but not smaller than $n^c$ for any $c < 1$. None of the three cases applies. An extended version gives $\Theta(n\log\log n)$.

**Ignoring the cost of dividing.** In Python, `a[:mid]` copies half the list. A binary search written with slices satisfies $T(n) = T(n/2) + \Theta(n)$ and takes linear time, the last line of the table, not logarithmic time.

**Guessing with $O$ in an induction.** To verify $T(n) = 2T(n/2) + n$ by induction, assuming "$T(n/2) = O(n)$" and concluding $T(n) = O(n) + n = O(n)$ is wrong: the hidden constant grows at every step. An induction must carry one explicit constant.

## Where this leads

Merge sort and quicksort are the best known uses of the method, and the first is the balanced case of the theorem. Selection of the median, fast matrix multiplication and the fast Fourier transform also split the input into parts. When the parts are not independent but share smaller subproblems, solving them separately repeats work, and dynamic programming is the better plan.
