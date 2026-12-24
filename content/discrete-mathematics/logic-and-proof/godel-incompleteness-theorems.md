---
id: discrete-mathematics/logic-and-proof/godel-incompleteness-theorems
title: Gödel's incompleteness theorems
summary: A consistent, effectively axiomatised theory containing enough arithmetic leaves some arithmetic sentences undecided and cannot prove its own consistency.
prerequisites: [theory-of-computation/computability/halting-problem]
tags: [logic, incompleteness, computability]
aliases: [teoremi di incompletezza di Gödel, primo teorema di incompletezza, secondo teorema di incompletezza]
references:
  - title: "Open Logic Text: Undecidability and Incompleteness"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/incompleteness/introduction/undecidability.tex
    license: CC-BY-4.0
    note: Checked that complete axiomatisable theories are decidable, the link with undecidability, and Presburger arithmetic as a complete theory.
  - title: "Open Logic Text: Rosser's Theorem"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/incompleteness/incompleteness-provability/rosser-thm.tex
    license: CC-BY-4.0
    note: Checked the statement that plain consistency is enough and the idea of comparing proofs with refutations.
  - title: "Open Logic Text: The Second Incompleteness Theorem"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/incompleteness/incompleteness-provability/second-incompleteness-thm.tex
    license: CC-BY-4.0
    note: Checked the statement, the conditions on the provability formula and the argument from the first theorem.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Mathematicians prove statements from axioms. One might hope for a list of axioms about the natural numbers so good that every statement about them could be either proved or refuted. Gödel showed in 1931 that no such list exists, provided that the axioms do not contradict each other and that a machine can recognise them. Whatever list is chosen, some sentence about whole numbers is neither provable nor refutable from it. The reason is close to the [halting problem](../../theory-of-computation/computability/halting-problem.md): arithmetic can talk about programs, programs can search for proofs, and a program can search for a proof about itself.

## What the theorems say

A **theory** $T$ is given by a set of axioms in a formal language with the usual rules of [predicate logic](predicate-logic.md). We write $T \vdash A$ if there is a proof of the sentence $A$ from the axioms. The language here is that of arithmetic, with symbols for zero, successor, addition, multiplication and equality, and variables that range over natural numbers. Four words need precise meanings.

- $T$ is **consistent** if there is no sentence $A$ with both $T \vdash A$ and $T \vdash \lnot A$.
- $T$ is **complete** if for every sentence $A$ of its language, $T \vdash A$ or $T \vdash \lnot A$.
- $T$ is **effectively axiomatised** if an algorithm decides whether a given sentence is an axiom. Then an algorithm can also check whether a given text is a correct proof.
- $T$ **contains enough arithmetic** if it proves a certain short list of basic facts about successor, addition and multiplication, known as Robinson arithmetic. Peano arithmetic, which adds the induction axioms, contains more than enough.

**First incompleteness theorem.** A theory that is consistent, effectively axiomatised and contains enough arithmetic is not complete.

**Second incompleteness theorem.** If in addition the theory can carry out basic reasoning about its own proofs, as Peano arithmetic can, then it does not prove the sentence $\mathrm{Con}(T)$ that expresses its own consistency.

## Turning texts into numbers

Sentences of arithmetic speak about numbers, not about programs or proofs. The bridge is a code. Give each symbol a positive integer, for instance

$$
0 \mapsto 1, \qquad S \mapsto 2, \qquad = \; \mapsto 3, \qquad \lnot \mapsto 4 ,
$$

and code a string of symbols $s_1 s_2 \dots s_k$ by the product of the first $k$ primes raised to the codes of the symbols. The sentence $0 = 0$ has the codes 1, 3, 1, so its number is $2^1\cdot 3^3\cdot 5^1 = 270$. Its negation $\lnot\, 0 = 0$ has the codes 4, 1, 3, 1 and the number $2^4\cdot 3\cdot 5^3\cdot 7 = 42000$. [Unique factorisation](../number-theory/divisibility-and-prime-numbers.md) guarantees that the text can be recovered.

```python
CODE = {"0": 1, "S": 2, "=": 3, "¬": 4}
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19]

def encode(text):
    n = 1
    for p, s in zip(PRIMES, text):
        n *= p ** CODE[s]
    return n

def decode(n):
    text = ""
    for p in PRIMES:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        text += next((s for s, c in CODE.items() if c == k), "")
    return text

print(encode("0=0"), encode("¬0=0"), decode(10500))
```

```output
270 42000 S0=0
```

"Negate the sentence" has become a computable function on numbers, which sends 270 to 42000. In the same way, "$x$ is the code of a proof of the sentence with code $y$" is a relation between numbers that an algorithm can decide. So is "$x$ is the code of a complete halting run of the machine $M$ on input $w$", since such a run is a finite list of configurations.

The technical core of Gödel's work, which we use without proof, is that all such relations can be written with addition, multiplication and logic alone. As a result there is, for each $M$ and $w$, an arithmetic sentence $H(M, w)$ that is true exactly when $M$ halts on $w$. Moreover a theory with enough arithmetic can check any given finite run: **if $M$ halts on $w$, then $T \vdash H(M, w)$.** Nothing similar is claimed when $M$ does not halt.

## A program that looks for a proof about itself

Let $T$ satisfy the hypotheses of the first theorem. Define a machine $D$ whose input is the description $\langle M\rangle$ of a machine:

> Go through all finite texts in order of length. For each one, check whether it is a proof in $T$ of the sentence $\lnot H(M, \langle M\rangle)$. Halt as soon as one is found.

The checks are possible because $T$ is effectively axiomatised. Now give $D$ its own description, and call $G$ the sentence

$$
G = \lnot H(D, \langle D\rangle) ,
$$

which says "$D$ does not halt on $\langle D\rangle$". By construction, $D$ halts on $\langle D\rangle$ exactly when $G$ has a proof in $T$. So $G$ is true exactly when $G$ is not provable: it asserts its own unprovability.

**$T$ does not prove $G$.** Suppose it did. Then $D$ would find a proof and halt. Since $T$ can check halting runs, $T \vdash H(D, \langle D\rangle)$, and so $T$ would prove both $G$ and $\lnot G$. This contradicts consistency.

**$G$ is true.** There is no proof of $G$, so $D$ searches for ever, which is what $G$ says.

**$T$ does not prove $\lnot G$, if it proves no false halting statement.** The sentence $\lnot G$ amounts to $H(D, \langle D\rangle)$, which claims that $D$ halts. That is false, so under the extra assumption it has no proof either.

![On the left, the machine D examines one text after another and stops only at a proof of G, the sentence saying that D never stops. On the right, the sentences of arithmetic for a theory that contains Peano arithmetic and whose theorems are all true: provable and refutable ones do not fill the two halves, and G and Con(T) lie in the true but unproved part.](../../../figures/discrete-mathematics/logic-and-proof/incompleteness-search.svg)

## Removing the extra assumption

The last step used more than consistency, and Gödel's own proof needed an extra assumption of a similar kind. Rosser found in 1936 how to avoid this, and for programs his idea takes the following form. Let $R$ be a machine that searches for a proof or a refutation of the sentence $A$ = "$R$ halts with output 1". (It obtains its own description as $D$ did.) If it meets a proof of $A$ first, it outputs 0. If it meets a proof of $\lnot A$ first, it outputs 1.

Suppose $T$ proves $A$ or $\lnot A$. Then $R$ halts. If the first proof found was of $A$, the output is 0. The theory can check this run and, with $A$ suitably written, conclude $\lnot A$. If it was of $\lnot A$, the output is 1 and $T$ proves $A$. In both cases $T$ proves $A$ and $\lnot A$ and is inconsistent. So a consistent $T$ proves neither, which is the first theorem in full.

## The second theorem

Let $\mathrm{Con}(T)$ be the arithmetic sentence "no number is the code of a proof in $T$ of $0 = S0$". The first half of the argument above established

> if $T$ is consistent, then $G$ is true.

That argument is short and manipulates only finite texts. When $T$ contains Peano arithmetic, it can be carried out inside $T$ itself, through the coding. The details are long and we take them for granted; the result is

$$
T \vdash \mathrm{Con}(T) \rightarrow G .
$$

If $T$ also proved $\mathrm{Con}(T)$, it would prove $G$. But we have seen that a consistent $T$ does not. So $T \nvdash \mathrm{Con}(T)$.

The sentence may well be provable in a different theory. Zermelo-Fraenkel set theory, for instance, proves the consistency of Peano arithmetic: it can construct the set of natural numbers, in which all the axioms hold, and axioms that hold in some structure cannot lead to a contradiction. It does not prove its own consistency, if it is consistent.

## Why every hypothesis matters

**Consistency.** From a contradiction everything follows. An inconsistent theory proves every sentence, so it is complete, and useless.

**Effective axioms.** Take as axioms all true sentences of arithmetic. This theory is consistent and complete. The first theorem then tells us that no algorithm can recognise its axioms: arithmetic truth is not decidable.

**Enough arithmetic.** Drop multiplication, and keep only the true sentences about addition. This is Presburger arithmetic, which has an effective set of axioms and is complete and decidable. Without multiplication the coding of runs as numbers cannot be expressed.

**Adding the missing sentence does not help.** Let $T'$ be $T$ with $G$ as a new axiom. If $T'$ were inconsistent, then $T$ would prove $\lnot G$, which we excluded for theories that prove no false halting statement. So for such a $T$ the new theory is consistent. It satisfies the hypotheses again and has its own undecided sentence $G'$.

## Common mistakes

**"There are truths that can never be proved."** Unprovability is always relative to a theory. The sentence $G$ is provable in $T'$, trivially. The theorem gives no single sentence that is beyond all theories.

**"$G$ is true, full stop."** What we proved is that $G$ is true if $T$ is consistent. The second theorem is about just this condition.

**Confusing two kinds of completeness.** Gödel also proved a completeness theorem: a sentence that holds in every structure satisfying the axioms has a proof from them. This concerns the rules of logic. Incompleteness concerns the axioms: they do not single out one answer to every question. The two results are compatible, and together they show that $T$ has structures in which $G$ is false.

**"Mathematics is inconsistent" or "nothing is certain".** The theorems say neither. That $T$ does not prove its own consistency is no evidence against it. In any case, a proof of $\mathrm{Con}(T)$ inside $T$ would reassure nobody, since an inconsistent $T$ would supply one as well.

**Applying the theorem to anything whatever.** It is about formal theories that satisfy the stated hypotheses, not about legal systems or human minds.

## Connection with undecidability

There is a shorter route to incompleteness that names no sentence. Suppose $T$ were complete and proved no false halting statement. To find out whether $M$ halts on $w$, list all proofs until one of $H(M, w)$ or of $\lnot H(M, w)$ appears. One of them must appear, and the answer is right: a false $\lnot H(M, w)$ is excluded because $T$ would then prove $H(M, w)$ too. This would decide the halting problem, which is impossible. Seen in this way, incompleteness is what undecidability looks like from the side of logic. Reductions of this kind are the subject of [the page on undecidability](../../theory-of-computation/computability/reductions-and-undecidability.md).
