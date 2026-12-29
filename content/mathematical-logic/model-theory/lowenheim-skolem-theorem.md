---
id: mathematical-logic/model-theory/lowenheim-skolem-theorem
title: "Löwenheim-Skolem theorem"
summary: "Theories with an infinite model have models of many sizes, and Skolem's paradox of a countable set theory."
prerequisites: [mathematical-logic/model-theory/compactness-theorem, discrete-mathematics/logic-and-proof/cardinality-and-countability]
tags: [model-theory, cardinality, first-order-logic]
aliases: [teorema di Löwenheim-Skolem, paradosso di Skolem]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "first-order-logic/completeness/downward-ls.tex: countable models of consistent sets of sentences, Skolem's paradox. The hull proof and the upward part are not in that file."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/set-theory/models.tex: elementary substructures, downward theorem by the Skolem hull, Skolem functions and choice, Skolem's paradox (for models of set theory)."
  - title: "Löwenheim–Skolem theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/L%C3%B6wenheim%E2%80%93Skolem_theorem"
    license: "CC-BY-SA-4.0"
    note: "General statement for infinite cardinals not smaller than the signature, upward part by new constants and compactness, failure of categoricity."
---

Suppose we describe the real numbers as fully as we can in a first-order language with countably many symbols: we write down every sentence that is true of them. Have we described the real numbers and nothing else? Far from it. Some countable structure satisfies the whole description, and so do structures much larger than the real line. First-order sentences can say "infinite", but they cannot say which infinity. The Löwenheim-Skolem theorem makes this precise, in one direction by cutting a large model down, in the other by blowing a model up.

## The two statements

Fix a first-order language $L$ with countably many symbols; it then has countably many formulas, since these are finite strings. Let $M$ and $N$ be [structures](first-order-structures.md) for $L$. We say that $N$ is an **elementary substructure** of $M$, written $N\preceq M$, if the domain of $N$ is contained in that of $M$, the symbols of $L$ have the same meaning on elements of $N$, and for every formula $\varphi$ and all elements $a_1,\dots,a_k$ of $N$

$$
N\models\varphi(a_1,\dots,a_k)\iff M\models\varphi(a_1,\dots,a_k).
$$

In particular $N$ and $M$ satisfy the same sentences. We write $|A|$ for the [cardinality](../../discrete-mathematics/logic-and-proof/cardinality-and-countability.md) of a set, and $|M|$ for that of the domain of $M$.

**Downward theorem.** Let $M$ be an $L$-structure and $A$ a subset of its domain. There is $N\preceq M$ which contains $A$ and has at most $\max(|A|,\aleph_0)$ elements. Hence a theory in $L$ that has a model has a finite or countably infinite one.

**Upward theorem.** Let $T$ be a set of $L$-sentences with an infinite model. For every infinite cardinal $\kappa$, $T$ has a model with exactly $\kappa$ elements.

## Cutting down: the hull

*Proof of the downward theorem.* The idea is to add to $A$ a witness for each existential statement that is true in $M$, and to repeat.

Fix an element $m_0$ of $M$. For each formula $\varphi(x,y_1,\dots,y_k)$, $k\ge0$, choose a function $F_\varphi$ from $k$-tuples of $M$ to $M$ as follows. If some $m$ satisfies $M\models\varphi(m,b_1,\dots,b_k)$, let $F_\varphi(b_1,\dots,b_k)$ be one such $m$; otherwise let it be $m_0$. Choosing them all at once uses the [axiom of choice](../set-theory/axiom-of-choice.md). Put $A_0=A$, let $A_{j+1}$ consist of $A_j$ and all values of all the $F_\varphi$ on tuples from $A_j$, and let $N=\bigcup_jA_j$.

*Size.* Let $\lambda=\max(|A|,\aleph_0)$. If $|A_j|\le\lambda$, there are at most $\lambda$ finite tuples from $A_j$ and countably many formulas, so $|A_{j+1}|\le\lambda$. A countable union of sets of size at most $\lambda$ has size at most $\lambda$. (For countable $A$ this is the usual fact that a countable union of countable sets is countable; for larger $A$ it is the arithmetic of [cardinal numbers](../set-theory/cardinal-numbers.md).)

*Closure.* A finite tuple from $N$ lies in some $A_j$, because the sets increase; so the values of the $F_\varphi$ on it lie in $A_{j+1}\subseteq N$. With $\varphi$ equal to $x=c$ this puts the constants in $N$; it also shows that $N$ is not empty. With $\varphi$ equal to $x=f(y_1,\dots,y_k)$ it shows that $N$ is closed under the function symbols. So $N$ is a substructure.

*Same truths.* We prove the equivalence in the definition of $\preceq$ by induction on $\varphi$. Atomic formulas have the same truth value in both, because the symbols have the same meaning. The cases of $\neg$ and $\land$ are immediate from the truth tables, and the other connectives and $\forall$ can be expressed through $\neg,\land,\exists$. Consider $\exists x\,\varphi(x,a)$, with $a$ a tuple from $N$. If it holds in $N$ with witness $b$, then $M\models\varphi(b,a)$ by induction, so it holds in $M$. If it holds in $M$, then $b=F_\varphi(a)$ is a witness that belongs to $N$; by induction $N\models\varphi(b,a)$, so it holds in $N$. $\square$

## Worked example: one formula at a time

Take $M=([0,1],<)$ and $A=\{0,1\}$. The density of the order is the truth of $\exists x\,(y_1<x\land x<y_2)$ whenever $y_1<y_2$. A possible witness function is the midpoint $F(y_1,y_2)=\frac{y_1+y_2}2$. Closing under this function alone gives

$$
A_0=\{0,1\},\quad A_1=\{0,\tfrac12,1\},\quad A_2=\{0,\tfrac14,\tfrac12,\tfrac34,1\},\ \dots
$$

The midpoint of two multiples of $1/2^j$ is a multiple of $1/2^{j+1}$, and each new one, an odd multiple in $[0,1]$, is the midpoint of two neighbours. So $A_j$ has $2^j+1$ elements: $2,3,5,9,17,\dots$ Every stage has gaps, but the union, the fractions with denominator a power of two, is dense in itself and countable. The proof does the same with all the formulas together.

![Closing the endpoints of an interval under midpoints. Stage $j$ has $2^j+1$ points; the union of the stages is a countable dense order.](../../../figures/mathematical-logic/model-theory/skolem-hull-stages.svg)

Now let $M$ be the ordered field $\mathbb R$ with symbols $0,1,+,\cdot,<$. The theorem gives a countable $N\preceq\mathbb R$. It contains $\sqrt2$, because $\exists x\,(0<x\land x\cdot x=1+1)$ is true in $\mathbb R$, hence in $N$, and $\sqrt2$ is the one possible witness. It omits most real numbers. So $N$ is an ordered field with the same first-order properties as $\mathbb R$, yet some non-empty bounded subset of $N$ has no least upper bound in $N$, since an ordered field with that property is isomorphic to $\mathbb R$ and so uncountable. The least upper bound property speaks of subsets, and this shows that no set of first-order sentences in $L$ can replace it.

## Blowing up: many new constants

*Proof of the upward theorem.* Let $M$ be an infinite model of $T$. Add to $L$ new constants $c_i$, one for each $i$ in a set $I$ with $|I|=\kappa$, and let

$$
T^*=T\cup\{c_i\ne c_j : i,j\in I,\ i\ne j\}.
$$

A finite part of $T^*$ mentions finitely many constants. Interpret them in $M$ by distinct elements, possible because $M$ is infinite, and the others arbitrarily: this part is satisfied. By the [compactness theorem](compactness-theorem.md) $T^*$ has a model $M^*$. (The language is now possibly uncountable. The theorem is true for languages of any size; we use this without proof.) The values of the $c_i$ form a set $A$ of $\kappa$ distinct elements. Forget the constants and apply the downward theorem, in the countable language $L$, to $M^*$ and $A$. The resulting $N$ satisfies $T$ and has at least $|A|=\kappa$ and at most $\max(\kappa,\aleph_0)=\kappa$ elements. $\square$

It follows that no theory with an infinite model describes that model up to isomorphism: models of sizes $\aleph_0$ and $2^{\aleph_0}$ cannot be isomorphic.

## Skolem's paradox

The axioms of [Zermelo-Fraenkel set theory](../set-theory/zermelo-fraenkel-set-theory.md) use one relation symbol, for membership. If they are consistent, they have a model, hence a countable model $M$. But they prove that the set of real numbers is uncountable. How can a countable model contain an uncountable set?

Let $r$ be the element of $M$ that plays the role of the set of real numbers. Seen from outside, countably many elements of $M$ are members of $r$, so an enumeration of them exists. The sentence "$r$ is uncountable", interpreted in $M$, says something else: that no element of $M$ *is* such an enumeration. Both are true together. The enumeration that we see from outside is missing from $M$. Being countable depends on which functions are available, so it is relative to the model, and there is no contradiction.

## Common mistakes and limits

- **Dropping "infinite" in the upward theorem.** The sentence $\forall x\forall y\,(x=y)$ has models, all with one element.
- **Dropping the countable language in the downward theorem.** With a constant $c_r$ for each real number $r$ and the axioms $c_r\ne c_s$ for $r\ne s$, every model is uncountable.
- **Taking any countable subset.** The rational numbers are a countable subfield of $\mathbb R$, but not an elementary one: they contain no square root of $2$.
- **Leaving first-order logic.** If quantifiers may range over all subsets of the domain, the ordered field axioms with the least upper bound property determine $\mathbb R$, and the theorem fails.

Countable models of set theory are the starting point for showing that the [continuum hypothesis](../set-theory/continuum-hypothesis.md) is not decided by the axioms. For arithmetic, the same tools produce the strange models of [Peano arithmetic](peano-arithmetic.md).
