---
id: theory-of-computation/computability/halting-problem
title: Halting problem
summary: No program can decide, for every program and input, whether it stops, proved by self-reference.
prerequisites: [theory-of-computation/computability/universal-turing-machine, discrete-mathematics/logic-and-proof/cardinality-and-countability]
tags: [computability, undecidability, self-reference]
aliases: [problema della fermata, problema dell'arresto, undecidability of halting]
references:
  - title: "Open Logic Text: The halting problem (Turing machines)"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/undecidability/halting-problem.tex
    license: CC-BY-4.0
    note: Checked the statement, the reduction to a machine applied to its own index, and the two cases of the contradiction.
  - title: "Open Logic Text: Computably enumerable sets not closed under complement"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/computability-theory/complement-ce.tex
    license: CC-BY-4.0
    note: Checked that a set is decidable exactly when it and its complement are recognisable.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program that is still running after an hour may be about to finish, or it may be in an infinite loop. It would be useful to have a tool that reads the program and its input and tells you which. The tool would have to answer correctly for every program, and it would have to answer in finite time. Such a tool cannot exist. The reason is not that programs are long or computers slow: from any candidate tool one can build a short program about which that tool is wrong.

## Statement

Fix a way of writing [Turing machines](turing-machines.md) as finite strings, as in the construction of the [universal machine](universal-turing-machine.md), and let $\langle M, w\rangle$ be the string that describes the machine $M$ together with an input $w$. The halting problem is the language

$$
\mathrm{HALT} = \{\langle M, w\rangle : M \text{ halts when started on } w\} .
$$

A machine **decides** this language if it halts on every input, accepting the strings in the language and rejecting the others.

**Theorem.** No Turing machine decides $\mathrm{HALT}$.

By the [Church-Turing thesis](church-turing-thesis.md) the same holds for any algorithm in any programming language, on the understanding that programs may use as much memory as they need.

## Proof by self-reference

Suppose a machine $H$ decides $\mathrm{HALT}$. Build a machine $D$ that takes the description $\langle M\rangle$ of a machine as its input and works as follows.

1. Run $H$ on $\langle M, \langle M\rangle\rangle$, which asks whether $M$ halts when it is given its own description.
2. If $H$ accepts, enter an infinite loop. If $H$ rejects, halt.

Step 1 always ends, because $H$ is a decider. So $D$ is a legitimate machine: it copies its input, runs a table that we assumed to exist, and then branches. For every machine $M$,

$$
D \text{ halts on } \langle M\rangle \iff M \text{ does not halt on } \langle M\rangle .
$$

But $D$ is itself a machine and has a description. Taking $M = D$ gives

$$
D \text{ halts on } \langle D\rangle \iff D \text{ does not halt on } \langle D\rangle ,
$$

which is impossible. The one thing we assumed was the existence of $H$, so $H$ does not exist. $\square$

Feeding a program its own text is not a trick that breaks any rule. A compiler can compile its own source code, and a word counter can count the words of its own listing. A description is a string, and a machine accepts any string as input.

## The same proof as a diagonal

The argument is the one used for [uncountable sets](../../discrete-mathematics/logic-and-proof/cardinality-and-countability.md). Machines are finite strings, so they can be listed as $M_0, M_1, M_2, \dots$ Make a table with a row for each machine and a column for each description, and write in cell $(i, j)$ whether $M_i$ stops on $\langle M_j\rangle$. The machine $D$ does the opposite of the diagonal: it differs from $M_0$ in column 0, from $M_1$ in column 1, and so on. Hence $D$ is not in the list, although the list contains every machine.

![Six small programs, numbered 0 to 5, and what each does on the inputs 0 to 5. The thick diagonal cells tell what program i does on input i. The row D below reverses them, so it differs from every program of the list in at least one column.](../../../figures/theory-of-computation/computability/halting-diagonal.svg)

The figure shows this with six programs that act on a number $n$, where the number $j$ plays the part of the description of program $j$. Check one entry: program 4 on input 4 changes $n$ to $3$, then back to $4$, for ever. On input 5 it changes $n$ to $2$ and stops. The diagonal reads stops, loops, stops, stops, loops, stops, and $D$ reverses each word.

Counting alone already shows that some yes or no questions about strings are undecidable, since there are uncountably many languages and only countably many machines. The diagonal argument does more, because it names one, and one that programmers care about.

## Defeating a particular candidate

The proof is constructive: given the code of a claimed decider, it hands you a program on which the claim fails. Take a naive candidate that answers "loops" whenever the text contains `while True`.

```python
def says_halts(source, data):
    return "while True" not in source

D = '''
def d(source):
    if says_halts(source, source):
        while True:
            pass
    return "stopped"
'''
exec(D)
print("prediction for d on its own text:", says_halts(D, D))
print("what happens:", d(D))
```

```output
prediction for d on its own text: False
what happens: stopped
```

The candidate predicts that `d` does not halt on its own text, and because of that very prediction `d` returns at once. (To be fully self-contained, the text `D` should include the body of `says_halts`; the result is the same.) If the candidate had answered `True`, then `d` would have looped, and again the answer would be wrong. A cleverer candidate changes the text of `d` and the prediction, not the outcome. A third possibility is that `says_halts` never returns on this input. Then `d` does not halt either, and the candidate is not a decider, since it failed to answer.

## Half of the problem is solvable

$\mathrm{HALT}$ is **recognisable**: some machine accepts exactly its members. On $\langle M, w\rangle$, simulate $M$ on $w$ with the universal machine and accept if the simulation halts. For pairs outside $\mathrm{HALT}$ this recogniser runs for ever, so a "yes" always arrives eventually and a "no" never does.

The complement of $\mathrm{HALT}$ is not even recognisable. Suppose machines $R$ and $R'$ recognised $\mathrm{HALT}$ and its complement. Given a string, run both in alternation, one step of each at a time. The string belongs to one of the two languages, so one of the machines accepts after finitely many steps, and which one it is tells the answer. This would decide $\mathrm{HALT}$. The alternation matters: running $R$ to the end first could take for ever.

The argument uses nothing special about halting. It shows that a language is decidable whenever both it and its complement are recognisable.

## What the theorem does not say

**A bound on time makes the question decidable.** "Does $M$ halt on $w$ within $t$ steps?" is settled by simulating $t$ steps. What is missing in general is a computable bound: if some algorithm could compute from $\langle M, w\rangle$ a number of steps after which a machine still running will never halt, simulating for that long would decide $\mathrm{HALT}$. So no such algorithm exists.

**A bound on memory does too.** A deterministic program whose whole state fits in $k$ bits has at most $2^k$ states. If it runs for $2^k$ steps without halting, it has passed through $2^k + 1$ states counting the first, so one has repeated and it will cycle for ever. A real computer is such a system, but with $k$ in the billions the bound is of no practical use. For $k = 10$ it is $1024$ steps, and one can simply wait.

**Particular programs can be analysed.** Many programs are provably terminating, for instance by exhibiting a natural number that decreases at each iteration. The theorem denies a single method that handles all programs. A tool may correctly answer "halts", "loops" or "don't know", and some programs will always receive the third answer.

**One fixed pair is trivially decidable.** For a single $M$ and $w$, one of the two programs "print yes" and "print no" is correct, even if nobody knows which. Undecidability is a property of an infinite family of questions.

## Consequences

Some famous questions are halting questions. Goldbach's conjecture says that every even number greater than 2 is a sum of two primes. A program that tries $4, 6, 8, \dots$ and stops at the first counterexample halts exactly when the conjecture is false. A decider for halting would resolve it without any number theory, as it would every conjecture whose counterexamples can be recognised by a mechanical check.

## Common mistakes

- **"We cannot tell whether any program halts."** We often can. What fails is one algorithm for all of them.
- **"Run it and see."** This confirms halting and can never confirm looping.
- **"Humans can do it, so the theorem is about machines."** Nobody has a method that settles every case either; the Goldbach program is a short one whose behaviour is, as far as is known, an open question.
- **Making $D$ simulate $M$.** Then $D$ might never reach its second step. The proof needs $H$ to answer in finite time.

## Where this leads

The proof builds on the fact that machines can read descriptions of machines, and on the diagonal method. The next step is to transfer the impossibility: if a solution to problem $B$ would give a solution to the halting problem, then $B$ is undecidable too. That technique, reduction, leads to Rice's theorem on properties of programs. The [lambda calculus](lambda-calculus.md) has its own version, where the undecidable question is whether a term can be simplified to a final form.
