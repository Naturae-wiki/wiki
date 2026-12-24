---
id: algorithms-and-data-structures/foundations/algorithms
title: Algorithms
summary: Finite, unambiguous procedures that turn an input into an output, how they are described and what makes one correct.
prerequisites: []
tags: [algorithms, correctness, pseudocode]
aliases: [algoritmo, algoritmi]
references:
  - title: "Algorithm"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Algorithm
    license: CC-BY-SA-4.0
    note: Checked the required properties, the origin of the word and the usual ways of describing an algorithm.
  - title: "Turing machines: Introduction"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/openlogic/blob/master/content/turing-machines/machines-computations/introduction.tex
    license: CC-BY-4.0
    note: Checked that Turing's 1936 machines make the idea of a computational procedure precise and ignore limits of time and storage.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When you add two long numbers on paper, you do not need to understand why the method works. You write the digits in columns, start from the right, carry when a column reaches ten, and stop when the columns run out. Anyone who follows the same steps on the same numbers gets the same answer, and so does a machine. A method of this kind, spelled out so completely that following it takes no judgement, is an algorithm. The word comes from the Latin form of the name of al-Khwarizmi, a ninth-century mathematician.

## Problems, instances and algorithms

A **computational problem** says which inputs are allowed and, for each of them, which outputs are acceptable. It says nothing about how to get there. An **instance** is one particular input. "Given an integer $n \ge 1$, write it in binary" is a problem, and $n = 13$ is an instance of it, with the answer 1101.

An **algorithm** is a finite list of instructions for solving a problem, with these properties:

- **Definite.** At every moment the next step is fixed by the instructions and by the current data. Two people who follow them cannot disagree about what to do.
- **Effective.** Each step is basic enough to be carried out exactly by whoever or whatever executes it, such as adding two digits or comparing two numbers.
- **Terminating.** For every allowed input it stops after a finite number of steps.
- **With input and output.** It starts from an instance, possibly an empty one, and delivers an answer.

An algorithm must handle every instance of its problem, not one lucky case. A **program** is an algorithm written in a language that a computer can execute, so the same algorithm can appear as many programs. In the other direction, one problem usually has many algorithms, which may differ greatly in speed.

The first property is relaxed in one important case. A randomised algorithm may toss coins, and then the next step is fixed by the instructions, the data and the result of the toss.

## A complete example: writing a number in binary

The binary digits of $n$ are the coefficients $d_i \in \{0, 1\}$ in $n = d_0 + 2d_1 + 4d_2 + \cdots$. All terms except the first are even, so $d_0$ is the remainder of $n$ divided by 2. Subtracting it and halving gives $d_1 + 2d_2 + \cdots$, a smaller number whose last binary digit is $d_1$. Repeating this produces the digits from right to left.

In words: write down the remainder of $n$ divided by 2, replace $n$ by the quotient, and repeat until $n$ is 0, placing each new digit to the left of the earlier ones. Written in Python, where `//` gives the quotient and `%` the remainder, this becomes:

```python
def to_binary(n):
    digits = ""
    while n > 0:
        digits = str(n % 2) + digits
        n = n // 2
    return digits

print(to_binary(13))
```

```output
1101
```

Executing it by hand on $n = 13$ is called tracing. The quotients are $13 \to 6 \to 3 \to 1 \to 0$ and the remainders are $1, 0, 1, 1$. Read from last to first they give 1101, and indeed $8 + 4 + 0 + 1 = 13$.

![The algorithm as a flowchart on the left and its trace on the input 13 on the right. Each row of the trace shows the value of n at the test, the digit produced and the digits collected so far. The fifth test finds n equal to 0 and the loop ends with 1101.](../../../figures/algorithms-and-data-structures/foundations/binary-conversion-flowchart.svg)

## Ways to describe an algorithm

The same method has now appeared in three forms: a sentence, a program and a flowchart. Each has its use. Prose explains the idea but easily hides a gap: does "repeat until $n$ is 0" test before or after the step? A flowchart shows the order of steps and the decisions, but becomes unreadable beyond a dozen boxes. A program is unambiguous, at the price of details that belong to the language and not to the method.

**Pseudocode** is a compromise. It keeps the loops and conditions of a program and allows ordinary mathematics and words where the meaning is clear:

```text
TO-BINARY(n):  n is an integer, n >= 1
    digits <- empty string
    while n > 0:
        put (n mod 2) in front of digits
        n <- floor(n / 2)
    return digits
```

A good description also states the **precondition**, what must hold of the input, and the **postcondition**, what is promised about the output. Here the precondition is that $n$ is an integer with $n \ge 1$, and the postcondition is that the returned digits $d_{k-1}\dots d_1 d_0$ satisfy $n = \sum_i d_i 2^i$ with $d_{k-1} = 1$.

## What makes an algorithm correct

An algorithm is **correct** if, for every input that satisfies the precondition, it stops and its output satisfies the postcondition. There are two separate claims in this sentence, and they are usually proved separately.

*It stops.* For $n \ge 1$ the quotient $\lfloor n/2\rfloor$ is a smaller integer and is not negative. A sequence of non-negative integers cannot decrease for ever, so $n$ reaches 0 and the loop ends.

*The answer is right.* After $k$ rounds, let $n_k$ be the current value of $n$ and $D_k$ the number written by the digits so far. We claim that $n = 2^k n_k + D_k$ throughout, where $n$ on the left is the original input. Before the loop, $k = 0$, $n_0 = n$ and $D_0 = 0$, so it holds. In one round $n_k$ is split as $n_k = 2 n_{k+1} + d_k$, and the digit $d_k$, placed in front of $k$ digits, is worth $d_k 2^k$. Therefore

$$
2^k n_k + D_k = 2^{k+1} n_{k+1} + d_k 2^k + D_k = 2^{k+1} n_{k+1} + D_{k+1} ,
$$

and the relation survives the round. When the loop ends, $n_k = 0$ and the relation says $n = D_k$: the digits are a binary form of the input. The leading digit is 1, because the last round starts with $n_k = 1$, the only positive integer whose half rounds down to 0.

In the trace for 13, after two rounds $n_2 = 3$ and the digits are 01, and $4\cdot 3 + 1 = 13$ as required. A relation that every round preserves is called a loop invariant, and the page on [loop invariants and correctness](loop-invariants-and-correctness.md) turns this argument into a general method.

Running the program on examples cannot replace the proof. A test checks one instance, and this problem has infinitely many. Tests are still valuable, because one failing instance is enough to show that an algorithm is wrong, and because a proof about pseudocode says nothing about a typing error in the program.

## Common mistakes

**Forgetting the edge of the input range.** Called with $n = 0$, the program returns an empty string and not "0". That is no contradiction with the proof, whose precondition was $n \ge 1$, but a user of the program may be surprised. Either the precondition is documented or the case is handled separately.

**Assuming termination.** Consider this procedure: while $n \ne 1$, replace $n$ by $n/2$ if it is even and by $3n + 1$ if it is odd. Every step is definite and effective, yet nobody has proved that it stops for every positive integer $n$. This is the Collatz problem. Until it is settled we cannot claim that the procedure is an algorithm for all positive integers, however many values have been tried.

**Confusing the problem with one method.** Binary digits can also be found from the left, by repeatedly subtracting the largest power of 2 that fits: $13 - 8 = 5$, $5 - 4 = 1$, $1 - 1 = 0$. The problem is the same and so is the answer, but the algorithm is different.

## Where this leads

Once an algorithm is known to be correct, the next question is what it costs. For $n \ge 1$ the loop above runs once per binary digit, four times for 13 and only 20 times for a million. Describing such growth needs [asymptotic notation](asymptotic-notation.md), and counting steps systematically is the [analysis of algorithms](analysis-of-algorithms.md). Algorithms that call themselves on smaller inputs are treated under [recursion](recursion.md).

This page has relied on an informal idea of a "basic step". Alan Turing gave a precise version in 1936 with his abstract machines, which made it possible to prove that some well-defined problems have no algorithm at all. That is the starting point of the theory of computation.
