---
id: theory-of-computation/computational-complexity/time-and-space-complexity
title: Time and space complexity
summary: Classes of problems by the time and memory a Turing machine needs, and the hierarchy theorems that separate them.
prerequisites: [theory-of-computation/computability/turing-machines, algorithms-and-data-structures/foundations/asymptotic-notation]
tags: [complexity-theory, complexity-classes, turing-machines]
aliases: [complessità temporale e spaziale, classi di complessità, teorema di gerarchia]
references:
  - title: "Time hierarchy theorem"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Time_hierarchy_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement with the logarithmic factor, time-constructible bounds, the diagonal proof and P different from EXPTIME.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Knowing that a problem can be solved by an algorithm says nothing about whether we would live to see the answer. Complexity theory asks how much time and how much memory a problem requires as the input grows. It speaks about problems, not about programs: a slow program for a problem may have a faster replacement, and the question is what the best conceivable program can do. Problems with similar needs are collected into classes, and the aim is to find out how the classes are related.

## Measuring a machine

The measuring instrument is the [Turing machine](../computability/turing-machines.md), here with a fixed finite number of tapes: a read-only input tape, whose head stays within one cell of the input, and one or more work tapes. In each step the machine reads one cell on every tape, and moves each head by at most one cell. Consider only machines that halt on every input.

- The **running time** is the function $t(n)$ giving the largest number of steps the machine makes on any input of length $n$.
- The **space** is the function $s(n)$ giving the largest number of work-tape cells it visits on any input of length $n$. The input tape is not counted, so the space can be smaller than $n$.

Both are worst-case measures. For a function $f$, the class $\mathrm{TIME}(f(n))$ contains the languages decided by some machine with running time [$O(f(n))$](../../algorithms-and-data-structures/foundations/asymptotic-notation.md), and $\mathrm{SPACE}(f(n))$ those decided in space $O(f(n))$. Restricting attention to languages, that is to yes or no questions, keeps the definitions simple.

The input length is the number of symbols, not the size of a number written in them. An integer $N$ in binary has length $n = \lfloor \log_2 N\rfloor + 1$, so an algorithm that makes about $\sqrt N$ trial divisions makes about $2^{n/2}$ of them: exponentially many in the length of its input.

## Worked example: one language, three machines

Take the words $0^k1^k$, of length $n = 2k$. The page on Turing machines describes a one-tape machine that erases a $0$ at the left end and a $1$ at the right end, and repeats. On these words it makes $2k^2 + 3k + 1 = \tfrac{n^2}{2} + \tfrac{3n}{2} + 1$ steps, on the order of $n^2$. (That machine writes on its input tape, which the one-tape model allows.)

A work tape saves the travelling. Copy the zeros to the work tape in $k$ steps; at the first $1$ use one step to move the work head back onto the last zero; match ones against zeros moving left on the work tape, $k$ steps; one last step sees that both are used up. For $k \ge 1$ the total is $2k + 2 = n + 2$ steps, with $O(n)$ cells.

A third machine writes just a counter on the work tape. It adds 1 for each zero, subtracts 1 for each one, and accepts if the counter ends at zero without having tried to go below it, rejecting if a zero follows a one. On $0^k1^k$ the largest value is $k$, which in binary takes $\lfloor\log_2 k\rfloor + 1$ cells, and on any input of length $n$ the counter is at most $n$. So the language is in $\mathrm{SPACE}(\log n)$.

| $n$ | one tape, steps | two tapes, steps | counter, cells |
|---|---|---|---|
| 16 | 153 | 18 | 4 |
| 64 | 2,145 | 66 | 6 |
| 256 | 33,153 | 258 | 8 |
| 1024 | 525,825 | 1026 | 10 |

![Left: steps counted by running the one-tape and the two-tape machine on words 0...01...1; on logarithmic scales the first curve approaches slope 2 and the second slope 1. Right: each class drawn inside the next one. Whether neighbouring classes differ is not known, but the innermost differs from PSPACE and P differs from EXP.](../../../figures/theory-of-computation/computational-complexity/time-space-classes.svg)

## Classes that survive a change of model

The example shows that the exact exponent depends on the machine. The damage is limited, however: $t \ge n$ steps of a machine with several tapes can be simulated with one tape in $O(t^2)$ steps, and a square of a polynomial is a polynomial. This suggests classes with coarse limits:

$$
\mathrm P = \bigcup_{k \ge 1} \mathrm{TIME}(n^k), \qquad \mathrm{EXP} = \bigcup_{k \ge 1} \mathrm{TIME}(2^{n^k}),
$$

$$
\mathrm L = \mathrm{SPACE}(\log n), \qquad \mathrm{PSPACE} = \bigcup_{k \ge 1} \mathrm{SPACE}(n^k) .
$$

They are the same for one tape or many (with the read-only input tape kept apart in the case of $\mathrm L$).

## Time against space

**Time bounds space.** In $t$ steps a head visits at most $t + 1$ cells, so for $f(n) \ge 1$ we have $\mathrm{TIME}(f(n)) \subseteq \mathrm{SPACE}(f(n))$.

**Space bounds time, exponentially.** Suppose a machine uses at most $s$ cells on one work tape. A configuration consists of the state, the position of the input head, the position of the work head and the contents of the $s$ cells, so there are at most

$$
|Q| \cdot (n + 2) \cdot s \cdot |\Gamma|^{s}
$$

of them, where $Q$ is the set of states and $\Gamma$ the tape alphabet. A deterministic machine that repeats a configuration loops for ever. Ours always halts, so it never repeats one, and the count bounds its running time. If $s$ is $O(f(n))$ with $f(n) \ge \log_2 n$, every factor is at most $2$ to a constant times $f(n)$, and the time is $2^{O(f(n))}$. As a small invented case, 5 states, 3 symbols, $n = 16$ and $s = 4$ give at most $5 \cdot 18 \cdot 4 \cdot 81 = 29{,}160$ steps.

Applying the two facts in turn yields a chain:

$$
\mathrm L \subseteq \mathrm P \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXP} .
$$

Logarithmic space gives time $2^{O(\log n)} = n^{O(1)}$, polynomial time uses polynomial space, and polynomial space gives time $2^{O(n^k)}$.

## More time solves more problems

Is anything gained by allowing more time? A bound $f$ is called **time-constructible** if a machine can count out $f(n)$ steps in $O(f(n))$ time, given an input of length $n$. Polynomials such as $n^2$ and exponentials such as $2^n$ qualify.

**Time hierarchy theorem.** Let $f$ be time-constructible, $g(n) \ge n$, and $g(n)\log g(n) = o(f(n))$. Then $\mathrm{TIME}(g(n))$ is a proper subset of $\mathrm{TIME}(f(n))$.

*Proof.* The inclusion is clear, since $g = o(f)$. For a language in the difference we use a diagonal argument with a clock. A known construction, which we take as given, simulates $t$ steps of any machine $M$, from its description, in at most $c_M\,t\log t$ steps on a fixed number of tapes. The constant $c_M$ depends on $M$ and not on the input.

Let $D$ work as follows on an input $w$ of length $n$. If $w$ does not have the form $\langle M\rangle\#0^j$, the description of a machine followed by padding, reject. Otherwise count out $f(n)$, and simulate $M$ on the whole word $w$ until $M$ halts or $f(n)$ steps of the simulation have been spent. If $M$ rejected, accept. In all other cases, reject.

$D$ runs in time $O(f(n))$, so its language is in $\mathrm{TIME}(f(n))$. Suppose a machine $M$ decided the same language in time $O(g(n))$. The simulation of $M$ on inputs of length $n$ would need at most a constant times $g(n)\log g(n)$ steps, and by hypothesis this is less than $f(n)$ for all large $n$. Choose the padding $j$ long enough. On $w = \langle M\rangle\#0^j$ the simulation finishes in time, and $D$ accepts exactly when $M$ rejects. So they do not decide the same language, a contradiction. $\square$

The padding is needed because $M$ may be slow on short inputs, and the logarithm is the cost of the simulation. A simpler simulation with cost $c_M t^2$ gives a weaker theorem, with $g(n)^2 = o(f(n))$, that is still enough for the next result.

**Corollary.** $\mathrm P \ne \mathrm{EXP}$. Every $n^k$ is $O(2^n)$, so $\mathrm P \subseteq \mathrm{TIME}(2^n)$. Since $2^n \log_2 2^n = n\,2^n = o(8^n)$, the theorem says that $\mathrm{TIME}(2^n)$ is a proper subset of $\mathrm{TIME}(8^n)$, and $8^n = 2^{3n}$ lies within $\mathrm{EXP}$. Similarly, for every $k \ge 1$, $n^k \log n^k = o(n^{k+1})$, so $\mathrm{TIME}(n^k)$ is a proper subset of $\mathrm{TIME}(n^{k+1})$: within $\mathrm P$ no exponent is large enough for everything.

## The same for space

A universal machine can write each symbol of $M$ as a block of fixed length, so simulating $M$ costs a constant factor in space and no logarithm. Call $f$ **space-constructible** if a machine can mark off $f(n)$ cells using $O(f(n))$ space. For space-constructible $f(n) \ge \log_2 n$ and $g = o(f)$, $\mathrm{SPACE}(g(n))$ is a proper subset of $\mathrm{SPACE}(f(n))$. The proof is the same, with marked-off cells in place of the clock and a step counter to stop simulations that loop. In particular $\mathrm L \ne \mathrm{PSPACE}$, because $\log n = o(n)$.

Look again at the chain. Since $\mathrm L \ne \mathrm{PSPACE}$, at least one of the inclusions $\mathrm L \subseteq \mathrm P$ and $\mathrm P \subseteq \mathrm{PSPACE}$ is strict; since $\mathrm P \ne \mathrm{EXP}$, so is at least one of $\mathrm P \subseteq \mathrm{PSPACE}$ and $\mathrm{PSPACE} \subseteq \mathrm{EXP}$. Nobody has proved which. The hierarchy theorems compare time with time and space with space, and comparing different resources is where the open problems are.

## Common mistakes

- **Reading membership as a lower bound.** Every language in $\mathrm{TIME}(n)$ is also in $\mathrm{TIME}(n^3)$. To say that a problem needs time $n^3$ one must exclude every faster machine.
- **Measuring in the value of a number instead of its length.** Trial division is the standard trap.
- **Forgetting the condition on $f$.** For artificially chosen bounds that cannot be computed within themselves, the hierarchy theorem can fail.
- **Equating $\mathrm P$ with "fast".** Time $n^{100}$ is polynomial. The class is a robust first approximation to feasibility, not a guarantee.

## Where this leads

This page refines the theory of Turing machines, from what can be decided to what can be decided within limits, and the hierarchy theorem reuses the argument of the [halting problem](../computability/halting-problem.md) with a clock attached. The next page adds the class of problems whose solutions can be checked in polynomial time and asks whether it differs from [P](p-and-np.md). Later pages study complete problems and polynomial space.
