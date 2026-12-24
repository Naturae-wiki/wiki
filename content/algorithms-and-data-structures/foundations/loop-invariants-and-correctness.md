---
id: algorithms-and-data-structures/foundations/loop-invariants-and-correctness
title: Loop invariants and correctness
summary: Proving that a program does what it should, with a property kept by every iteration and a measure that must decrease.
prerequisites: [algorithms-and-data-structures/foundations/algorithms, discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [algorithms, correctness, program-verification]
aliases: [invariante di ciclo, correttezza degli algoritmi, loop variant]
references:
  - title: "Loop invariant"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Loop_invariant
    license: CC-BY-SA-4.0
    note: Checked the definition of a loop invariant and the Floyd-Hoare rule for while loops, which assumes that the loop halts.
  - title: "Binary search"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/num_methods/binary_search.md
    license: CC-BY-SA-4.0
    note: Checked the pattern of a correctness proof that combines an invariant with a quantity that decreases at every step.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A loop may run a million times, and nobody can follow a million different states of the variables. To understand it we look for something that does not change: a statement about the variables that is true before the first round and that every round leaves true. Such a statement is still true at the end, however many rounds there were, and if it is well chosen it says that the answer is right. A second and separate observation, that some quantity keeps shrinking, shows that there is an end.

## What has to be proved

The behaviour required of an [algorithm](algorithms.md) is stated by a **precondition** on the input and a **postcondition** on the result. There are two levels of correctness. An algorithm is **partially correct** if, whenever it starts from a state satisfying the precondition and stops, the postcondition holds. It is **totally correct** if in addition it does stop whenever the precondition holds. Partial correctness alone is a weak promise: the program "while true, do nothing" satisfies it for every postcondition.

Consider a loop "while $C$ do $S$", where $C$ is a condition without side effects and $S$ is the body.

A **loop invariant** is a statement $I$ about the variables such that

1. $I$ holds just before the loop starts (*initialisation*);
2. if $I$ and $C$ hold and the body $S$ is executed, then $I$ holds again afterwards (*maintenance*).

A **variant** is an expression $V$ whose value is an integer, such that whenever $I$ and $C$ hold, $V \ge 0$ and executing $S$ makes $V$ strictly smaller.

**Theorem.** If $I$ is a loop invariant, and the loop stops because $C$ is false, then $I$ holds and $C$ fails at that moment. If there is also a variant $V$, and each execution of the body terminates, then the loop stops.

*Proof.* Let $P(k)$ be the statement "if the body is executed at least $k$ times, then $I$ holds after $k$ executions". $P(0)$ is initialisation. If $P(k)$ holds and the body is executed once more, then $C$ was true at that point, so maintenance gives $P(k+1)$. By [induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md) $I$ holds after any number of rounds, in particular after the last one, when $C$ is false. For the second part, let $v$ be the value of $V$ when the first round starts. After $k$ rounds $V \le v - k$. If round $k + 1$ takes place, then $V \ge 0$ at its start, so $k \le v$. Hence there are at most $v + 1$ rounds. $\blacksquare$

What remains is pure logic about one moment: check that $I$ together with "not $C$" implies the postcondition.

## Worked example: fast exponentiation

The task is to compute $x^n$ for an integer $x$ and an integer $n \ge 0$, with the convention $x^0 = 1$. Multiplying by $x$ a total of $n$ times is slow. This version squares instead:

```python
def power(x, n):
    r, b, e = 1, x, n
    while e > 0:
        if e % 2 == 1:
            r = r * b
        b = b * b
        e = e // 2
    return r

print(power(3, 13), 3 ** 13)
```

```output
1594323 1594323
```

The code is short, but it is not obvious that it is right. The invariant explains it:

$$
I:\quad r\cdot b^{e} = x^n \ \text{ and } \ e \text{ is an integer with } e \ge 0 .
$$

In words, the answer is always the product of what has been collected, $r$, and what is still owed, $b^e$.

*Initialisation.* At the start $r = 1$, $b = x$, $e = n$, so $r\,b^e = x^n$, and $n \ge 0$ is the precondition.

*Maintenance.* Suppose $I$ holds and $e > 0$. Let $r', b', e'$ be the values after the body. If $e$ is even, $e = 2q$, then $r' = r$, $b' = b^2$, $e' = q$, and

$$
r'\,(b')^{e'} = r\,(b^2)^q = r\,b^{2q} = x^n .
$$

If $e$ is odd, $e = 2q+1$, then $r' = rb$, $b' = b^2$ and $e' = q$, since `//` rounds down. So

$$
r'\,(b')^{e'} = r b\,(b^2)^q = r\,b^{2q+1} = x^n .
$$

In both cases $e' = q \ge 0$.

*Conclusion.* The loop ends when $e > 0$ is false. With $e \ge 0$ this means $e = 0$, and the invariant becomes $r = x^n$, the postcondition.

*Termination.* Take $V = e$. When $e > 0$, it is a positive integer and $\lfloor e/2\rfloor < e$.

![The variables of the fast exponentiation loop for x = 3 and n = 13 at each test of the loop condition. The value of b grows, r grows whenever e is odd, and e falls, while the last column, computed from the first three, equals 1594323 in every row. In the last row e is 0 and the invariant reads r = 1594323.](../../../figures/algorithms-and-data-structures/foundations/power-invariant-trace.svg)

The variant also gives a cost. Since $e$ is halved and rounded down, the loop runs $\lfloor\log_2 n\rfloor + 1$ times for $n \ge 1$: four rounds for $n = 13$. As a limiting case, for $n = 0$ the body never runs, and the result 1 is what initialisation promises.

## Invariants about arrays

For a loop that scans a list, the invariant usually says that the job is finished for the part already seen. Here is the maximum of a non-empty list $a[0], \dots, a[n-1]$:

```python
def maximum(a):
    m, i = a[0], 1
    while i < len(a):
        if a[i] > m:
            m = a[i]
        i = i + 1
    return m
```

The invariant is: $1 \le i \le n$, and $m$ is the largest of $a[0], \dots, a[i-1]$. It holds at the start, because $i = 1$ and $m = a[0]$. In a round, $m$ becomes the larger of the old $m$ and $a[i]$, so it is the largest of $a[0], \dots, a[i]$. Then $i$ increases by one, which restores the wording of the invariant, and $i \le n$ because $i < n$ held before. At the end $i \ge n$ and $i \le n$ give $i = n$, so $m$ is the largest of the whole list. The variant is $n - i$.

The bound $i \le n$ looks like bookkeeping, but the conclusion needs it. Without it we would know only that $i \ge n$ at the end, not that exactly the whole list was covered. Precise bounds of this sort are where off-by-one errors are found. The precondition matters as well: for an empty list the invariant is false at the start, and the program fails on `a[0]`.

## How to find an invariant

There is no mechanical recipe that always works, but one strategy covers many cases: take the postcondition and weaken it until it is true at the start. One way is to replace a constant by a variable. "$m$ is the largest of the first $n$ elements" becomes "of the first $i$ elements". Another is to add a term for the unfinished work, as when $r = x^n$ becomes $r\,b^e = x^n$, which reduces to the goal when $e = 0$.

Then test the candidate on a trace. If a row violates it, either the candidate or the program is wrong. The invariant can also be written into the program as an assertion, which stops the run at the first violation. This catches errors in the runs that are made, but it is not a proof for the others.

## Common mistakes

**A true statement that proves nothing.** "$r$ and $b$ are integers" is an invariant of the exponentiation loop. It is useless, because together with $e = 0$ it does not give $r = x^n$.

**A true statement that is not preserved by itself.** Let $s$ and $i$ start at 0, and let each round add 1 to $i$ and then $i$ to $s$. The statement $s \ge 0$ holds after every round, yet maintenance fails for it: from $s = 0$ and $i = -5$ the body gives $s = -4$. Such a state never occurs, but the statement does not exclude it. The remedy is to strengthen the claim to "$s \ge 0$ and $i \ge 0$", just as in induction a stronger hypothesis can be easier to prove.

**Expecting the invariant to hold inside the body.** It may be broken between two instructions, as when $b$ has been squared and $e$ has not yet been halved. It must hold again when the body ends.

**A variant that skips the exit or never reaches it.** In "while $x \ne 1$, subtract 2 from $x$", the value of $x$ decreases, but starting from 4 it goes $4, 2, 0, -2, \dots$ and the loop does not stop, because $x$ is not bounded below when the condition holds. Decreasing real numbers do not suffice either: $1, \frac12, \frac14, \dots$ stay positive for ever. The variant must take values, such as non-negative integers, that cannot decrease infinitely often.

## Where this leads

The proof of the theorem was an induction on the number of rounds, and the corresponding tool for [recursion](recursion.md) is induction on the size of the input. The method returns wherever the bounds of a loop are delicate, above all in binary search, and in the proofs that sorting algorithms work. For loops over data structures, the invariant often describes the shape of the structure, for example that a certain part of an array is already sorted.
