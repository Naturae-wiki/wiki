---
id: mathematical-logic/model-theory/first-order-structures
title: "First-order structures and theories"
summary: "Languages, the structures that interpret them, truth of a formula in a structure, and axioms with their models."
prerequisites: [discrete-mathematics/logic-and-proof/predicate-logic, discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [logic, model-theory]
aliases: [strutture del primo ordine, teorie del primo ordine, linguaggi e modelli]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text: Syntax and semantics; Models and theories"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "content/first-order-logic: satisfaction.tex, expressing-props-of-structures.tex, theories.tex. Checked truth clauses, models, axioms of orders and groups."
---

A sentence such as "there is an element above all the others" is neither true nor false by itself. It becomes true or false once we say which elements we are talking about and what "above" means. Model theory takes this remark seriously and separates two things that everyday mathematics blends together: the symbols on the page, and the mathematical object that gives them a meaning. The first are organised in a *language*, the second is a *structure*. Axioms are then sentences that select some structures and discard others.

## Languages and structures

A **first-order language** $L$ is a set of symbols of three kinds: constant symbols $c$, function symbols $f$ and relation symbols $R$, where each function or relation symbol has a fixed number of arguments $n\ge 1$. The logical symbols (variables, connectives, quantifiers, brackets and $=$) belong to every language and are not listed.

An **$L$-structure** $M$ consists of a non-empty set $|M|$, its *domain*, together with

- an element $c^M\in|M|$ for each constant symbol $c$;
- a function $f^M:|M|^n\to|M|$ for each $n$-place function symbol $f$;
- a subset $R^M\subseteq|M|^n$ for each $n$-place relation symbol $R$.

These are ordinary [relations and functions](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md) on a set. For instance, the language $\{e,\cdot\}$ has as one of its structures the integers with $e^M=0$ and $\cdot^M$ equal to addition. It has other structures that are not groups: the natural numbers with $e^M=5$ and $\cdot^M$ equal to exponentiation (with $0^0=1$) is a legitimate one, because a language imposes no law on its symbols. Note that $f^M$ must be defined on the whole domain, so division of real numbers cannot interpret a function symbol unless one decides a value for division by zero.

## Truth in a structure

**Terms** are built from variables and constants by applying function symbols; **atomic formulas** are $t_1=t_2$ and $R(t_1,\dots,t_n)$ with $t_i$ terms; **formulas** are built from atomic ones with $\neg,\land,\lor,\to,\forall x,\exists x$, as in [predicate logic](../../discrete-mathematics/logic-and-proof/predicate-logic.md). A **sentence** is a formula without free variables.

A formula like $x<y$ has a truth value only after the variables receive values, so we use an *assignment* $s$, a function from the variables to $|M|$. The value $t^M[s]$ of a term is computed from the inside out: $x^M[s]=s(x)$, $c^M[s]=c^M$, and $f(t_1,\dots,t_n)^M[s]=f^M(t_1^M[s],\dots,t_n^M[s])$. Write $s(m/x)$ for the assignment that gives $x$ the value $m$ and agrees with $s$ elsewhere. The relation $M\models\varphi[s]$, read "$M$ satisfies $\varphi$ under $s$", is defined by recursion on $\varphi$:

- $M\models (t_1=t_2)[s]$ when $t_1^M[s]=t_2^M[s]$;
- $M\models R(t_1,\dots,t_n)[s]$ when $(t_1^M[s],\dots,t_n^M[s])\in R^M$;
- $M\models\neg\varphi[s]$ when $M\models\varphi[s]$ fails, and similarly for the other connectives by their truth tables;
- $M\models\forall x\,\varphi[s]$ when $M\models\varphi[s(m/x)]$ for every $m\in|M|$;
- $M\models\exists x\,\varphi[s]$ when $M\models\varphi[s(m/x)]$ for at least one $m\in|M|$.

The truth value depends on $s$ through the free variables of $\varphi$ alone, so for a sentence we write simply $M\models\varphi$. The quantifiers range over elements of the domain, not over its subsets: this is the meaning of "first-order".

## Theories and models

In this page a **theory** is a set $T$ of sentences of $L$, whose members are its axioms (some authors also require it to be closed under consequence). A structure $M$ is a **model** of $T$, written $M\models T$, when it satisfies every sentence in $T$. A sentence $\varphi$ is a **consequence** of $T$, written $T\models\varphi$, when every model of $T$ satisfies $\varphi$.

Partial orders, in the language $\{\le\}$, are the models of three axioms:

$$
\begin{aligned}
&\forall x\,(x\le x),\\
&\forall x\forall y\,((x\le y\land y\le x)\to x=y),\\
&\forall x\forall y\forall z\,((x\le y\land y\le z)\to x\le z).
\end{aligned}
$$

[Groups](../../algebra/group-theory/groups-and-subgroups.md), in the language $\{e,\cdot\}$, are the models of associativity, $\forall x\,(x\cdot e=x)$ and $\forall x\exists y\,(x\cdot y=e)$.

To show that $\varphi$ is *not* a consequence of $T$, it is enough to exhibit one model of $T$ in which $\varphi$ is false. The permutations of three objects form a group in which exchanging the first two and then the last two gives a different result from the opposite order. Hence commutativity does not follow from the group axioms. Its negation does not follow either, because the integers under addition commute. A theory that leaves some sentence undecided in this sense is called *incomplete*.

## A worked example: two orders on four elements

Interpret $\le$ as "divides" on the domains $A=\{1,2,3,6\}$ and $B=\{1,2,3,4\}$. Both are models of the partial order axioms. Consider

$$
\sigma=\exists x\,\forall y\;(y\le x),
$$

"there is a greatest element". In $A$ choose $x=6$: each of $1,2,3,6$ divides $6$, so $A\models\sigma$. In $B$ every choice fails: for $x=1$, $x=2$ and $x=4$ take $y=3$, and for $x=3$ take $y=2$. So $B\models\neg\sigma$.

![Two models of the partial order axioms, with divisibility as the order. An upward path means "divides". On the left 6 is above every other element, so $\sigma$ is true; on the right 3 and 4 are both maximal and $\sigma$ is false.](../../../figures/mathematical-logic/model-theory/two-divisibility-orders.svg)

As a check, exchange the quantifiers: $\forall y\exists x\,(y\le x)$ is true in both structures, since each number divides itself. The sentence $\sigma$ really does say more. The two structures together show that neither $\sigma$ nor $\neg\sigma$ is a consequence of the partial order axioms.

## Isomorphic structures satisfy the same sentences

An **isomorphism** $h:M\to N$ of $L$-structures is a bijection $|M|\to|N|$ with $h(c^M)=c^N$, with $h(f^M(a_1,\dots,a_n))=f^N(h(a_1),\dots,h(a_n))$, and with $(a_1,\dots,a_n)\in R^M$ if and only if $(h(a_1),\dots,h(a_n))\in R^N$.

**Theorem.** If $h:M\to N$ is an isomorphism, then for every formula $\varphi$ and assignment $s$ in $M$,

$$
M\models\varphi[s]\iff N\models\varphi[h\circ s].
$$

In particular $M$ and $N$ satisfy the same sentences.

*Proof.* First, $h(t^M[s])=t^N[h\circ s]$ for every term $t$. This is the definition for a variable and the condition on constants for a constant; for $f(t_1,\dots,t_n)$ it follows from the condition on $f$ and the statement for the shorter terms $t_i$.

Now proceed by induction on $\varphi$. For $t_1=t_2$: the two values in $M$ are equal if and only if their images are, because $h$ is injective. For $R(t_1,\dots,t_n)$ use the condition on $R$. For connectives, both sides are computed by the same truth table from formulas already treated. For $\exists x\,\varphi$: if $m\in|M|$ gives $M\models\varphi[s(m/x)]$, then $N\models\varphi[h\circ s(m/x)]$ by induction, and $h\circ s(m/x)=(h\circ s)(h(m)/x)$, so $h(m)$ is a witness in $N$. Conversely a witness in $N$ has the form $h(m)$ because $h$ is surjective, and the same equality read backwards makes $m$ a witness in $M$. Finally $\forall x\,\varphi$ has the same truth value as $\neg\exists x\,\neg\varphi$. $\square$

The theorem gives a quick proof that $(\mathbb N,\le)$ and $(\mathbb Z,\le)$ are not isomorphic: $\exists x\forall y\,(x\le y)$ is true in the first, thanks to $0$, and false in the second. The converse of the theorem is false. The ordered sets $(\mathbb Q,<)$ and $(\mathbb R,<)$ satisfy the same sentences (a fact proved through *quantifier elimination*, not here), yet no bijection exists between them, by [cardinality](../../discrete-mathematics/logic-and-proof/cardinality-and-countability.md).

## Common mistakes and what comes next

- **Two uses of the symbol $\models$.** On the left there may be a structure (truth) or a theory (consequence in all its models). In a structure, a sentence or its negation always holds; for a theory both may fail to be consequences.
- **Reading the intended meaning into a symbol.** The name $\le$ guarantees nothing; the axioms must state every property that is used.
- **Quantifying over subsets.** "Every non-empty subset has a least element" is not, as it stands, a first-order sentence in the language $\{\le\}$.

Consequence was defined by looking at all models, usually too many to inspect. [Natural deduction](natural-deduction.md) replaces that inspection by finite proofs, and the [completeness theorem](completeness-theorem.md) shows that nothing is lost.
