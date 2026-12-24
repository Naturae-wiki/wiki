---
id: theory-of-computation/computability/church-turing-thesis
title: Church-Turing thesis
summary: The claim that every effective procedure can be carried out by a Turing machine, and the evidence for it.
prerequisites: [theory-of-computation/computability/turing-machines]
tags: [computability, models-of-computation, theory-of-computation]
aliases: [tesi di Church-Turing, tesi di Church]
references:
  - title: "Open Logic Text: The Church-Turing Thesis"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/machines-computations/church-turing-thesis.tex
    license: CC-BY-4.0
    note: Checked the statement of the thesis, the evidence from equivalent models and its two uses in arguments.
  - title: "Open Logic Text: Non-Primitive Recursive Functions"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/recursive-functions/non-pr-functions.tex
    license: CC-BY-4.0
    note: Checked the diagonal argument that gives a computable function outside the primitive recursive ones.
  - title: "Open Logic Text: Lambda Calculus, Overview"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/lambda-calculus/introduction/overview.tex
    license: CC-BY-4.0
    note: Checked the origin of the lambda calculus and its equivalence with Turing machines and partial recursive functions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

People followed recipes for calculating long before there were machines to do it. Long division is one: a clerk with paper and a pencil, who knows the rules and nothing about why they work, gets the right quotient. We recognise such a recipe when we see one, but "a method that can be followed mechanically" is a phrase of ordinary language, not a definition. As long as it stays vague, one can show that a method exists, by giving it, but it is hard to see how to prove that none exists. The Church-Turing thesis closes the gap. It says that the vague notion and the precise notion of a [Turing machine](turing-machines.md) pick out the same functions.

## What an effective procedure is

An **effective procedure** for computing a function on strings or whole numbers is usually described by these conditions.

- It is a finite list of exact instructions.
- Each step can be carried out by a person with paper and pencil, without insight or luck.
- When the function has a value for the input, the procedure ends after finitely many steps and gives it.
- No limit is fixed in advance on the time or the paper.

The last point is an idealisation: a procedure that needs more steps than anyone will ever perform is still effective.

A function is **effectively computable** if some effective procedure computes it, and **Turing computable** if some Turing machine computes it.

> **Church-Turing thesis.** Every effectively computable function is Turing computable.

The converse is not in doubt: a person can follow the table of a Turing machine step by step, writing the tape on paper. So the thesis amounts to saying that the two classes are equal.

## Why it is a thesis and not a theorem

A theorem relates notions that have been defined. Here one side, Turing computability, is defined, and the other is an informal idea that existed before any definition. No proof in the usual mathematical sense can start from it.

This does not make the thesis arbitrary. It could be refuted, by producing a procedure that everybody accepts as mechanical together with a proof that no Turing machine computes the same function. Nobody has done this. What supports the thesis is an analysis, a coincidence and a long experience.

## The analysis: what a clerk can do

Turing introduced his machines in 1936 by asking what a person who computes actually does. The argument, in outline, runs as follows. The person writes symbols from a finite stock, since symbols that differed by arbitrarily little could not be told apart. At any moment only a bounded piece of paper is in view, and attention moves by a bounded distance to another piece. What the person has in mind is one of finitely many situations; if more must be remembered, it can be written down. The next action depends on what is seen and on the situation in mind.

Each of these bounds becomes a feature of the machine: a finite alphabet, a head that sees one cell and moves by one cell, a finite set of states, a transition function. The analysis is powerful because it starts from the limits of the person who computes, not from a list of known methods. It is not a proof, because one may question whether the limits have been described correctly.

## The coincidence: every model gives the same class

Several precise definitions were proposed for quite different reasons, and each was proved to give the same functions.

| Model | A computation is | Basic operations |
|---|---|---|
| Turing machine | a run on a tape | read, write, move |
| Lambda calculus | a simplification of an expression | substitute an argument into a function |
| Partial recursive functions | a definition by equations | successor, composition, recursion, unbounded search |
| Register machine | a run of a program | add 1, subtract 1, test for zero |

The [lambda calculus](lambda-calculus.md) was not even designed as a model of computation; Alonzo Church created it in the early 1930s as a foundation for logic. The equivalences, unlike the thesis, are theorems.

## A proof of one equivalence: registers on a tape

A **register machine** has a fixed number of registers, each holding a whole number $\ge 0$ of any size. A program is a numbered list of instructions of two kinds: "add 1 to $r_k$ and go to $n$", and "if $r_k = 0$ go to $z$, otherwise subtract 1 from $r_k$ and go to $n$". This program adds $r_2$ to $r_1$:

| number | instruction |
|---|---|
| 0 | if $r_2 = 0$ go to 2, otherwise subtract 1 from $r_2$ and go to 1 |
| 1 | add 1 to $r_1$ and go to 0 |
| 2 | halt |

**Claim.** Every register program can be carried out by a Turing machine.

*Construction.* Write a marker \$ on the tape, then each register as that many strokes followed by #. With $r_1 = 1$ and $r_2 = 2$ the tape is `$1#11#`. The number of the current instruction belongs to a finite set, so it is kept in the state. To add 1 to $r_k$, the machine moves right to the $k$-th #, writes a stroke over it, and carries the # one cell to the right. There it picks up what it finds, puts down what it carries, and goes on in this way until it reaches a blank. The state must remember only one carried symbol. To subtract 1 it first looks at the first cell of the register. If that is #, the register is zero, and the machine returns to \$ and changes to instruction $z$. Otherwise it goes to the first blank and shifts everything back by one cell from the right-hand end, stopping when the last stroke of $r_k$ has been overwritten. Then it returns to \$.

*Why it works.* Whenever the head is back on \$, the tape is the code of the registers and the state holds the number of the next instruction. This is true at the start, and each case above preserves it. So the machine follows the program instruction by instruction, and halts exactly when the program does. $\blacksquare$

![The tape of the Turing machine each time its head returns to the left marker, for the program that adds r2 to r1, started with 1 and 2. The last column gives the number of Turing machine steps since the row above; the total is 54.](../../../figures/theory-of-computation/computability/registers-on-tape.svg)

*Check.* Subtracting from `$1#11#`, which has 6 cells, takes the head 6 steps right to the blank and 6 steps back: 12, as in the figure. Adding on 5 cells takes $5 + 5 = 10$. Five instructions cost 54 steps in all; the simulation is slower, but the result, 3, is the same.

In the other direction, two whole numbers can hold the tape to the left and to the right of a head, as numerals in some base, and arithmetic on registers can imitate a move. So neither model is stronger than the other.

## A test that weaker proposals fail

Not every reasonable proposal survives. Suppose a formalism has programs that always halt, and that its programs can be listed effectively, $P_0, P_1, P_2, \dots$, with an effective way to run any one of them on any input. Define

$$
h(n) = P_n(n) + 1 .
$$

This $h$ is effectively computable: find the $n$-th program, run it on $n$, wait for the end, add 1. But $h$ differs from the function of each $P_n$ at the argument $n$, so no program of the formalism computes it. The primitive recursive functions, built with recursion but without unbounded search, fail in this way.

Why do Turing machines not fail too? They can be listed effectively, but they need not halt. If the $n$-th machine never halts on $n$, then waiting for $P_n(n)$ never ends and $h(n)$ is undefined, so there is no contradiction even if $h$ is computed by a machine in the list. The possibility of running for ever is the price of capturing every effective procedure.

## Using the thesis

The thesis has two uses. The first is a convenience: after describing an algorithm in words, one concludes that a Turing machine exists, without writing its table. Here the thesis can be avoided, by doing the work. The second use is essential. Suppose it is proved that no Turing machine solves a problem, such as the [halting problem](halting-problem.md). The theorem speaks of Turing machines only. The conclusion that no method whatever will solve it needs the thesis.

## Common mistakes

- **Reading it as a claim about speed.** The thesis says what can be computed, not how fast. The stronger claim that any realistic computer can be simulated by a Turing machine with only polynomial slowdown is a separate one, and quantum computers are a serious reason to doubt it. They do not threaten the thesis itself, since an ordinary computer can simulate them, slowly.
- **Reading it as a claim about physics or minds.** The thesis is about procedures that a person could follow. Whether every physical process, or human thought, can be simulated by a Turing machine is a further question.
- **Counting confirmations as a proof.** The equivalence of a hundred models would show that they agree with one another, not that they agree with the informal idea.

## Where this leads

The thesis lets the rest of computability theory speak of algorithms and mean Turing machines. It can replace the long table of the [universal machine](universal-turing-machine.md) by a short description, and it gives undecidability results their meaning. The version with polynomial slowdown is part of the motivation for the class [P](../computational-complexity/p-and-np.md).
