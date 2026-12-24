---
id: theory-of-computation/computability/primitive-recursive-and-recursive-functions
title: Primitive recursive and recursive functions
summary: Computable functions built from simple ones by composition, recursion and search.
prerequisites: [theory-of-computation/computability/church-turing-thesis, algorithms-and-data-structures/foundations/recursion]
tags: [computability, theory-of-computation, recursion]
aliases: [funzioni ricorsive primitive, funzioni ricorsive generali, mu-recursive functions]
references:
  - title: "Recursive functions: Primitive Recursion"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/recursive-functions/primitive-recursion.tex
    license: CC-BY-4.0
    note: Checked the schema of primitive recursion and the definitions of addition and multiplication.
  - title: "Recursive functions: Non-Primitive Recursive Functions"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/recursive-functions/non-pr-functions.tex
    license: CC-BY-4.0
    note: Checked the diagonal argument and the fast-growing sequence behind the Ackermann-Péter function.
  - title: "Recursive functions: The Normal Form Theorem"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/recursive-functions/normal-form.tex
    license: CC-BY-4.0
    note: Checked the statement of Kleene's normal form theorem and the single unbounded search.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Turing machines describe computation by a device that moves and writes. There is another way that mentions no device at all. Begin with a few functions on the natural numbers that nobody could doubt are computable, such as adding one. Then allow a few ways of building new functions from old ones, each of which clearly preserves computability. What can be built is computable by construction. The interesting question is whether we get everything. With the most natural tools, composition and recursion on a counter, the answer is no, although nearly every function met in practice is there. One more tool, search without a limit, closes the gap exactly, at a price: some of the resulting functions are undefined at some arguments.

All functions here take natural numbers $0, 1, 2, \dots$ and return natural numbers.

## The primitive recursive functions

The **basic functions** are the constant $0$, the successor $S(x) = x + 1$, and the projections $P^n_i(x_1, \dots, x_n) = x_i$. There are two building rules.

**Composition.** From $h$ with $k$ arguments and $g_1, \dots, g_k$ with $n$ arguments each, form

$$
f(\vec x) = h(g_1(\vec x), \dots, g_k(\vec x)) .
$$

**Primitive recursion.** From $g$ with $n$ arguments and $h$ with $n + 2$ arguments, form the function $f$ with

$$
f(\vec x, 0) = g(\vec x), \qquad f(\vec x, y + 1) = h(\vec x, y, f(\vec x, y)) .
$$

The **primitive recursive** functions are those obtained from the basic ones by finitely many uses of the two rules.

Each is **total**, that is, defined for all arguments. The basic functions are. Composition of total functions is total. And if $g$ and $h$ are total, then $f(\vec x, y)$ is defined for all $y$ by induction on $y$. The same argument shows that they are computable: a recursion on $y$ is a loop whose number of turns is known when the loop begins. In programming terms, these are the functions computed by nested `for` loops with bounds fixed on entry, with no `while`.

## Building arithmetic

Addition repeats the successor, multiplication repeats addition, and powers repeat multiplication:

$$
\begin{aligned}
x + 0 &= x, & x + (y+1) &= S(x + y),\\
x \cdot 0 &= 0, & x \cdot (y+1) &= x \cdot y + x,\\
x^0 &= 1, & x^{y+1} &= x^y \cdot x .
\end{aligned}
$$

To fit the scheme exactly, addition uses $g = P^1_1$ and $h(x, y, z) = S(z)$, where $z$ stands for the previous value. For $2 \cdot 3$ the values are $2 \cdot 0 = 0$, then $0 + 2 = 2$, then $2 + 2 = 4$, then $4 + 2 = 6$.

Subtraction needs care, because the result must be a natural number and we may only count upwards. First the predecessor: $\mathrm{pred}(0) = 0$ and $\mathrm{pred}(y + 1) = y$. This is a primitive recursion whose $h$ ignores the previous value and returns the counter. Then **truncated subtraction** is $x \mathbin{\dot{-}} 0 = x$ and $x \mathbin{\dot{-}} (y + 1) = \mathrm{pred}(x \mathbin{\dot{-}} y)$. It gives $5 \mathbin{\dot{-}} 2 = 3$ and $2 \mathbin{\dot{-}} 5 = 0$.

Decisions follow. The function $1 \mathbin{\dot{-}} x$ is 1 at zero and 0 elsewhere, so it tests for zero. As $(x \mathbin{\dot{-}} y) + (y \mathbin{\dot{-}} x)$ vanishes exactly when $x = y$, equality can be tested too. A definition by cases is a sum of products with such tests. In this way division, remainders, primality, and the coding of a finite list as one number all turn out to be primitive recursive.

The rules translate directly into functions that return functions.

```python
S = lambda x: x + 1
P = lambda i: lambda *xs: xs[i - 1]
comp = lambda h, *gs: lambda *xs: h(*[g(*xs) for g in gs])

def primrec(g, h):
    def f(*args):
        *xs, n = args
        value = g(*xs)
        for y in range(n):
            value = h(*xs, y, value)
        return value
    return f

zero = lambda *xs: 0
add = primrec(P(1), comp(S, P(3)))
mul = primrec(zero, comp(add, P(3), P(1)))
power = primrec(comp(S, zero), comp(mul, P(3), P(1)))
pred = primrec(zero, P(1))
monus = primrec(P(1), comp(pred, P(3)))
print(add(2, 3), mul(2, 3), power(2, 10), monus(5, 2), monus(2, 5))
```
```output
5 6 1024 3 0
```

## A computable function that is missing

**Theorem.** There is a total computable function that is not primitive recursive.

*Proof.* Each primitive recursive function has a finite description saying which rules were applied to what. The descriptions can be listed mechanically, and it can be checked that each one is well formed. So we can list all the primitive recursive functions of one argument, $f_0, f_1, f_2, \dots$, in such a way that $f_i(x)$ can be computed from $i$ and $x$: find the $i$th description and carry it out. Define

$$
d(x) = f_x(x) + 1 .
$$

This is total, since each $f_x$ is, and computable. If it were primitive recursive it would be $f_i$ for some $i$, and then $f_i(i) = d(i) = f_i(i) + 1$, a contradiction. $\square$

The argument applies to any mechanical list of total computable functions of one argument. No such list can contain them all, so no programming language in which each program is guaranteed to stop can express every total computable function.

A concrete example is the **Ackermann-Péter function**

$$
A(0, n) = n + 1, \quad A(m+1, 0) = A(m, 1), \quad A(m+1, n+1) = A(m, A(m+1, n)) .
$$

It is total, by induction on $m$ and, for fixed $m$, on $n$. For each fixed $m$ the function $n \mapsto A(m, n)$ is primitive recursive: $A(1, n) = n + 2$, $A(2, n) = 2n + 3$, $A(3, n) = 2^{n+3} - 3$. But each new row iterates the one before, and it can be proved that every primitive recursive function of one argument is eventually overtaken by $A(n, n)$. In terms of loops, a program has some fixed depth of nesting, while $A$ needs greater depth as $m$ grows.

## Search without a limit

The missing tool is **minimisation**, also called the $\mu$ operator. From $f$ with $n + 1$ arguments form

$$
\mu y\, [f(\vec x, y) = 0],
$$

the least $y$ such that $f(\vec x, y) = 0$ and $f(\vec x, 0), \dots, f(\vec x, y - 1)$ are all defined and non-zero. If there is no such $y$, the result is undefined. This is a `while` loop: try $0, 1, 2, \dots$ until a zero appears.

The functions obtained from the basic ones by composition, primitive recursion and minimisation are the **partial recursive** functions. Those that happen to be total are called **recursive**. For example, $\mu y\,[\,x \mathbin{\dot{-}} y^2 = 0\,]$ is the least $y$ with $y^2 \ge x$, the square root rounded up. For $x = 10$ the values of $10 \mathbin{\dot{-}} y^2$ are $10, 9, 6, 1, 0$, so the answer is 4. In contrast, $\mu y\,[\,(x \mathbin{\dot{-}} y^2) + (y^2 \mathbin{\dot{-}} x) = 0\,]$ is $\sqrt{x}$ when $x$ is a perfect square and undefined otherwise.

If $f$ is primitive recursive and a bound on the search is known in advance and is itself primitive recursive, minimisation gives nothing new, since a loop of fixed length can do the search. The first example is of this kind, because $y \le x$ always holds there. It is the absence of a bound that gives new functions.

## Why this is exactly computability

**Theorem.** A partial function is partial recursive if and only if a Turing machine computes it.

In one direction, a machine can carry out each building rule; the last one may loop for ever, as it should. In the other direction, code a configuration of the machine (tape, state and head position) as a number. One step of the machine changes a small part of the configuration, and the corresponding function on codes is primitive recursive. Iterating it for $t$ steps is a primitive recursion on $t$. The unlimited part is only to find when the machine stops: $\mu t\,[\text{the machine has halted after } t \text{ steps}]$. A last primitive recursive function reads the output from the final configuration.

The proof gives more than was asked. This is **Kleene's normal form**: there are a primitive recursive function $U$ and a primitive recursive test $T$ such that each partial recursive function of one argument is $U(\mu s\, [T(e, x, s)])$ for some number $e$. A single unbounded search is enough, whatever the program.

![Left: the computation of 2 times 3 by primitive recursion, a loop whose three turns are known in advance. Right: the nested classes, from primitive recursive through total recursive to partial recursive functions, with an example that belongs to each but not to the one inside it.](../../../figures/theory-of-computation/computability/recursive-function-classes.svg)

## Common mistakes

- Calling a function not primitive recursive because one definition of it uses another kind of recursion. The Fibonacci numbers refer to two earlier values, but they are primitive recursive: carry the pair of the last two values, coded as one number.
- Thinking that primitive recursive means fast. Towers of powers of any fixed height are primitive recursive.
- Thinking that the total functions can be picked out of a list of programs. Deciding whether a program halts on all inputs is impossible, a consequence of the [halting problem](halting-problem.md).

## Where this leads

The agreement between this definition and [Turing machines](turing-machines.md) is among the evidence for the [Church-Turing thesis](church-turing-thesis.md), as is the [lambda calculus](lambda-calculus.md). Primitive recursive functions also serve in [Gödel's incompleteness theorems](../../discrete-mathematics/logic-and-proof/godel-incompleteness-theorems.md), where checking a proof is shown to be a primitive recursive test on code numbers.
