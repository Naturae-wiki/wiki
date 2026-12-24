---
id: theory-of-computation/computability/reductions-and-undecidability
title: Reductions and undecidability
summary: Transferring impossibility from one problem to another, up to Rice's theorem on properties of programs.
prerequisites: [theory-of-computation/computability/halting-problem]
tags: [computability, undecidability, reductions]
aliases: [riduzioni e indecidibilità, teorema di Rice, "riducibilità molti-a-uno"]
references:
  - title: "Open Logic Text: Properties of reducibility"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/computability-theory/prop-reduce.tex
    license: CC-BY-4.0
    note: Checked that many-one reductions compose and carry computable and computably enumerable sets back from B to A.
  - title: "Open Logic Text: Rice's theorem"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/computability/computability-theory/rice-theorem.tex
    license: CC-BY-4.0
    note: Checked the statement, the proof from the halting problem and the contrast between programs and what they compute.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [halting problem](halting-problem.md) was proved undecidable by a delicate argument in which a machine is applied to itself. It would be tiresome to invent such an argument for every new problem, and it is not necessary. Suppose we can show that a tool for problem $B$, if somebody sold us one, could be used to solve the halting problem. Then no such tool exists. The work consists in writing a translator from questions about halting to questions about $B$. A translator of this kind is called a reduction, and most undecidability proofs are reductions.

## Definition and the two transfer rules

Let $A$ and $B$ be languages. A **reduction** of $A$ to $B$ is a function $f$ from strings to strings, computed by a [Turing machine](turing-machines.md) that halts on every input, such that for every $x$

$$
x \in A \iff f(x) \in B .
$$

If one exists we write $A \le_m B$, and say that $A$ reduces to $B$. (The $m$ stands for *many-one*: several strings may have the same image.) The function does not solve anything. It turns a question into another one with the same answer.

**Theorem.** Let $A \le_m B$.

1. If $B$ is decidable, so is $A$. Hence if $A$ is undecidable, so is $B$.
2. If $B$ is recognisable, so is $A$. Hence if $A$ is not recognisable, neither is $B$.

*Proof.* Let $M_B$ be a machine for $B$. On input $x$, compute $f(x)$, which takes finitely many steps, and run $M_B$ on the result. This accepts exactly when $f(x) \in B$, that is, when $x \in A$. If $M_B$ always halts, so does the combined machine. $\blacksquare$

Two remarks follow at once. Reductions compose: if $f$ reduces $A$ to $B$ and $g$ reduces $B$ to $C$, then $x \mapsto g(f(x))$ reduces $A$ to $C$. And the same $f$ reduces the complement of $A$ to the complement of $B$, since "if and only if" can be negated on both sides.

## Worked example: halting without input

Let $\mathrm{BLANK}$ be the set of machines that halt when started on an empty tape. It looks easier than $\mathrm{HALT}$, because there is no input to worry about.

We reduce $\mathrm{HALT}$ to it. Given a machine $M$ and a word $w$, let $f$ write the text of the following machine $N$: *write $w$ on the tape, go back to its first letter, then behave as $M$.* The word $w$ is built into the table of $N$, with a state for each letter to write. Then $N$ halts on the empty tape exactly when $M$ halts on $w$. So $\mathrm{HALT} \le_m \mathrm{BLANK}$, and $\mathrm{BLANK}$ is undecidable.

In a programming language the translator only handles text:

```python
def f(program, w):
    return program + f"\ndef n():\n    return p({w!r})\n"

p = """def p(k):
    while k != 10:
        k = k + 2
    return "stopped\""""

print(f(p, 4))
space = {}
exec(f(p, 4), space)
print(space["n"]())
```

```output
def p(k):
    while k != 10:
        k = k + 2
    return "stopped"
def n():
    return p(4)

stopped
```

From 4 the loop passes through 6 and 8 and reaches 10. From 5 it visits only odd numbers and never stops, so `f(p, 5)` is a program that never stops either. The translator produced both texts without running them, and without knowing which case it was dealing with. That is essential: a translator that first tried to find out would not always halt.

## Questions about the accepted language

Now let $f$ map a machine $M$ and a word $w$ to the machine $N$ that works as follows on input $x$: *run $M$ on $w$, ignoring $x$; if that ends, accept.* If $M$ halts on $w$, then $N$ accepts every string. If not, $N$ accepts none. One construction settles several problems.

- *Does a machine accept at least one string?* The answer for $N$ is yes exactly when $M$ halts on $w$, so the problem is undecidable.
- *Does it accept every string?* Undecidable, for the same reason.
- *Do two machines accept the same language?* Compare $N$ with a fixed machine that accepts everything. This one is undecidable too, so no tool can verify in all cases that an optimised program does the same as the original.

The second rule gives finer information. The complement of $\mathrm{HALT}$ is not recognisable, and $f$ reduces it to the set of machines that accept *nothing*. That set is therefore not even recognisable. Its complement is: to find out that a machine accepts some string, simulate it on more and more strings for longer and longer, and stop at the first success.

## Rice's theorem

The construction hardly used the details of the question. A **property of languages** is a set $P$ of recognisable languages, and a machine has the property if the language $L(M)$ it accepts belongs to $P$. The property is *trivial* if all machines have it or none does.

**Rice's theorem.** If $P$ is not trivial, the set $\{\langle M\rangle : L(M) \in P\}$ is undecidable.

*Proof.* Assume first that the empty language does not have the property. As $P$ is not trivial, some machine $T$ has it. Map $M$ and $w$ to the machine $N$ that, on input $x$,

1. runs $M$ on $w$;
2. if that ends, runs $T$ on $x$ and accepts if $T$ does.

If $M$ halts on $w$, then $N$ accepts the same strings as $T$, so $L(N) = L(T) \in P$. If $M$ does not halt on $w$, step 2 is never reached, $N$ accepts nothing, and $L(N) = \varnothing \notin P$. This is a reduction from $\mathrm{HALT}$, so the property is undecidable. If the empty language does have the property, apply the argument to the property "not in $P$", which is not trivial either and which the empty language lacks. It is undecidable, and a language is decidable exactly when its complement is. $\blacksquare$

![Panel (a): a decider for the property B, combined with the translator f, would decide the halting problem. Panel (b): what the machine N written by f does. It behaves like T, which has the property, if M halts on w, and accepts nothing otherwise.](../../../figures/theory-of-computation/computability/reduction-pipeline.svg)

For example, whether a machine accepts a finite language, a regular language, or the word 17 are all undecidable questions. The same proof works for functions computed by programs: no algorithm decides, for every program, whether it computes the squaring function.

## What Rice's theorem does not cover

The property must depend on the *language accepted* and not on how the machine is built or how it runs. Whether a machine has more than ten states is decided by reading its table. Whether it halts on the empty tape within 1000 steps is decided by simulation. Both separate machines that accept the same language, so the theorem is silent about them. Being outside the theorem does not make a question decidable: $\mathrm{BLANK}$ concerns halting and not acceptance, and it is undecidable by a reduction of its own.

Nor does the theorem forbid useful tools. A compiler can detect *some* variables that are never used, and a type checker rejects *some* programs that would in fact run without error. What it cannot be is always right, always finished and applicable to every program, when the property is one of those in the theorem.

## Common mistakes

**Reducing in the wrong direction.** To show that $B$ is hard, start from a problem *known* to be hard and translate it *into* $B$. The statement $B \le_m \mathrm{HALT}$ says only that $B$ is no harder than halting. Decidable problems satisfy it too: map the members of $B$ to a fixed pair that halts, and the others to a fixed pair that does not.

**Proving one implication.** Both "if $x \in A$ then $f(x) \in B$" and its converse are needed. A constant function that always gives a member of $B$ satisfies the first.

**Running $M$ inside the translator.** The *output* of $f$ is a machine that runs $M$ when started. The translator only writes it.

**Mixing up "undecidable" and "not recognisable".** $\mathrm{HALT}$ is undecidable but recognisable. Whether a yes can be confirmed depends on which of the two complementary questions is asked.

## Where this leads

Reductions carry undecidability far from machines. Whether two [context-free grammars](../automata-and-languages/context-free-grammars.md) generate the same language, and whether a polynomial equation with integer coefficients has a solution in integers, are undecidable, and both proofs encode computations in objects that do not mention them. If the translator is also required to run in polynomial time, the same idea compares problems by how *fast* they can be solved, and leads to NP-completeness.
