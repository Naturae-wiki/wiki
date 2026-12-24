---
id: mathematical-logic/set-theory/axiom-of-choice
title: "Axiom of choice"
summary: "Choosing an element from each of infinitely many sets, its equivalence with Zorn's lemma and well-ordering, and its strange consequences."
prerequisites: [mathematical-logic/set-theory/ordinal-numbers]
tags: [set-theory, axiom-of-choice, zorn-lemma, well-ordering, vitali-set]
aliases: [assioma della scelta, lemma di Zorn, teorema del buon ordinamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "zorn-lemma.tex: additive functions, bases of the reals over the rationals, Zorn's lemma by climbing a poset; zfc.tex: statement of choice and well-ordering theorem."
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "Folder set-theory/choice: wellorderingproblem.tex for the equivalence of choice and well-ordering, vitali.tex for the Vitali and Banach-Tarski paradoxes."
---

Suppose there are infinitely many boxes and none is empty. Can we take one object from each? If every box holds a pair of shoes, there is a rule: take the left one. If the boxes hold objects with nothing to tell them apart, no rule is available, and we would have to make infinitely many arbitrary decisions. The axiom of choice says that a complete set of decisions exists all the same, even when nobody can describe it. It looks innocent, and much of mathematics uses it, but it has consequences that surprise.

## Statement

**Axiom of choice (AC).** If $Y$ is a set whose elements are non-empty sets, there is a function $f\colon Y\to\bigcup Y$ with $f(y)\in y$ for every $y\in Y$. Such an $f$ is called a *choice function*.

The axiom is not always needed. For a finite $Y$ a choice function exists by induction on the number of elements. If the elements of $Y$ are non-empty sets of natural numbers, let $f(y)=\min y$: with $Y=\{\{3,5\},\{2,9\}\}$ we get $f=3$ on the first and $2$ on the second. For non-empty sets of reals no such formula is available in general, since a set like the open interval $(0,1)$ has no least element. The axiom matters when there are infinitely many choices and no uniform rule.

If the axioms of [Zermelo-Fraenkel set theory](zermelo-fraenkel-set-theory.md) (ZF) are consistent, then AC can be neither proved nor refuted from them. We state this without proof.

## Two equivalent forms

**Well-ordering theorem (WO).** Every set can be well-ordered.

**Zorn's lemma.** Let $P$ be a non-empty partially ordered set in which every chain (totally ordered subset) has an upper bound in $P$. Then $P$ has a maximal element, that is, one with nothing strictly above it.

The bridge between them is a fact about [ordinal numbers](ordinal-numbers.md) that needs no choice.

**Hartogs' lemma.** For every set $A$ there is an ordinal $\theta$ with no injection $\theta\to A$.

*Proof.* The well-orderings of subsets of $A$ form a set, contained in $\mathcal P(A)\times\mathcal P(A\times A)$. By Replacement their order types form a set $T$ of ordinals. An ordinal that injects into $A$ transfers its order to its image, so it belongs to $T$. Since there is no set of all ordinals, some $\theta$ is not in $T$. $\square$

**Theorem.** In ZF, the axiom of choice, the well-ordering theorem and Zorn's lemma are equivalent.

*Proof.* **AC implies Zorn.** Suppose $P$ satisfies the hypothesis but has no maximal element. A chain $C$ has an upper bound $u$, and there is something strictly above $u$. So the set of strict upper bounds of $C$ is not empty, and by AC there is a function $s$ that assigns to every chain $C$ one strict upper bound $s(C)$. By transfinite recursion set

$$
g(\alpha)=s(\{g(\beta)\mid\beta<\alpha\}).
$$

At each stage the previous values form a chain, because each lies strictly above all the earlier ones. So $g$ is defined for all ordinals and is strictly increasing, hence injective. Restricted to the $\theta$ given by Hartogs' lemma for $A=P$, it is an injection $\theta\to P$, a contradiction.

**Zorn implies AC.** Let $Y$ be a set of non-empty sets. Let $P$ be the set of choice functions defined on subsets of $Y$, ordered by extension. It contains the empty function. The union of a non-empty chain in $P$ is again such a function, because any two members of the chain agree where both are defined. So Zorn's lemma gives a maximal $f$. If some $y\in Y$ were outside its domain, we could pick one $a\in y$ and extend $f$ by $y\mapsto a$, against maximality. So $f$ is defined on all of $Y$.

**AC implies WO.** Let $f$ be a choice function on the non-empty subsets of $A$. Set $g(\alpha)=f(A\setminus\{g(\beta)\mid\beta<\alpha\})$ as long as the set in brackets is not empty. The values are distinct, so by Hartogs' lemma the process stops at some $\alpha$. At that moment $g$ is a bijection from $\alpha$ to $A$, and it carries the well-ordering of $\alpha$ to $A$.

**WO implies AC.** Well-order $\bigcup Y$ and let $f(y)$ be the least element of $y$. $\square$

## Worked example: a wild additive function

Zorn's lemma shows that every vector space has a basis. Order the linearly independent subsets by inclusion. The union of a chain is independent, because a linear relation involves finitely many vectors, and these all lie in one member of the chain. A maximal independent set spans the space, since otherwise a vector outside its span could be added.

Regard $\mathbb R$ as a vector space over $\mathbb Q$. The set $\{1,\sqrt2\}$ is independent, because $\sqrt2$ is irrational. The same argument, applied to independent sets that contain it, gives a basis $B$ with $1,\sqrt2\in B$. Let $f\colon\mathbb R\to\mathbb R$ be the $\mathbb Q$-linear map with $f(1)=1$ and $f(b)=0$ for every other $b\in B$. Then

$$
f(x+y)=f(x)+f(y)\quad\text{for all }x,y,\qquad f(p+q\sqrt2)=p\quad\text{for }p,q\in\mathbb Q .
$$

A continuous additive function has the form $cx$. This one does not, and we can watch it fail. The number $577-408\sqrt2\approx0.00087$ is close to zero, but $f$ sends it to $577$. The next step in the same family is $1393-985\sqrt2\approx-0.00036$, with value $1393$. So $f$ is unbounded in every neighbourhood of $0$. Its values on $p+q\sqrt2$ are explicit; it is the extension to all of $\mathbb R$ that uses choice.

![Part of the graph of the additive function $f$: points $(p+q\sqrt2,\,p)$ for fractions $p,q$ with denominators 2, 3 and 4. With all denominators the points come arbitrarily close to every point of the plane. The line is the additive function $y=x$, which is continuous.](../../../figures/mathematical-logic/set-theory/wild-additive-function.svg)

## A set without length

Call two numbers in $[0,1)$ equivalent when their difference is rational. By AC there is a set $V\subset[0,1)$ with exactly one element from each class, a *Vitali set*. For rational $q\in[-1,1]$ consider the translates $V+q$.

- They are pairwise disjoint. If $v+q=v'+q'$, then $v-v'$ is rational, so $v=v'$ and $q=q'$.
- They cover $[0,1)$. Any $x$ there is equivalent to one $v\in V$, and $q=x-v$ is a rational between $-1$ and $1$.
- They all lie in $[-1,2)$.

Suppose $V$ had a length $m$ under a countably additive, translation-invariant notion of length such as [Lebesgue measure](../../real-analysis/measure-theory/lebesgue-measure.md). The total length of the translates would be $m+m+m+\cdots$, and it would lie between $1$ and $3$. But the sum is $0$ if $m=0$ and infinite if $m>0$. So $V$ is not measurable.

The *Banach-Tarski paradox* goes further: with AC, a solid ball can be split into finitely many pieces that are moved rigidly to form two balls of the original size. The pieces cannot all have a volume, so no law of volume is broken. We do not prove it here.

## Common mistakes

- **Invoking choice for one non-empty set.** Picking an element of a single set, or of finitely many, needs only ordinary logic.
- **Taking "maximal" for "greatest".** In $\{2,3,4,6\}$ ordered by divisibility, $4$ and $6$ are both maximal, and there is no greatest element.
- **Checking Zorn's hypothesis only on some chains.** The natural numbers with the usual order have no maximal element. Finite chains have bounds there, but the chain of all the numbers has none.
- **Expecting a formula for a well-ordering of $\mathbb R$.** The theorem says that one exists; its proof gives no description.

## Where this leads

With AC every set has the size of some ordinal, which is the basis for the theory of [cardinal numbers](cardinal-numbers.md). In algebra, Zorn's lemma gives maximal ideals in every nonzero ring with unit, a tool for the study of [quotient rings](../../abstract-algebra/rings/ideals-and-quotient-rings.md). In [topology](../../topology/general-topology/compactness.md) it is used to prove that any product of compact spaces is compact.
