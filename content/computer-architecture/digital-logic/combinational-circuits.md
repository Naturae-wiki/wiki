---
id: computer-architecture/digital-logic/combinational-circuits
title: Combinational circuits
summary: "Circuits whose output depends only on the present input: multiplexers, decoders and minimisation with Karnaugh maps."
prerequisites: [computer-architecture/digital-logic/boolean-algebra-and-logic-gates]
tags: [computer-architecture, digital-logic, karnaugh-maps]
aliases: [circuiti combinatori, reti combinatorie, mappe di Karnaugh]
references:
  - title: "Karnaugh map"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Karnaugh_map
    license: CC-BY-SA-4.0
    note: Checked the Gray code order, the rules for groups, wrap-around, don't-care cells, and the redundant term that removes a hazard.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A combinational circuit is a network of gates that has no memory: once the inputs have been still for long enough, the outputs are determined by them, whatever happened before. A few such networks turn up in every processor. A multiplexer chooses one of several signals, and a decoder turns a binary number into the activation of one wire out of many. For functions without a ready-made block, a drawing called a Karnaugh map finds a short expression by eye.

## What makes a circuit combinational

Connect gates so that no path of wires leads from the output of a gate back to one of its own inputs. The gates can then be listed so that each one appears after all those that feed it. Going through the list, every output follows from values already known, so each output is a function of the inputs alone. A loop breaks this argument, and it is what [flip-flops](flip-flops-and-registers.md) use to remember.

The outputs need time to settle. The delay of the circuit is at most the largest sum of gate delays along a path from an input to an output, called the critical path. During that time an output may take wrong values, so a circuit that uses it must wait.

## Multiplexers

A multiplexer with $k$ select bits has $2^k$ data inputs and one output, which copies the data input whose number is written on the select bits. With one select bit $s$ and data $x_0$, $x_1$,

$$
y = \bar s\, x_0 + s\, x_1
$$

For $s = 0$ the second product is 0 and $y = x_0$; for $s = 1$ it is $y = x_1$. With two select bits the formula has four products, $y = \bar s_1 \bar s_0 x_0 + \bar s_1 s_0 x_1 + s_1 \bar s_0 x_2 + s_1 s_0 x_3$. The same block can be made from three small ones: two controlled by $s_0$ choose inside the pairs $(x_0, x_1)$ and $(x_2, x_3)$, and one controlled by $s_1$ chooses between their results. In general a tree of $2^k - 1$ two-way multiplexers does the job, with $k$ of them on each path from a data input.

A multiplexer is the hardware form of a conditional expression, with one difference from a program: both alternatives are computed, and one result is discarded. It can also compute any function of $k$ variables. Connect the variables to the select bits and the column of the truth table, as constants, to the data inputs: the multiplexer then looks the answer up. Programmable logic chips use small tables of this kind.

## Decoders

A decoder with $n$ inputs has $2^n$ outputs, and output $i$ is 1 exactly when the input, read in [binary](binary-and-hexadecimal-numbers.md), is $i$. Each output is therefore one minterm. For $n = 2$ the outputs are

$$
d_0 = \bar a_1 \bar a_0, \qquad d_1 = \bar a_1 a_0, \qquad d_2 = a_1 \bar a_0, \qquad d_3 = a_1 a_0
$$

For every input exactly one of them is 1. This is how a memory activates the single row named by an address. An extra enable input, multiplied into every output, allows all of them to be 0. A multiplexer contains a decoder: combine each $d_i$ with data input $x_i$ in an AND, and join the results in an OR. The size grows exponentially, since ten address bits already need 1024 outputs.

## Karnaugh maps

Two products that differ in one variable alone, with a bar in one and without it in the other, can be merged: $p\,x + p\,\bar x = p$. A Karnaugh map arranges the truth table so that such pairs are neighbours. The rows and columns are labelled 00, 01, 11, 10, an order called a Gray code, in which consecutive labels differ in one bit. The last label and the first also differ in one bit, so the left edge touches the right one and the top touches the bottom.

To minimise a function, mark the cells with value 1 and cover them by rectangles whose sides are 1, 2 or 4 cells long, wrapping around the edges if useful. A rectangle must contain no 0, should be as large as possible, and may overlap others. Each gives a product that keeps only the variables constant in the rectangle, with a bar if the constant is 0. Doubling the size removes one variable. The aim is to use as few rectangles as possible. Cells for inputs that cannot occur, or whose output is irrelevant, are **don't-cares**: they may be counted as 1 or 0, whichever helps.

**Worked example.** A decimal digit arrives as four bits $abcd$, with $a$ the most significant, and the output must be 1 when the digit is prime: 2, 3, 5 or 7. The codes 10 to 15 never occur, so they are don't-cares.

![Left, the map of the prime digit detector, with the cell number small in each corner and a dash for don't-cares. The solid rectangle is the product of b and d; the dashed one, the product of c and the complement of b, wraps from the bottom row to the top. Right, the simulated signals when b falls with c = d = 1: the output drops to 0 for one gate delay.](../../../figures/computer-architecture/digital-logic/karnaugh-map-and-hazard.svg)

The cells 5, 7, 13, 15 form a square in which $b = 1$ and $d = 1$, giving $bd$. The cells 2, 3, 10, 11 form a square across the top and bottom edges in which $b = 0$ and $c = 1$, giving $\bar b c$. So

$$
f = \bar b c + b d
$$

No sum of products is shorter. A single product covering both 2 (0010) and 5 (0101) could contain neither $b$, nor $c$, nor $d$, so it would also be 1 at 0, which is not prime; hence at least two products are needed. A product with one variable fails as well: $c$ includes 6, $b$ includes 4 and 6, $d$ includes 1 and 9, $a$ includes 8 and 9, and every barred variable includes 0. Without don't-cares the squares shrink to pairs and the result is $\bar a \bar b c + \bar a b d$, with two more variables.

The formula also turns out to be a multiplexer: $b$ selects $d$ when it is 1 and $c$ when it is 0. The program confirms both facts.

```python
def f(n):
    a, b, c, d = (n >> 3) & 1, (n >> 2) & 1, (n >> 1) & 1, n & 1
    value = (1 - b) & c | b & d
    assert value == (d if b else c)
    return value

print([n for n in range(10) if f(n)])
print([n for n in range(10, 16) if f(n)])
```

```output
[2, 3, 5, 7]
[10, 11, 13, 15]
```

The second line is the price of the don't-cares: if a code such as 10 does arrive, the circuit answers 1.

## Hazards

Suppose $c = d = 1$ and the digit changes from 7 to 3, so that only $b$ changes, from 1 to 0. The formula gives 1 before and after. In the circuit, $bd$ falls one gate delay after $b$, while $\bar b c$ must also wait for the inverter and rises one delay later, so for a moment both products are 0. The output shows a short false 0, called a static hazard or glitch.

On the map, cells 7 and 3 are adjacent and no rectangle contains both. Adding the column 3, 7, 15, 11, that is, the product $cd$, covers the step. The formula becomes $\bar b c + bd + cd$, which has the same truth table and keeps the output at 1, since $cd$ does not depend on $b$. In a design where registers read the output only after it has settled, glitches cost some energy but do no logical harm, and the extra product is usually omitted.

## Common mistakes

- **Labelling the map 00, 01, 10, 11.** In that order neighbouring cells may differ in two variables, and a rectangle no longer corresponds to a product.
- **Drawing groups of 3 or 6 cells.** A product of variables covers a number of cells that is a power of two.
- **Covering don't-cares for their own sake.** They need no cover; include one only when it enlarges a rectangle that covers a 1.
- **Relying on maps for large functions.** They work well up to four variables and with difficulty for five or six. Design programs use other algorithms, often approximate, because minimisation is hard in general.
- **Taking the shortest sum of products for the best circuit.** The map minimises expressions with two levels. Circuits with more levels may need fewer gates, as the factored majority function shows.

## Where it leads

The [previous page](boolean-algebra-and-logic-gates.md) gave the rules, and this one turns them into a method and a set of parts. The parts are assembled next into [adders and an arithmetic logic unit](adders-and-arithmetic-circuits.md), where a multiplexer chooses the operation. With registers added, combinational logic computes the next state of a machine from the present one.
