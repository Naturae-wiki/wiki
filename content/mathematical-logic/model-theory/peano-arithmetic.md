---
id: mathematical-logic/model-theory/peano-arithmetic
title: "Peano arithmetic"
summary: "Axioms for the natural numbers, what they prove, and nonstandard models with infinite elements."
prerequisites: [mathematical-logic/model-theory/compactness-theorem, discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [arithmetic, induction, nonstandard-models]
aliases: [aritmetica di Peano, assiomi di Peano]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "Axioms: incompleteness/introduction/definitions.tex. Blocks and the model with one extra element: models-of-pa.tex and models-of-q.tex in model-theory/models-of-arithmetic."
---

A child learns the natural numbers by counting: start at zero and keep adding one. Peano arithmetic turns this into axioms. It says what zero and "the next number" are, how to add and multiply by counting, and that a property which starts at zero and passes from each number to the next holds for all. From this little one can derive a large part of ordinary number theory. And yet the axioms also hold in other structures, which contain "numbers" larger than $0,1,2,\dots$, and these turn out to have a shape that can be described.

## The axioms

The language has a constant $0$, a one-place function symbol $S$ (successor) and two-place function symbols $+$ and $\cdot$. **Peano arithmetic**, written $\mathrm{PA}$, has the axioms

$$
\begin{aligned}
&\forall x\,(Sx\ne0), &&\forall x\forall y\,(Sx=Sy\to x=y),\\
&\forall x\,(x+0=x), &&\forall x\forall y\,(x+Sy=S(x+y)),\\
&\forall x\,(x\cdot0=0), &&\forall x\forall y\,(x\cdot Sy=x\cdot y+x),
\end{aligned}
$$

together with the **induction axioms**: for every formula $\varphi(x,\bar y)$ of the language, where $\bar y$ stands for its other free variables, the sentence

$$
\forall\bar y\,\Big(\big(\varphi(0,\bar y)\land\forall x\,(\varphi(x,\bar y)\to\varphi(Sx,\bar y))\big)\to\forall x\,\varphi(x,\bar y)\Big).
$$

So there are infinitely many axioms, but an algorithm can recognise them. The order is defined: $x<y$ abbreviates $\exists z\,(x+Sz=y)$. The term $SS\cdots S0$ with $n$ letters $S$ is written $\underline n$.

The usual numbers $\mathbb N$ satisfy all this, by ordinary [mathematical induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md). The difference is that ordinary induction applies to every *subset* of $\mathbb N$, while the axioms speak of the subsets that a formula describes. There are countably many formulas and uncountably many subsets.

## What the axioms prove

Calculations come from the recursive axioms alone. For example

$$
\underline2+\underline2=SS0+SS0=S(SS0+S0)=SS(SS0+0)=SSSS0=\underline4 .
$$

General laws need induction.

**Theorem.** $\mathrm{PA}$ proves $\forall x\forall y\,(y+x=x+y)$.

*Proof.* First, $0+x=x$, by induction on $x$. For $x=0$ it is an axiom. If $0+x=x$, then $0+Sx=S(0+x)=Sx$.

Second, $Sy+x=S(y+x)$, by induction on $x$. For $x=0$ both sides are $Sy$. If it holds for $x$, then
$$
Sy+Sx=S(Sy+x)=SS(y+x)=S(y+Sx).
$$

Finally we prove $y+x=x+y$ by induction on $x$. For $x=0$ we have $y+0=y=0+y$ by the first step. If it holds for $x$, then
$$
y+Sx=S(y+x)=S(x+y)=Sx+y,
$$
the last equality by the second step. $\square$

Is induction really needed? Take $K=\mathbb N\cup\{a\}$ with one extra element, $Sa=a$, any sum involving $a$ equal to $a$, $a\cdot0=0\cdot a=0$ and all other products involving $a$ equal to $a$. A check of cases shows that the six basic axioms hold. For instance $a\cdot Sx=a$ and $a\cdot x+a=a$. But the formula $x\ne Sx$ is true at $0$, and passes from $x$ to $Sx$ because $S$ is injective, while it is false at $a$. So induction fails in $K$, and the six axioms do not prove $\forall x\,(x\ne Sx)$, which $\mathrm{PA}$ does.

By similar inductions $\mathrm{PA}$ proves the following facts, which we shall use without writing out their proofs: addition is associative and can be cancelled; $<$ is a linear order with least element $0$, and nothing lies strictly between $x$ and $Sx$; the elements below $\underline n$ are $\underline0,\dots,\underline{n-1}$; every $x$ is $d+d$ or $S(d+d)$ for some $d$.

## Models with infinite elements

Add a constant $c$ and the sentences $\underline n<c$ for all $n$. Finitely many of them hold in $\mathbb N$ when $c$ is large enough, so by the [compactness theorem](compactness-theorem.md) there is a model $M$ of $\mathrm{PA}$ in which they all hold. The elements $\underline n$ of $M$ are called **standard**, the others, like $c$, **nonstandard**; a model of $\mathrm{PA}$ that has nonstandard elements is itself called nonstandard. By the facts above each nonstandard element is larger than all standard ones.

What does $M$ look like? Say that two elements are in the same **block** if they differ by a standard amount: $x+\underline n=y$ or $y+\underline n=x$ for some $n$. The standard elements form one block, a copy of $\mathbb N$. A nonstandard $x$ has a successor, and a predecessor that is again nonstandard, so its block is a copy of $\mathbb Z$. If $x<y$ lie in different blocks, every element of the block of $x$ is below every element of the block of $y$, so the blocks themselves are ordered.

**Theorem.** In a nonstandard model of $\mathrm{PA}$ the nonstandard blocks have no first and no last one, and between any two of them there is another.

*Proof.* Observe that $x$ and $x+e$ lie in different blocks when $e$ is nonstandard: if $x+e=x+\underline n$, cancelling gives $e=\underline n$, and $x+e+\underline n=x$ is impossible as $x+e\geq x+\underline1$.

*No last.* If $c$ is nonstandard, the block of $c+c$ is above that of $c$.

*No first.* Write $c=d+d$ or $c=S(d+d)$. If $d$ were standard, $c$ would be too. So $d$ is nonstandard, and $c=d+e$ with $e=d$ or $e=Sd$, nonstandard. Hence the block of $d$ is below that of $c$, and is not the standard one.

*Between.* Let $a<b$ be in different blocks, and write $b=a+e$; then $e$ is nonstandard. Again $e=d+d$ or $e=S(d+d)$ with $d$ nonstandard. The element $a+d$ exceeds $a$ by $d$, and $b$ exceeds $a+d$ by $d$ or $Sd$. So its block is strictly between. $\square$

![Part of a nonstandard model: the standard numbers, then nonstandard blocks, each ordered like the integers. Here $c=d+d$. Between any two blocks shown there are infinitely many others.](../../../figures/mathematical-logic/model-theory/blocks-of-a-nonstandard-model.svg)

If $M$ is countable, the nonstandard blocks form a countable dense order without endpoints, and any two such orders are isomorphic, by a theorem of Cantor that we do not prove here. So the order of $M$ is $\mathbb N$ followed by copies of $\mathbb Z$ arranged like the rational numbers. This describes the order only; addition and multiplication can still differ from one such model to another.

## Worked example: overspill

**Lemma.** Let $M$ be a nonstandard model and $\varphi(x)$ a formula, possibly with elements of $M$ as parameters. If $\varphi(\underline n)$ holds in $M$ for all $n$, then $\varphi$ holds for some nonstandard element.

*Proof.* Otherwise $\varphi$ is true exactly at the standard elements. It is true at $0$, and passes from $x$ to $Sx$. By the induction axiom it is true everywhere, against the existence of nonstandard elements. $\square$

In particular no formula defines the standard elements. Now let $\varphi(x)$ say "some $y\ne0$ is divisible by every $d$ with $0<d\le x$". For $x=\underline5$ we can take $y=60$, for $x=\underline{10}$ we can take $y=2520$, and in general the least common multiple of $1,\dots,n$. So $\varphi(\underline n)$ always holds, and by the lemma $M$ contains an element $y\neq0$ divisible by *every* standard number except $0$. In $\mathbb N$ this is impossible, since $y+1$ does not divide $y$ when $y\ne0$; so $y$ is nonstandard.

## Common mistakes and what comes next

- **"Peano's axioms determine the natural numbers."** This is right if induction is stated for all subsets, and wrong for the first-order theory $\mathrm{PA}$.
- **Applying induction to "$x$ is standard".** This is not expressed by a formula of the language; the lemma shows that it cannot be.
- **Thinking that a nonstandard element is infinite for the model.** Inside $M$, $c$ has a predecessor and is even or odd like any number. It is infinite when seen from outside.

Truth in $\mathbb N$ goes beyond $\mathrm{PA}$: by [Gödel's incompleteness theorems](../../discrete-mathematics/logic-and-proof/godel-incompleteness-theorems.md) some sentence is neither provable nor refutable from these axioms, provided that they are consistent. Models with very many elements come from the [Löwenheim-Skolem theorem](lowenheim-skolem-theorem.md), and the same use of a new constant in the real field leads to the [hyperreal numbers](hyperreal-numbers.md).
