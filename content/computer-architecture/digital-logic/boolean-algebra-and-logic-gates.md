---
id: computer-architecture/digital-logic/boolean-algebra-and-logic-gates
title: Boolean algebra and logic gates
summary: The algebra of two values, the gates that compute it and the simplification of expressions.
prerequisites: [discrete-mathematics/logic-and-proof/propositional-logic, computer-architecture/digital-logic/binary-and-hexadecimal-numbers]
tags: [computer-architecture, digital-logic, boolean-algebra]
aliases: [algebra di Boole, porte logiche]
references:
  - title: "Logic gate"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Logic_gate
    license: CC-BY-SA-4.0
    note: Checked the functions of the gates, the NAND constructions of NOT, AND, OR and XOR, the De Morgan equivalents and propagation delay.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A wire in a digital circuit is read as one of two values, 0 or 1, by calling low voltages 0 and high voltages 1. A gate is a small circuit whose output is a fixed function of its inputs. Boolean algebra is the arithmetic of these two values: it lets us describe a circuit by an expression, transform the expression by rules, and obtain another circuit that does the same job with fewer or different gates. The laws are those of [propositional logic](../../discrete-mathematics/logic-and-proof/propositional-logic.md), written so that they look like algebra.

## Operations and gates

The three basic operations on values in $\{0, 1\}$ are the product $ab$ (AND, 1 when both are 1), the sum $a + b$ (OR, 1 when at least one is 1) and the complement $\bar a$ (NOT, which exchanges 0 and 1). The sum is not ordinary addition, since $1 + 1 = 1$. The product is done before the sum, and a bar over an expression acts on the whole of it.

Four more functions of two variables have gates of their own. NAND is $\overline{ab}$, NOR is $\overline{a + b}$, XOR is $a \oplus b = a\bar b + \bar a b$, which is 1 when the inputs differ, and XNOR is the complement of XOR.

| $a$ | $b$ | $ab$ | $a+b$ | $\overline{ab}$ | $\overline{a+b}$ | $a \oplus b$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

A truth table with $n$ inputs has $2^n$ rows, and each row can hold 0 or 1, so there are $2^{2^n}$ different functions: 16 for two inputs and 256 for three.

## The laws

Products and sums are commutative and associative, as in ordinary algebra. The other laws come in pairs, obtained from each other by exchanging sum with product and 0 with 1; this symmetry is called duality.

| law | for the sum | for the product |
|---|---|---|
| identity | $a + 0 = a$ | $a \cdot 1 = a$ |
| domination | $a + 1 = 1$ | $a \cdot 0 = 0$ |
| idempotence | $a + a = a$ | $aa = a$ |
| complement | $a + \bar a = 1$ | $a \bar a = 0$ |
| distributivity | $a(b + c) = ab + ac$ | $a + bc = (a + b)(a + c)$ |
| absorption | $a + ab = a$ | $a(a + b) = a$ |
| De Morgan | $\overline{a + b} = \bar a\,\bar b$ | $\overline{ab} = \bar a + \bar b$ |

Since each variable has two values, a law can be proved by checking every row of a table. De Morgan's first law, for instance, holds because $\overline{a + b}$ is 1 in the single row where both inputs are 0, and $\bar a\,\bar b$ is 1 in that same row and no other. Laws can also be derived from others: absorption follows from $a + ab = a \cdot 1 + ab = a(1 + b) = a \cdot 1 = a$.

There is no cancellation. From $a + b = a + c$ it does not follow that $b = c$: with $a = 1$ both sides are 1 whatever $b$ and $c$ are.

## Every truth table is an expression

Take any truth table. For each row where the output is 1, write the product of all the variables, with a bar on those that are 0 in that row. This product, called a **minterm**, is 1 in its own row and 0 in every other, because any other row differs in at least one variable and makes that factor 0. The sum of the chosen minterms is 1 exactly in the rows where the output should be 1. If no row has output 1, the function is the constant 0.

So AND, OR and NOT suffice for every function. NAND alone suffices as well, because it can build the three of them:

$$
\bar a = \overline{aa}, \qquad ab = \overline{\overline{ab}}, \qquad a + b = \overline{\bar a\,\bar b}
$$

The last identity is De Morgan's law with a bar on both sides. By duality NOR alone is enough too. This matters in practice: in common CMOS circuits NAND and NOR are the simplest gates with two inputs, built from four transistors each, and an AND gate is usually a NAND followed by an inverter.

## Worked example: a majority vote

Three sensors $a$, $b$, $c$ vote, and the output $m$ must be 1 when at least two of them are 1. The output is 1 in the rows 011, 101, 110 and 111, so

$$
m = \bar a b c + a \bar b c + a b \bar c + a b c
$$

By idempotence the last term may be written three times, once for each of the others. Then the terms combine in pairs:

$$
\begin{aligned}
m &= (\bar a b c + a b c) + (a \bar b c + a b c) + (a b \bar c + a b c) \\
  &= bc(\bar a + a) + ac(\bar b + b) + ab(\bar c + c) \\
  &= bc + ac + ab
\end{aligned}
$$

With gates of two inputs, the first form needs 3 inverters, 8 ANDs and 3 ORs, 14 gates in all. The second needs 3 ANDs and 2 ORs, 5 gates. Factoring gives $m = ab + c(a + b)$, with 4 gates.

Complementing twice and applying De Morgan's law to the outer sum gives a form with NAND gates only:

$$
m = \overline{\overline{ab}\cdot\overline{ac}\cdot\overline{bc}}
$$

In general, a sum of products becomes a network of NANDs by replacing each AND and the final OR with a NAND, provided each product has at least two factors. A single-variable term must be complemented first.

![The majority circuit for the inputs a = 1, b = 0, c = 1, with the value on every wire. Left, three AND gates and one OR gate. Right, the same shape with NAND gates only: the wires in the middle carry the opposite values and the output is the same.](../../../figures/computer-architecture/digital-logic/majority-gates.svg)

The four forms can be compared on all eight inputs.

```python
from itertools import product

def nand(*xs):
    return 1 - min(xs)

ok = True
for a, b, c in product((0, 1), repeat=3):
    m = int(a + b + c >= 2)
    minterms = (1-a) & b & c | a & (1-b) & c | a & b & (1-c) | a & b & c
    short = a & b | a & c | b & c
    factored = a & b | c & (a | b)
    nands = nand(nand(a, b), nand(a, c), nand(b, c))
    ok &= m == minterms == short == factored == nands
print(ok)
```

```output
True
```

## Physical gates

A real gate needs time. Its **propagation delay** is the interval between a change of an input and the corresponding change of the output. In a chain the delays add up, so the slowest path from an input to an output limits the speed of the circuit, and the number of gates alone does not tell how fast it is: the factored form $ab + c(a + b)$ has 4 gates, but its longest path goes through three of them, while $ab + ac + bc$ with a three-input OR also has 4 gates and every path goes through two. A gate output can also drive only a limited number of inputs before it becomes too slow; that number is its fan-out.

The two voltage ranges have a gap between them, and each gate restores its output to a clean low or high level. Small disturbances on a wire are therefore removed instead of accumulating, which is the practical reason for computing with two values.

## Common mistakes

- **Distributing the bar.** $\overline{ab}$ is not $\bar a\,\bar b$. For $a = 0$, $b = 1$ the first is 1 and the second is 0. The bar distributes only if the operation changes too.
- **Reading $+$ as XOR.** They differ when both inputs are 1. The sum of two bits in an adder uses XOR, and its carry uses AND.
- **Treating NAND as associative.** $\overline{\overline{ab}\,c}$ and $\overline{a\,\overline{bc}}$ are different functions, as $a = 0$, $b = 0$, $c = 1$ shows: the first is 0 and the second is 1. A NAND with three inputs is $\overline{abc}$, not two NANDs in a row.
- **Stopping at the first simplification.** The rules do not say in which order to use them, and one may reach an expression that no single step shortens although a shorter one exists.

## Where it leads

The last difficulty has a graphical remedy, the Karnaugh map, treated in [combinational circuits](combinational-circuits.md) with the standard blocks built from gates. The majority function returns in [adders](adders-and-arithmetic-circuits.md), where it computes the carry. Gates connected in a loop can remember a value, which is the starting point of [flip-flops and registers](flip-flops-and-registers.md).
