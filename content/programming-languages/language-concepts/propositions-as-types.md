---
id: programming-languages/language-concepts/propositions-as-types
title: Propositions as types
summary: Proofs correspond to programs and statements to types, the basis of many proof assistants.
prerequisites: [discrete-mathematics/logic-and-proof/natural-deduction, theory-of-computation/computability/lambda-calculus, programming-languages/language-concepts/type-systems]
tags: [programming-languages, logic, types]
aliases: [proposizioni come tipi, corrispondenza di Curry-Howard, Curry-Howard correspondence]
references:
  - title: "Open Logic Project: Propositions as types"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/proof-theory/propositions-as-types/introduction.tex
    license: CC-BY-4.0
    note: Checked the table of correspondences, the rules for implication and conjunction, and the reduction of detours in proofs.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A proof of "if $A$ then $B$" is a method that turns any proof of $A$ into a proof of $B$. A function of type $A \to B$ is a method that turns any value of type $A$ into a value of type $B$. The two sentences have the same form, and the similarity goes all the way down: the rules for building proofs in natural deduction are, line by line, the rules for giving types to terms of the lambda calculus. A statement can be read as a type, a proof of it as a program of that type, and checking the proof is then type checking. This is called the Curry–Howard correspondence, or propositions as types.

## The dictionary

The logic is intuitionistic propositional logic in the style of [natural deduction](../../discrete-mathematics/logic-and-proof/natural-deduction.md), and the programs are terms of the simply typed [lambda calculus](../../theory-of-computation/computability/lambda-calculus.md) with pairs and tagged values.

| Logic | Programs |
|---|---|
| proposition | type |
| proof | term |
| open assumption | free variable |
| $A \rightarrow B$ | function type |
| $A \land B$ | type of pairs, $A \times B$ |
| $A \lor B$ | sum type, $A + B$ |
| falsity $\bot$ | empty type |
| provable without assumptions | has a closed term |

Negation needs no entry of its own: $\neg A$ is an abbreviation for $A \rightarrow \bot$, a function that would turn a proof of $A$ into something impossible.

A proof of $A \lor B$ carries information about which side holds, because a value of a sum type has a tag. This is where the logic departs from truth tables.

## Rules that coincide

Write $\Gamma \vdash N : A$ for "under the assumptions $\Gamma$, the term $N$ has type $A$", where $\Gamma$ lists variables with their types. The rules for functions are

$$
\frac{\Gamma, x : A \vdash N : B}{\Gamma \vdash \lambda x{:}A.\, N : A \to B}
\qquad
\frac{\Gamma \vdash M : A \to B \qquad \Gamma \vdash N : A}{\Gamma \vdash M\,N : B}
$$

Erase the terms and the colons before the types, and what remains is the introduction rule for implication (assume $A$, derive $B$, discharge the assumption) and its elimination rule, modus ponens. The term records which rule was used and on what, so it is a complete description of the proof. The rules for pairs are

$$
\frac{\Gamma \vdash M : A \qquad \Gamma \vdash N : B}{\Gamma \vdash (M, N) : A \land B}
\qquad
\frac{\Gamma \vdash P : A \land B}{\Gamma \vdash \mathrm{fst}\,P : A}
\qquad
\frac{\Gamma \vdash P : A \land B}{\Gamma \vdash \mathrm{snd}\,P : B}
$$

For disjunction, introduction is tagging a value as left or right, and elimination is a case distinction: from $A \lor B$, a proof of $C$ using $A$ and a proof of $C$ using $B$, one gets $C$. From falsity anything follows, and the program is a case distinction with no cases.

## A proof read as a program

Take $A \land B \rightarrow B \land A$. The proof assumes $A \land B$, extracts $B$ and then $A$, joins them in the other order, and discharges the assumption. The program takes a pair and swaps it:

$$
\lambda p{:}A \land B.\ (\mathrm{snd}\,p, \mathrm{fst}\,p) \; : \; A \land B \to B \land A
$$

![The proof of A and B implies B and A, read from the top down. Each line shows the statement proved, on the left, and the program built by the same rule, on the right; the last step discharges the assumption p.](../../../figures/programming-languages/language-concepts/swap-proof-and-program.svg)

A second example is the transitivity of implication, $(A \to B) \to ((B \to C) \to (A \to C))$. The proof assumes $f : A \to B$, $g : B \to C$ and $x : A$. Modus ponens gives $f\,x : B$, and again $g\,(f\,x) : C$. Discharging the three assumptions yields $\lambda f.\, \lambda g.\, \lambda x.\, g\,(f\,x)$, which is function composition.

## A proof checker is a type checker

The rules determine the type of a term once the variables bound by $\lambda$ are annotated (a tagged value also needs a note of the other side's type). A checker for implication and conjunction takes a few lines:

```python
def check(t, env=()):
    """Type of term t; types are strings or triples (A, '->', B) and (A, '&', B)."""
    env = dict(env)
    match t:
        case str():
            return env[t]
        case ("lam", x, a, body):
            return (a, "->", check(body, env | {x: a}))
        case ("app", f, arg):
            a, op, b = check(f, env)
            assert op == "->" and check(arg, env) == a, "bad application"
            return b
        case ("pair", m, n):
            return (check(m, env), "&", check(n, env))
        case ("fst" | "snd" as side, p):
            a, op, b = check(p, env)
            assert op == "&", "not a conjunction"
            return a if side == "fst" else b

swap = ("lam", "p", ("A", "&", "B"), ("pair", ("snd", "p"), ("fst", "p")))
print(check(swap))
wrong = ("lam", "f", ("A", "->", "B"), ("lam", "y", "B", ("app", "f", "y")))
try:
    check(wrong)
except AssertionError as e:
    print(e)
```

```output
(('A', '&', 'B'), '->', ('B', '&', 'A'))
bad application
```

The rejected term applies $f : A \to B$ to a proof of $B$, where modus ponens needs a proof of $A$. Finding a proof may be hard, but checking one is a mechanical walk over the term.

## Simplifying proofs is running programs

Suppose a proof introduces an implication and at once eliminates it: it proves $B$ from the assumption $A$, concludes $A \to B$, and applies this to a proof $M$ of $A$. That is a detour. One could put the proof $M$ directly wherever the assumption was used. On terms this is

$$
(\lambda x{:}A.\, N)\, M \;\longrightarrow\; N[x := M],
$$

which is beta reduction, one step of computation. For pairs, $\mathrm{fst}\,(M, N) \longrightarrow M$ removes a conjunction that was built only to be taken apart. Applying swap to a pair $(a, b)$ of assumptions $a : A$, $b : B$ gives $(\mathrm{snd}\,(a, b), \mathrm{fst}\,(a, b))$ and then $(b, a)$, a proof of $B \land A$ without detours.

Two theorems, stated here without proof, make this useful. Reduction preserves types, so a simplified proof still proves the same statement. And in this calculus every typed term can be reduced to a normal form, one with no detour left.

## What cannot be proved

Normal forms let us show that something has no proof. A normal term that does not begin with an introduction (a $\lambda$, a pair or a tag) must be a chain of eliminations acting on a variable. If the term is closed, there is no free variable to act on. So a closed normal term begins with an introduction, and its type is an implication, a conjunction or a disjunction.

It follows that $\bot$ has no closed term: a normal one would begin with an introduction, and there is none for $\bot$. The logic is consistent. In the same way, a closed normal term of type $A \lor \neg A$, for an unspecified proposition $A$, must be tagged left or right. The left case contains a closed term of type $A$, and no introduction produces an unspecified $A$. The right case contains a closed term of type $A \to \bot$, that is, $\lambda x{:}A.\, N$ with $N$ of type $\bot$ and only $x$ available. No introduction gives $\bot$, and the only possible starting point for eliminations is $x$, whose type $A$ allows none. So the law of excluded middle is not provable here in general, although it is a tautology of classical logic. Its double negation is provable. Classical logic can be added, either as an axiom or through control operators, which let a program capture the rest of its own computation and return to it.

## Common mistakes

Not every typed language is a consistent logic. If a language allows general recursion, the definition `loop(x) = loop(x)` can be given any type $A \to B$, false statements included. It "proves" by never answering. Exceptions and null values do the same damage. Proof assistants therefore accept only recursive definitions they can recognise as terminating.

The type is the statement, and the term is the proof, not the other way round. A type checker does not decide whether a program is right in general; it confirms the statement its type makes. In simple types these are weak: $\mathrm{Int} \to \mathrm{Int}$ is, as a proposition, trivial, and says nothing about which function was written.

## Connections

To state "for every $n$ there is a prime greater than $n$", types must be able to mention values. Dependent types do this: a proof of a universal statement is a function whose result type depends on its argument, and a constructive proof of an existence statement is a pair of a witness and a proof about it. Lean, Rocq (formerly Coq) and Agda are built on such systems, where writing a proof and writing a program are one activity. The programs used here come from [higher-order functions](higher-order-functions.md) and [algebraic data types](algebraic-data-types-and-pattern-matching.md), the rules from [type systems](type-systems.md), and structural recursion plays the role of [induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md).
