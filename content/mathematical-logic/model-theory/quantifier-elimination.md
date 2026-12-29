---
id: mathematical-logic/model-theory/quantifier-elimination
title: "Quantifier elimination"
summary: "Theories in which every formula reduces to one without quantifiers, such as dense orders and the real field."
prerequisites: [mathematical-logic/model-theory/first-order-structures]
tags: [model-theory, decidability, definable-sets]
aliases: [eliminazione dei quantificatori]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Quantifier elimination"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quantifier_elimination"
    license: "CC-BY-SA-4.0"
    note: "Definition, reduction to one existential quantifier before a conjunction of literals, list of theories (dense orders, real closed and algebraically closed fields), link with decidability."
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "model-theory/basics/dlo.tex: axioms of dense linear orders without endpoints; the rational and the real order satisfy the same sentences."
---

Does the equation $x^2+bx+c=0$ have a real solution? As it stands, the question asks us to search among infinitely many numbers $x$. The discriminant answers it by a computation with $b$ and $c$ alone: there is a solution exactly when $b^2-4c\ge0$. The words "there is an $x$" have disappeared. In some theories every quantifier can be removed in this way. Questions about infinite domains can then become finite checks, and one can see which sets the language is able to describe.

## Definition and reduction to one step

Let $T$ be a theory in a language $L$, as in [first-order structures](first-order-structures.md). A formula is **quantifier-free** if it contains neither $\forall$ nor $\exists$; we also allow the symbols $\top$ (true) and $\bot$ (false) as quantifier-free formulas. The theory $T$ has **quantifier elimination** if for each formula $\varphi(\bar y)$ there is a quantifier-free $\psi(\bar y)$, with no new free variables, such that

$$
T\models\forall\bar y\,\big(\varphi(\bar y)\leftrightarrow\psi(\bar y)\big).
$$

Call an atomic formula or its negation a **literal**.

**Lemma.** Suppose that every formula $\exists x\,(\lambda_1\land\dots\land\lambda_m)$, with the $\lambda_i$ literals, is equivalent modulo $T$ to a quantifier-free formula in its free variables. Then $T$ has quantifier elimination.

*Proof.* We argue by induction on the formula. Atomic formulas are quantifier-free, and connectives applied to quantifier-free formulas give quantifier-free formulas. Since $\forall x\,\theta$ is equivalent to $\neg\exists x\,\neg\theta$, it remains to treat $\exists x\,\theta$ with $\theta$ already quantifier-free. Write $\theta$ in disjunctive normal form, $\theta_1\lor\dots\lor\theta_r$, each $\theta_i$ a conjunction of literals (if $\theta$ is never satisfied, $\exists x\,\theta$ is equivalent to $\bot$ and we are done). Then $\exists x\,\theta$ is equivalent to $\exists x\,\theta_1\lor\dots\lor\exists x\,\theta_r$, and each part is covered by the hypothesis. $\square$

## Dense linear orders

The theory $\mathrm{DLO}$ of **dense linear orders without endpoints**, in the language $\{<\}$, says that $<$ is a strict linear order, that between any two elements there is a third, and that there is no least and no greatest element. Both $(\mathbb Q,<)$ and $(\mathbb R,<)$ are models.

**Theorem.** $\mathrm{DLO}$ has quantifier elimination.

*Proof.* By the lemma consider $\exists x\,\theta$ with $\theta$ a conjunction of literals. In a linear order $\neg(u<v)$ is equivalent to $v<u\lor u=v$, and $\neg(u=v)$ to $u<v\lor v<u$. Substituting and distributing again, we may assume that $\theta$ is a conjunction of atomic formulas without negations.

Conjuncts that do not contain $x$ can be moved outside the quantifier. We delete $x=x$, and if $x<x$ occurs the formula is equivalent to $\bot$. If some conjunct is $x=y$ or $y=x$, with $y$ another variable, then $\exists x\,\theta$ is equivalent to $\theta$ with $y$ in place of $x$, and we are done.

What is left has the form

$$
\exists x\,\Big(\bigwedge_{i=1}^{p}l_i<x\ \land\ \bigwedge_{j=1}^{q}x<u_j\Big),
$$

with $l_i,u_j$ variables different from $x$. If $p,q\ge1$ it is equivalent to

$$
\bigwedge_{i=1}^{p}\bigwedge_{j=1}^{q}l_i<u_j .
$$

Indeed an $x$ as required gives $l_i<x<u_j$ for all $i,j$. Conversely, if all these inequalities hold, the greatest of the $l_i$ is smaller than the least of the $u_j$, and by density some $x$ lies between them. If $q=0$ the formula is equivalent to $\top$, because there is an element above the greatest $l_i$; if $p=0$ the same holds with an element below; and if $p=q=0$, because the domain is not empty. $\square$

## What follows

**Completeness and decidability.** Apply the theorem to a sentence. The result is quantifier-free without variables, so it is built from $\top$ and $\bot$, and it reduces to one of them. Therefore each sentence is either true in all models of $\mathrm{DLO}$ or false in all of them, and the proof is an algorithm that finds out which. In particular $(\mathbb Q,<)$ and $(\mathbb R,<)$ satisfy the same sentences, although they are not isomorphic.

**Definable sets.** Take a formula $\varphi(x,\bar a)$ in $(\mathbb R,<)$, where $\bar a$ is a finite list of real numbers. It is equivalent to a quantifier-free one, whose truth depends just on the position of $x$ with respect to the numbers in $\bar a$. So the set of $x$ that satisfy it is a finite union of points and open intervals, bounded or not. For instance the integers cannot be defined in $(\mathbb R,<)$.

## Worked example in an order

Eliminate the quantifier from

$$
\exists x\,(y<x\land z<x\land x<w\land x\ne t).
$$

Split $x\ne t$ into $x<t$ or $t<x$. The recipe gives

$$
(y<w\land z<w\land y<t\land z<t)\ \lor\ (y<w\land z<w\land t<w).
$$

This can be simplified to $y<w\land z<w$. If $t<w$ the second part holds; if $w\le t$ then $y<w\le t$ and $z<w\le t$, so the first part holds. The result is reasonable: an interval that is not empty contains infinitely many points, so excluding one of them, $t$, makes no difference.

## The real field

Consider the real numbers with $0,1,+,-,\cdot,<$. For a polynomial of degree at most $2$ we can do the elimination by hand:

$$
\exists x\,(ax^2+bx+c=0)\iff
\begin{aligned}[t]
&(a\ne0\land b^2-4ac\ge0)\\
&\lor(a=0\land b\ne0)\ \lor\ (a=0\land b=0\land c=0).
\end{aligned}
$$

For $a\ne0$, multiplying by $4a$ turns the equation into $(2ax+b)^2=b^2-4ac$, which has a real solution exactly when the right side is not negative. For $a=0$, $b\neq0$ the solution is $-c/b$, and for $a=b=0$ the equation says $c=0$. With $a=1$, $b=3$, $c=1$ the discriminant is $5$ and there are solutions, about $-0.38$ and $-2.62$; with $a=b=c=1$ it is $-3$ and there are none.

Geometrically, $\exists x$ is a shadow: the set of $b$ for which some $x$ works is the projection of a curve onto the $b$ axis.

![The curve $x^2+bx+1=0$ in the $(b,x)$ plane and its projection on the $b$ axis, in red: $b\le-2$ or $b\ge2$, that is, $b^2-4\ge0$. The vertical line $b=3$ meets the curve twice, the line $b=1$ does not meet it.](../../../figures/mathematical-logic/model-theory/projection-of-a-curve.svg)

**Theorem (Tarski and Seidenberg).** The theory of the real numbers in the language $\{0,1,+,-,\cdot,<\}$ has quantifier elimination, and an algorithm carries it out.

We do not prove this. The case above is the simplest one; the general proof must handle several polynomial equations and inequalities of any degree. The consequence is striking. A sentence about real numbers in this language, for example one of elementary [analytic geometry](../../geometry/euclidean-geometry/conic-sections.md) with a fixed number of points and coordinates, becomes a combination of comparisons between integers, such as $5\ge0$, and can be decided. For the *natural* numbers with $+$ and $\cdot$ nothing of the kind is possible, by [Gödel's incompleteness theorems](../../discrete-mathematics/logic-and-proof/godel-incompleteness-theorems.md).

## Common mistakes and limits

- **Forgetting the language.** Drop $<$ from the language of the real field. The formula $\exists y\,(y^2=x)$ defines the numbers $x\ge0$. A quantifier-free formula in $x$ is now a combination of polynomial equations, so it defines a finite set or the complement of one. No such formula is equivalent to $\exists y\,(y^2=x)$.
- **Dropping density.** In $(\mathbb Z,<)$ consider $\exists z\,(x<z\land z<y)$. It is false for $(x,y)=(0,1)$ and true for $(0,2)$. Both pairs satisfy $x<y$, hence the same quantifier-free formulas of the language $\{<\}$, so elimination fails.
- **Confusing elimination with completeness.** Elimination settles all sentences once the quantifier-free ones are settled. Algebraically closed fields have quantifier elimination, but the sentence $1+1=0$ is true in some of them and false in others.

The sets defined by polynomial equations and inequalities are the subject of *real algebraic geometry*. Over algebraically closed fields, elimination is closely related to [Hilbert's Nullstellensatz](../../geometry/algebraic-geometry/hilberts-nullstellensatz.md). For a theory with a very different behaviour, see [Peano arithmetic](peano-arithmetic.md).
