---
id: theory-of-computation/computational-complexity/boolean-circuit-complexity
title: Boolean circuit complexity
summary: Measuring computation by the size and depth of circuits, and why most functions need huge ones.
prerequisites: [computer-architecture/digital-logic/boolean-algebra-and-logic-gates, theory-of-computation/computational-complexity/p-and-np, computer-architecture/digital-logic/combinational-circuits]
tags: [complexity, boolean-functions, circuits]
aliases: [complessità circuitale, complessità dei circuiti booleani, circuit complexity]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Separating Circuits: Switching Lemmas and Random Restrictions'
    author: Bruce Changlong Xu
    url: https://arxiv.org/abs/2109.13917
    license: CC-BY-4.0
    note: 'Introduction and Theorem 1.6: size and depth, Shannon''s counting bound, the 2^n/n upper bound, and parity not in constant depth and polynomial size.'
---

A Turing machine is one object that handles inputs of every length. A circuit is more modest: it has a fixed number of input wires, and answers one question about exactly that many bits. In exchange it is a plain, static thing, a network of gates, and we can count its parts. Circuit complexity asks how many gates a function needs, and how long the longest chain of gates must be. It offers a route to proving that problems are hard which looks more concrete than reasoning about machines. It also holds a striking contrast. A short count shows that almost all functions need enormous circuits, yet nobody has been able to prove this for any function that we can name in NP.

## Size and depth

Fix the gates AND and OR with two inputs and NOT with one. A **circuit** with inputs $x_1, \dots, x_n$ is a [combinational circuit](../../computer-architecture/digital-logic/combinational-circuits.md) of such gates: each gate takes its inputs from variables, the constants 0 and 1, or earlier gates, so there are no cycles, and one gate is named as the output. A gate's result may be used many times.

- The **size** is the number of gates. It stands for the hardware, or the total work.
- The **depth** is the largest number of gates on a path from an input to the output. It stands for the delay, or the time with unlimited parallel hardware.

The circuit complexity of a function $f : \{0,1\}^n \to \{0,1\}$ is the smallest size of a circuit that computes it. Another finite set of basic gates with few inputs changes sizes and depths by at most a constant factor, provided each set can express the gates of the other, since each gate can be replaced by a small fixed circuit.

A first lower bound is immediate. With gates of at most two inputs, an output at depth $d$ depends on at most $2^d$ variables, by induction on $d$. So a function that depends on all its $n$ variables needs depth at least $\log_2 n$. It also needs at least $n - 1$ two-input gates, because each such gate joins at most two separate pieces of the network into one.

## Worked example: parity

Parity is 1 when the number of ones among the inputs is odd. For two bits it is XOR, which our basis can write as

$$
x \oplus y = (x + y) \cdot \overline{x \cdot y},
$$

using one OR, two ANDs and one NOT: 4 gates, with depth 3 along the path AND, NOT, AND. For $x = y = 1$ the OR gives 1 and the NAND part gives 0, so the result is 0, as it should be.

For $n$ bits use $n - 1$ XOR blocks, that is, $4(n - 1)$ gates. The arrangement matters for depth, not for size. A chain that adds one bit at a time has depth $3(n-1)$. A balanced tree has $\lceil \log_2 n \rceil$ levels of blocks and depth $3 \lceil \log_2 n \rceil$.

| $n$ | gates | depth of the chain | depth of the tree |
|---|---|---|---|
| 4 | 12 | 9 | 6 |
| 64 | 252 | 189 | 18 |

![Left: one XOR block made of four gates, with the depth of each gate written beside it. Right: parity of four bits as a chain of three blocks and as a balanced tree of three blocks. Both use 12 gates, but the output is at depth 9 in the chain and 6 in the tree.](../../../figures/theory-of-computation/computational-complexity/parity-circuits.svg)

What if AND and OR gates may have any number of inputs? Then every function has a circuit of depth 3 at most: an OR of ANDs of variables and negated variables. But for parity this form is huge. An AND that leaves out some variable cannot be right: if it is 1 for some input, flipping the missing variable keeps it at 1 and changes the parity. So each AND mentions all $n$ variables and is 1 for one input only, and all $2^{n-1}$ odd inputs need their own. For $n = 4$ that is 8 terms, for $n = 64$ about $9.2 \times 10^{18}$. A celebrated theorem, not proved here, extends this from two layers of AND and OR to any constant number: circuits of constant depth and polynomial size, even with unlimited fan-in, cannot compute parity.

## Every function has a circuit

How large can the complexity be? Split on the last variable. With $f_0$ and $f_1$ for $f$ with $x_n$ set to 0 and to 1,

$$
f = (\overline{x_n} \cdot f_0) + (x_n \cdot f_1) .
$$

This costs two circuits for $n - 1$ variables and 4 more gates. If $S(n)$ is the largest complexity of a function of $n$ variables, then $S(n) \le 2 S(n-1) + 4$ and $S(1) \le 1$, since the functions of one variable are $0, 1, x$ and $\overline{x}$. By induction

$$
S(n) \le 5 \cdot 2^{n-1} - 4 :
$$

it holds for $n = 1$, and $2(5 \cdot 2^{n-2} - 4) + 4 = 5 \cdot 2^{n-1} - 4$. More careful constructions, not shown here, lower this to about $2^n / n$ for large $n$.

## Most functions need huge circuits

**Theorem.** For $n \ge 6$, fewer than a fraction $2^{-2^n/3}$ of the functions of $n$ variables have circuits with at most $2^n / (3n)$ gates.

*Proof.* Count circuits, and compare with the number of functions, which is $2^{2^n}$: one free bit for each of the $2^n$ rows of the truth table.

Consider functions with a circuit of at most $s$ gates. By adding useless gates we may assume exactly $s$, numbered so that the last is the output. Each gate has one of 3 types and takes two inputs, the second being ignored for NOT, from at most $s + n + 2$ sources: gates, variables and the two constants. So the number of circuits is at most

$$
\left( 3 (s + n + 2)^2 \right)^s .
$$

Let $s \le 2^n/(3n)$. For $n \ge 6$ we have $s + n + 2 \le 2^n / 4$. (At $n = 6$ this reads $3.6 + 8 \le 16$, and from there on the right side grows faster.) The base-2 logarithm of the count is then at most

$$
s \left( \log_2 3 + 2(n - 2) \right) < 2ns \le \tfrac{2}{3}\, 2^n .
$$

So these circuits compute fewer than $2^{(2/3) 2^n}$ functions, a fraction below $2^{-2^n/3}$ of all. $\square$

For $n = 20$, already $2^{20}/60 \approx 17\,476$ gates are too few for almost all functions. The gates can only be wired in about $s \log s$ bits' worth of ways, while an arbitrary function carries $2^n$ bits of information. The argument is due in this spirit to Claude Shannon. It is a pure existence proof: it says that hard functions are everywhere and points to none.

The exact count gives a slightly better number. The program finds the largest $s$ for which the bound on the number of circuits is still below the number of functions, so that some function needs more than $s$ gates, and compares it with the upper bound above.

```python
from math import log2

def too_few(n):
    low, high = 0, 2 ** n
    while high - low > 1:
        s = (low + high) // 2
        if s * (log2(3) + 2 * log2(s + n + 2)) < 2 ** n:
            low = s
        else:
            high = s
    return low

for n in (6, 10, 20):
    print(n, too_few(n), 5 * 2 ** (n - 1) - 4)
```
```output
6 6 156
10 71 2556
20 33160 2621436
```

## Circuit families and P

To compare circuits with machines we need one circuit $C_n$ for each input length, a **circuit family**. A language has polynomial-size circuits if some family with $|C_n| \le p(n)$, for a polynomial $p$, decides it. The class of these languages is called **P/poly**.

**P is contained in P/poly.** Let a one-tape Turing machine run in time $t(n)$. Write its history as a table whose rows are the moments and whose columns are the tape cells, each entry holding a symbol and perhaps the head with its state. An entry depends only on the three entries above it, as the head moves at most one cell. So a fixed small circuit, the same all over the table, computes the bits of one entry from the bits of three. There are $O(t(n)^2)$ entries, so the entire circuit has $O(t(n)^2)$ gates, a polynomial if $t$ is one. The same table is behind the proof that [satisfiability is NP-complete](np-completeness.md).

The converse fails, for a curious reason. Take the strings $1^n$ such that the $n$th Turing machine halts on empty input. This is undecidable. Yet for each $n$ there is a tiny circuit: the AND of all inputs if the machine halts, the constant 0 otherwise. The right circuit exists for each $n$, but no algorithm can produce it. A family is called **uniform** if a machine can construct $C_n$ from $n$ efficiently, say in polynomial time. Uniform families of polynomial size decide exactly the languages in P: build the circuit, then evaluate it gate by gate.

## The road to P and NP

If some problem in NP has no polynomial-size circuits, then it is not in P, and so [P differs from NP](p-and-np.md). A proof for circuits would even be stronger, since it would rule out a different clever program for each input length. This was a main hope behind the subject. Strong lower bounds are known for restricted circuits, such as those of constant depth. For unrestricted circuits, however, the best bounds proved for explicit functions in NP are only a small constant times $n$, very far from the exponential size that counting guarantees for most functions.

## Common mistakes

- Reading the counting theorem as a statement about a given problem. It says nothing about satisfiability or any other named function.
- Mixing up circuits and formulas. In a formula each gate's result is used once, so a formula can be much larger than a circuit.
- Forgetting the fan-in. Statements on constant depth are meaningful with unbounded fan-in; with two-input gates, constant depth sees only a constant number of inputs.
- Taking small circuits for proof of an efficient algorithm. Without uniformity they are not.

## Where this leads

Depth makes parallel time precise: problems with uniform circuits of polynomial size and depth a power of $\log n$ are those regarded as well suited to parallel computers. In hardware, the same two measures appear as the area and delay of [logic gates](../../computer-architecture/digital-logic/boolean-algebra-and-logic-gates.md).
