---
id: algorithms-and-data-structures/foundations/recursion
title: Recursion
summary: Solving a problem through smaller instances of itself, with a base case, a call stack and a cost given by a recurrence.
prerequisites: [algorithms-and-data-structures/foundations/algorithms, discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [algorithms, recursion, call-stack]
aliases: [ricorsione, algoritmi ricorsivi]
references:
  - title: "Operating Systems and Middleware, appendix: Stacks"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/stacks.tex
    license: CC-BY-SA-3.0
    note: Checked how activation records with return addresses, saved registers and local variables are kept on a stack.
  - title: "Primitive recursion"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/openlogic/blob/master/content/computability/recursive-functions/primitive-recursion.tex
    license: CC-BY-4.0
    note: Checked why a value at 0 and a rule from x to x + 1 define a function on all natural numbers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To find out how many people stand in front of you in a queue, you can ask the person ahead the same question and add one to the reply. That person does the same, and so on, until the first in the queue answers "none". Nobody counts more than one step, yet the right number travels back to you. A **recursive** algorithm works like this: it solves an instance of a problem by solving one or more smaller instances of the same problem and combining the answers.

## The shape of a recursive algorithm

A recursive procedure has two ingredients. A **base case** is an input so small that the answer is given directly. A **recursive case** reduces any other input to smaller ones, calls the same procedure on them, and builds the answer from the results.

The factorial shows the pattern, with $0! = 1$ and $n! = n\cdot(n-1)!$ for $n \ge 1$:

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(4))
```

```output
24
```

The definition is not circular, because each call refers to a smaller number and the chain ends at 0. In general a recursion on inputs with a size in the natural numbers terminates if every recursive call is made on an input of strictly smaller size, and each call makes finitely many calls and does finite work. A decreasing sequence of natural numbers cannot be infinite, so no chain of calls can be.

## Why it is correct: induction

The proof that a recursive algorithm is right follows its code. Prove the claim for the base cases. For the other cases, assume that the recursive calls return correct answers and show that the combination is correct. This is [induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md) on the size of the input, in its strong form if the calls go to sizes other than $n-1$.

This also suggests how to write such algorithms. Do not try to follow the calls down in your head. Specify exactly what the procedure promises, trust the promise for smaller inputs, and check one level.

## Worked example: the Towers of Hanoi

There are three pegs, A, B and C, and $n$ discs of different sizes stacked on A, with the largest at the bottom. One move takes the top disc of a peg and puts it on another peg, never on a smaller disc. Move the whole tower to C.

Finding a sequence of moves for $n = 5$ by trial is laborious. Recursively it takes three lines. The largest disc can move to C only when it is alone on A and C is free, so the other $n-1$ discs must be on B at that moment. Hence: move $n-1$ discs from A to B, move the largest to C, move the $n-1$ discs from B to C. The two smaller tasks have the same form, with the pegs in other roles, and the largest disc never gets in their way because every other disc may lie on it.

```python
def hanoi(n, source, target, spare, moves):
    if n == 0:
        return
    hanoi(n - 1, source, spare, target, moves)
    moves.append(f"{n}:{source}{target}")
    hanoi(n - 1, spare, target, source, moves)

moves = []
hanoi(3, "A", "C", "B", moves)
print(moves)
```

```output
['1:AC', '2:AB', '1:CB', '3:AC', '1:BA', '2:BC', '1:AC']
```

Here `2:AB` means that disc 2 goes from A to B. The base case is $n = 0$, where there is nothing to do.

![Left: the tree of calls for three discs. Each circle shows the number of discs n of a call and next to it the move that the call makes, with its position in the sequence; the calls with n = 0 are omitted. Right: the call stack at the moment of move 3, holding one record for each call on the path from the root to the shaded circle.](../../../figures/algorithms-and-data-structures/foundations/hanoi-call-tree.svg)

## The call stack

While `hanoi(2, ...)` runs, the call `hanoi(3, ...)` that started it is suspended, with its own values of `n` and of the pegs, and must resume later at the right place. The computer keeps an **activation record** for each unfinished call, containing its parameters and local variables as needed, and the address at which the caller continues. The records are stored on a stack: a call adds one on top, and a return removes the top one. This is enough because calls end in the reverse of the order in which they began.

Two quantities must therefore be kept apart. Suppose that each call does a bounded amount of work of its own and keeps a record of bounded size. Then the *number of calls* determines the time. The *depth*, the largest number of calls unfinished at the same moment, determines the memory. In the tree of calls these are the number of nodes and the number of levels. For Hanoi with three discs, counting the calls with $n = 0$ as well, there are 15 calls but at most 4 records on the stack.

The stack is finite. A recursion that is too deep ends in a stack overflow, or in Python in a `RecursionError`, since the interpreter imposes a limit, 1000 by default. A recursion on a list of a million elements that removes one element per call fails for this reason, even though its logic is correct.

## The cost is a recurrence

The running time of a recursive algorithm is described by an equation that refers to itself in the same way as the code. Let $M(n)$ be the number of moves for $n$ discs. The code gives

$$
M(0) = 0, \qquad M(n) = 2M(n-1) + 1 \quad (n \ge 1),
$$

so the values are $0, 1, 3, 7, 15, \dots$, which suggests $M(n) = 2^n - 1$. Induction confirms it: $2^0 - 1 = 0$, and if $M(n-1) = 2^{n-1} - 1$, then $M(n) = 2(2^{n-1} - 1) + 1 = 2^n - 1$. For $n = 3$ this is 7, as in the output above.

No method does better. The largest disc must move at least once. Before its first move the other $n - 1$ discs must all be on one peg, and after its last move they must be brought from a single peg to C. If $m(n)$ is the smallest possible number of moves, then $m(n) \ge 2m(n-1) + 1$ with $m(0) = 0$, and by induction $m(n) \ge 2^n - 1$. The recursion is not the reason for the exponential cost; the problem is.

The form of the recurrence matters more than the presence of recursion. If each call does a constant amount of work $c$ besides its recursive calls, then

| recursive calls | recurrence | total work |
|---|---|---|
| one, on $n-1$ | $T(n) = T(n-1) + c$ | proportional to $n$ |
| one, on $\lfloor n/2\rfloor$ | $T(n) = T(\lfloor n/2\rfloor) + c$ | proportional to $\log n$ |
| two, on $n-1$ | $T(n) = 2T(n-1) + c$ | proportional to $2^n$ |

The first line describes `factorial`, if each multiplication counts as one step. In the second the input can be halved only about $\log_2 n$ times before it reaches the base case. General methods for solving such equations are the subject of [recurrence relations](../../discrete-mathematics/combinatorics/recurrence-relations.md).

## Recursion and loops

Any loop can be written as a recursion, by turning the variables of the loop into parameters. Conversely, any recursion can be replaced by a loop that manages its own stack of pending work. If the recursive call is the very last action of the procedure, called **tail recursion**, nothing in the suspended call is needed any more, and a plain loop without a stack suffices. Some compilers make this change by themselves; the standard Python interpreter does not.

Recursion is the natural choice when the data are themselves recursive. A folder contains files and other folders, so its total size is the sum of the sizes of its files and of the total sizes of its folders, and the code says just that. A loop is usually preferable when the recursion would merely count down.

## Common mistakes

**A base case that is missed.** `factorial(-1)` calls `factorial(-2)` and so on, and never meets 0. The base case exists, but the calls move away from it. A recursion that goes from $n$ to $n-2$ needs two base cases, for even and for odd inputs.

**A call that is not smaller.** Splitting a range into `[lo, mid]` and `[mid, hi]` can give back the same range when it has two elements, and then the recursion never ends.

**Discarding the result.** Writing `factorial(n - 1)` on a line of its own computes a value and throws it away. The answer of the smaller instance must be returned or used.

**Solving the same instance repeatedly.** If the calls overlap, as in the definition $F(n) = F(n-1) + F(n-2)$ of the Fibonacci numbers, the direct code recomputes the same values exponentially many times. Dynamic programming, treated later, stores them.

## Where this leads

Splitting an input into parts of about half the size and combining the solutions gives the divide and conquer method, behind merge sort and many other fast algorithms. Recursion is also the simplest way to visit trees and graphs. The correctness of loops has a parallel theory, described in [loop invariants and correctness](loop-invariants-and-correctness.md).
